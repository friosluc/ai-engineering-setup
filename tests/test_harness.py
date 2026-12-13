import contextlib
import fcntl
import io
import os
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import patch

import harness as h


D010 = {"enabled": True, "failIfUnavailable": True, "allowUnsandboxedCommands": False}
SETTINGS = ".claude/settings.json"
FILES = {
    ".codex/AGENTS.md": "instructions/AGENTS.md",
    ".claude/CLAUDE.md": "instructions/AGENTS.md",
    ".agents/skills/record-decision/SKILL.md": "skills/record-decision/SKILL.md",
    ".agents/skills/tutor/SKILL.md": "skills/tutor/SKILL.md",
    ".claude/skills/record-decision/SKILL.md": "skills/record-decision/SKILL.md",
    ".claude/skills/tutor/SKILL.md": "skills/tutor/SKILL.md",
}
PATHS = [*FILES, SETTINGS]


class Deployment(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name) / "home"
        self.home.mkdir()
        self.root = self.home.parent / "repo"
        for name in ("instructions", "skills"):
            shutil.copytree(h.ROOT / name, self.root / name)
        self.enterContext(patch.object(h, "ROOT", self.root))
        self.settings = self.home / SETTINGS
        self.first = self.home / PATHS[0]
        self.folder = self.home / ".ai-engineering-setup"

    def cli(self, *args, code=0):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            result = h.main([*args, "--home", str(self.home)])
        self.assertEqual(result, code, out.getvalue())
        return out.getvalue()

    def tree(self):
        return {p: (p.stat().st_mtime_ns, p.read_bytes() if p.is_file() else None)
                for p in self.home.rglob("*")}

    def test_fresh_repeat_and_remove(self):
        self.cli("status", code=1)
        self.cli("install", "--dry-run")
        self.assertEqual(self.tree(), {})
        self.cli("install")
        self.cli("status")
        for target, src in FILES.items():
            self.assertEqual((self.home / target).read_bytes(), (self.root / src).read_bytes())
        sandbox = json.loads(self.settings.read_bytes())["sandbox"]
        self.assertEqual(set(sandbox), set(D010))
        for key, expected in D010.items():
            self.assertIs(sandbox[key], expected)
        self.assertEqual({str(p.relative_to(self.home)) for p in self.home.rglob("*")
                          if p.is_file() and self.folder not in p.parents}, set(PATHS))
        tree = self.tree()
        self.cli("install")
        self.cli("update")
        self.cli("rollback", "--dry-run")
        self.assertEqual(tree, self.tree())
        self.cli("rollback", "--allow-d010-downgrade")
        for name in PATHS:
            self.assertFalse((self.home / name).exists())

    def test_update_and_drift(self):
        self.cli("install")
        old = self.first.read_bytes()
        (self.root / "instructions/AGENTS.md").write_bytes(b"new")
        self.cli("status", code=1)
        self.cli("update")
        for name in PATHS[:2]:
            self.assertEqual((self.home / name).read_bytes(), b"new")
        self.first.write_bytes(b"local")
        self.assertIn("conflict", self.cli("status", code=1))
        tree = self.tree()
        self.cli("update", code=2)
        self.cli("rollback", code=2)
        self.assertEqual(tree, self.tree())
        self.first.write_bytes(b"new")
        self.cli("rollback")
        self.assertEqual(self.first.read_bytes(), old)

    def test_settings_and_backups(self):
        obj = {"hooks": ["private-marker"], "permissions": {"deny": ["A"]},
               "sandbox": {"network": {}, "enabled": False}}
        raw = json.dumps(obj).encode()
        self.settings.parent.mkdir()
        self.settings.write_bytes(raw)
        self.settings.chmod(0o640)
        other = self.settings.parent / "skills/other/SKILL.md"
        other.parent.mkdir(parents=True)
        other.write_text("keep")
        self.cli("install", code=2)
        self.cli("install", "--replace")
        obj["sandbox"].update(D010)
        self.assertEqual(json.loads(self.settings.read_bytes()), obj)
        self.assertNotIn("private-marker", (self.folder / "manifest.json").read_text())
        entry = h.load(self.folder)["history"][-1]
        backup = h.backup(self.folder, entry, SETTINGS)
        self.assertEqual(h.read(backup), (raw, 0o600))
        backup.write_bytes(b"corrupt")
        tree = self.tree()
        self.cli("rollback", code=2)
        self.assertEqual(tree, self.tree())
        backup.write_bytes(raw)
        deployed = self.settings.read_bytes()
        self.settings.write_bytes(deployed + b" ")
        self.cli("rollback", code=2)
        self.assertTrue(self.first.exists())
        self.settings.write_bytes(deployed)
        self.cli("rollback", "--allow-d010-downgrade")
        self.assertEqual(h.read(self.settings), (raw, 0o640))
        self.assertEqual(other.read_text(), "keep")

    def test_invalid_settings(self):
        self.settings.parent.mkdir()
        for raw in ("", "{", "[]", '{"sandbox":null}', '{"a":1,"a":2}'):
            self.settings.write_text(raw)
            tree = self.tree()
            self.cli("install", "--replace", code=2)
            self.assertEqual(tree, self.tree())

    def test_settings_drift(self):
        self.cli("install")
        self.settings.write_text('{"sandbox":{"enabled":1}}')
        self.cli("status", code=1)
        self.cli("update", code=2)
        self.cli("update", "--replace")
        self.cli("status")

    def interrupt(self, error):
        self.first.parent.mkdir()
        self.first.write_bytes(b"original")
        write = h.write

        def fail(path, snapshot):
            if path == self.home / PATHS[2]:
                raise error
            write(path, snapshot)

        with patch.object(h, "write", fail):
            self.cli("install", "--replace", code=2)

    def test_automatic_recovery(self):
        self.interrupt(OSError("simulated"))
        self.assertEqual(self.first.read_bytes(), b"original")
        self.assertFalse((self.home / PATHS[1]).exists())
        self.assertFalse(h.load(self.folder)["pending"])

    def test_interrupted_recovery(self):
        with self.assertRaises(KeyboardInterrupt):
            self.interrupt(KeyboardInterrupt())
        self.assertNotEqual(self.first.read_bytes(), b"original")
        self.cli("install", code=2)
        self.cli("rollback")
        self.assertEqual(self.first.read_bytes(), b"original")
        self.assertFalse((self.home / PATHS[1]).exists())

    def test_pending_install_replace_preserves_manifest(self):
        with self.assertRaises(KeyboardInterrupt):
            self.interrupt(KeyboardInterrupt())
        path = self.folder / "manifest.json"
        original = path.read_bytes()
        self.assertIs(json.loads(original)["pending"], True)
        self.assertFalse(self.settings.exists())
        tree = self.tree()
        output = self.cli("install", "--replace", code=2)
        self.assertIn("Recover the pending operation first", output)
        self.assertEqual(path.read_bytes(), original)
        self.assertEqual(self.tree(), tree)
        self.cli("rollback", "--dry-run")
        self.cli("rollback")
        self.assertFalse(self.settings.exists())
        self.assertEqual(self.first.read_bytes(), b"original")

    def test_symlink(self):
        (self.home / ".claude").symlink_to(self.root)
        self.cli("install", code=2)
        self.assertFalse(self.first.exists())

    def test_dependencies(self):
        with patch("shutil.which", return_value=None):
            output = self.cli("doctor", code=1)
        for name in ("bubblewrap", "socat"):
            self.assertIn(name, output)
        self.assertEqual(self.tree(), {})

    def test_adopt_manual_installation(self):
        self.cli("install")
        with patch.object(h, "STATE", ".second-state"):
            self.cli("update", code=2)
            self.cli("install")
            self.cli("rollback")
        self.cli("status")

    def test_resume_rollback(self):
        self.cli("install")
        write = h.write

        def fail(path, snapshot):
            if path == self.first:
                raise OSError("interrupted restore")
            write(path, snapshot)

        with patch.object(h, "write", fail):
            self.cli("rollback", "--allow-d010-downgrade", code=2)
        self.assertFalse(self.settings.exists())
        self.assertTrue(self.first.exists())
        self.cli("rollback")
        self.assertFalse(self.first.exists())

    def test_unrelated_change_survives_update(self):
        self.cli("install")
        obj = json.loads(self.settings.read_bytes())
        obj["hooks"] = ["new"]
        raw = json.dumps(obj).encode()
        self.settings.write_bytes(raw)
        (self.root / "skills/tutor/SKILL.md").write_text("changed")
        self.cli("update")
        self.cli("rollback")
        self.assertEqual(self.settings.read_bytes(), raw)
        self.cli("rollback", code=2)

    def test_guard_missing_and_weaker_settings(self):
        weaker = [json.dumps({"sandbox": {**D010, key: not value}}).encode()
                  for key, value in D010.items()]
        for raw in (None, *weaker):
            with self.subTest(raw=raw):
                if raw:
                    self.settings.write_bytes(raw)
                self.cli("install", "--replace")
                tree = self.tree()
                self.assertIn("WARNING", self.cli("rollback", "--dry-run"))
                self.assertIn("--allow-d010-downgrade", self.cli("rollback", code=2))
                self.assertEqual(tree, self.tree())
                self.cli("rollback", "--allow-d010-downgrade")
                self.assertEqual(self.settings.read_bytes() if raw else None, raw)

    def test_reconcile_complete_settings(self):
        self.settings.parent.mkdir()
        self.settings.write_text('{"hooks":["old"]}')
        self.cli("install")
        obj = json.loads(self.settings.read_text())
        obj.update(hooks=["new"], permissions={"deny": ["private"]})
        obj["sandbox"]["network"] = {"allowedDomains": []}
        self.settings.write_text(json.dumps(obj))
        tree = self.tree()
        self.cli("rollback", code=2)
        self.cli("rollback", "--allow-d010-downgrade", code=2)
        output = self.cli("rollback", "--keep-settings", "--dry-run")
        self.assertIn("Local change", output)
        self.assertEqual(self.tree(), tree)
        self.cli("rollback", "--keep-settings")
        self.assertEqual(self.tree()[self.settings], tree[self.settings])
        self.assertFalse(self.first.exists())
        self.cli("status", code=1)

    def test_keep_requires_protection(self):
        self.cli("install")
        self.settings.write_text('{"sandbox":{"enabled":true}}')
        self.cli("rollback", "--keep-settings", code=2)
        self.assertTrue(self.first.exists())

    def test_lock_contention(self):
        fd = os.open(self.home, os.O_DIRECTORY)
        self.addCleanup(os.close, fd)
        fcntl.flock(fd, fcntl.LOCK_EX)
        self.assertIn("locked", self.cli("install", code=2))
        self.assertEqual(self.tree(), {})

    def test_pending_diagnostics_and_guard(self):
        write = h.write

        def stop_after_settings(path, snapshot):
            write(path, snapshot)
            if path == self.settings:
                raise KeyboardInterrupt()

        with patch.object(h, "write", stop_after_settings), self.assertRaises(KeyboardInterrupt):
            self.cli("install")
        tree = self.tree()
        for command in ("status", "doctor"):
            output = self.cli(command, code=2)
            self.assertIn("Pending operation", output)
            self.assertIn("matches .claude/settings.json", output)
            self.assertIn("rollback --dry-run", output)
            self.assertIn("matches deployed snapshot", output)
        self.cli("update", code=2)
        self.cli("rollback", code=2)
        self.assertEqual(tree, self.tree())
        self.cli("rollback", "--allow-d010-downgrade")

    def test_failed_commit_automatically_restores_settings(self):
        self.settings.parent.mkdir()
        self.settings.write_bytes(b'{"hooks":[]}')
        write = h.write

        def fail(path, snapshot):
            write(path, snapshot)
            if path == self.settings and b"sandbox" in snapshot[0]:
                raise OSError("late write failure")

        with patch.object(h, "write", fail):
            output = self.cli("install", code=2)
        self.assertIn("WARNING", output)
        self.assertIn("late write failure", output)
        self.assertEqual(self.settings.read_bytes(), b'{"hooks":[]}')
        self.assertFalse(self.first.exists())
        self.assertFalse(h.load(self.folder)["pending"])

    def test_double_failure(self):
        write = h.write

        def fail(path, snapshot):
            if path == self.first and snapshot[0] is None:
                raise OSError("secondary restore failure")
            if path == self.home / ".claude/CLAUDE.md":
                raise OSError("primary write failure")
            write(path, snapshot)

        with patch.object(h, "write", fail):
            output = self.cli("install", code=2)
        self.assertIn("primary write failure", output)
        self.assertIn("secondary restore failure", output)
        self.cli("rollback")
        self.assertFalse(self.first.exists())

    def test_manifest_validation_and_traversal(self):
        self.cli("install")
        path = self.folder / "manifest.json"
        original = path.read_bytes()
        outside = self.home.parent / "outside"
        outside.write_text("preserve")
        for field, value in (("id", "../outside"), ("after", {}),
                             ("before", {"../outside": [None, None]}),
                             ("before", {str(outside): [None, None]}),
                             ("before", {SETTINGS: ["z" * 64, 384]}),
                             ("before", {SETTINGS: ["a" * 64, True]}),
                             ("before", {SETTINGS: {"a": 1, "b": 2}})):
            state = json.loads(original)
            state["history"][0][field] = value
            path.write_text(json.dumps(state))
            tree = self.tree()
            self.assertIn("Invalid manifest", self.cli("rollback", code=2))
            self.assertEqual(tree, self.tree())
            self.assertEqual(outside.read_text(), "preserve")
        path.write_bytes(original)
        path.chmod(0o644)
        self.cli("status", code=2)

    def test_unauthorized_path_in_both_manifest_tables(self):
        self.cli("install")
        path = self.folder / "manifest.json"
        state = json.loads(path.read_bytes())
        entry = state["history"][-1]
        name = ".claude/unmanaged.md"
        shutil.copy(self.first, self.home / name)
        entry["before"][name] = [None, None]
        entry["after"][name] = entry["after"][".codex/AGENTS.md"]
        path.write_text(json.dumps(state))
        tree = self.tree()
        output = self.cli("rollback", "--keep-settings", code=2)
        self.assertIn("Invalid manifest", output)
        self.assertEqual(self.tree(), tree)

    def test_added_skill_preserves_old_history(self):
        self.cli("install")
        name = ".agents/skills/future/SKILL.md"
        with patch.object(h, "TARGETS", [*PATHS, name]), patch.dict(
                h.COPIES, {name: "skills/tutor/SKILL.md"}):
            self.cli("status", code=1)
            self.cli("update")
            self.assertTrue((self.home / name).exists())
            self.cli("rollback")
            self.assertFalse((self.home / name).exists())
            self.assertTrue(self.first.exists())

    def test_file_links(self):
        self.first.parent.mkdir()
        outside = self.home.parent / "outside"
        outside.write_text("original")
        for link in (self.first.symlink_to, self.first.hardlink_to):
            link(outside)
            self.cli("install", "--replace", code=2)
            self.assertEqual(outside.read_text(), "original")
            self.first.unlink()

    def test_concurrent_edit(self):
        write = h.write
        second = self.home / ".claude/CLAUDE.md"

        def edit(path, snapshot):
            write(path, snapshot)
            if path == self.first:
                second.parent.mkdir()
                second.write_text("external")

        with patch.object(h, "write", edit):
            output = self.cli("install", code=2)
        self.assertIn("Concurrent edit", output)
        self.assertEqual(second.read_text(), "external")
        self.cli("rollback", code=2)
        second.unlink()
        self.cli("rollback")
        self.assertFalse(self.first.exists())

    def test_unsupported_flags(self):
        for command, option in (("status", "--replace"), ("doctor", "--dry-run"),
                                ("rollback", "--replace"), ("install", "--keep-settings"),
                                ("update", "--allow-d010-downgrade")):
            self.cli(command, option, code=2)
        self.cli("rollback", "--keep-settings", "--allow-d010-downgrade", code=2)
        self.assertEqual(self.tree(), {})

    def test_extreme_numbers(self):
        self.settings.parent.mkdir()
        for token in ("1e999999999999999999999999", "1e-9999999999999999999999", "9" * 5000):
            self.settings.write_text('{"number":' + token + '}')
            self.assertIn("Repair", self.cli("install", code=2))
            self.assertFalse(self.first.exists())

    def test_concurrent_restore_edit(self):
        self.cli("install")
        write = h.write

        def edit(path, snapshot):
            write(path, snapshot)
            if path == self.home / ".claude/skills/tutor/SKILL.md":
                self.first.write_bytes(b"external")

        with patch.object(h, "write", edit):
            output = self.cli("rollback", "--keep-settings", code=2)
        self.assertIn("Concurrent edit", output)
        self.assertEqual(self.first.read_bytes(), b"external")
        self.assertIn("local change blocks", self.cli("status", code=2))
        self.first.write_bytes((self.root / "instructions/AGENTS.md").read_bytes())
        self.cli("rollback", "--keep-settings")
        self.assertTrue(self.settings.exists())

    def test_backup_link_refused(self):
        self.settings.parent.mkdir()
        self.settings.write_bytes(b"{}")
        self.cli("install")
        entry = json.loads((self.folder / "manifest.json").read_bytes())["history"][-1]
        backup = self.folder / entry["id"] / SETTINGS
        original = backup.with_suffix(".saved")
        backup.rename(original)
        backup.symlink_to(original)
        tree = self.tree()
        self.assertIn("linked file", self.cli("rollback", "--allow-d010-downgrade", code=2))
        self.assertEqual(self.tree(), tree)
