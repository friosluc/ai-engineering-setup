"""Deploy the L1 harness on Linux using only the standard library."""
import argparse
from decimal import Decimal, DecimalException
import fcntl
import hashlib
import json
import os
from pathlib import Path
import shutil
import stat
import sys
import tempfile
import uuid

ROOT = Path(__file__).resolve().parent
STATE = ".ai-engineering-setup"
SETTINGS = ".claude/settings.json"
SANDBOX = {"enabled": True, "failIfUnavailable": True, "allowUnsandboxedCommands": False}
COPIES = {".codex/AGENTS.md": "instructions/AGENTS.md",
          ".claude/CLAUDE.md": "instructions/AGENTS.md"}
# Keep the initial schema stable when extending MANAGED_SKILLS.
BASE_SKILLS = ("record-decision", "tutor")
MANAGED_SKILLS = BASE_SKILLS
BASE_TARGETS = {*COPIES, SETTINGS}
for provider in (".agents", ".claude"):
    for skill in MANAGED_SKILLS:
        source = f"skills/{skill}/SKILL.md"
        target = f"{provider}/{source}"
        COPIES[target] = source
        if skill in BASE_SKILLS:
            BASE_TARGETS.add(target)
TARGETS = [*COPIES, SETTINGS]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest() if data is not None else None


def read(path):
    for parent in path.parents:
        require(not parent.is_symlink(), f"Refusing linked directory {parent}")
    require(not path.is_symlink(), f"Refusing linked file {path}")
    try:
        info = path.stat()
    except FileNotFoundError:
        return None, None
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1
            and info.st_uid == os.getuid() and info.st_gid == os.getegid()
            and not info.st_mode & 0o7000, f"Check ownership, links and mode of {path}")
    require(not os.listxattr(path), f"Review extended attributes or ACLs on {path}")
    return path.read_bytes(), stat.S_IMODE(info.st_mode)


def signature(snapshot):
    data, mode = snapshot
    return [digest(data), mode]


def write(path, snapshot):
    data, mode = snapshot
    if data is None:
        path.unlink()
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".harness-", delete=False) as tmp:
            try:
                require(not os.listxattr(tmp.name), f"Review inherited ACLs in {path.parent}")
                tmp.write(data)
                tmp.flush()
                os.fchmod(tmp.fileno(), mode)
                os.fsync(tmp.fileno())
                os.replace(tmp.name, path)
            finally:
                Path(tmp.name).unlink(missing_ok=True)
    require(read(path) == snapshot, f"Verification failed for {path}")


def parse(data, name):
    def exact_float(token):
        value = float(token)
        require(Decimal(str(value)) == Decimal(token), "lossy number")
        return value

    def invalid_constant(token):
        raise ValueError("non-finite number")

    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), "duplicate key")
        return result

    try:
        obj = json.loads(data.decode(), object_pairs_hook=unique,
                         parse_float=exact_float, parse_constant=invalid_constant)
        require(isinstance(obj, dict), "expected object")
        json.dumps(obj, allow_nan=False)
        return obj
    except (ValueError, RecursionError, DecimalException, OverflowError):
        raise ValueError(f"Repair {name}: expected valid UTF-8 JSON object with unique keys") from None


def merge(data):
    obj = parse(data if data is not None else b"{}", SETTINGS)
    sandbox = obj.setdefault("sandbox", {})
    require(isinstance(sandbox, dict), f"Repair {SETTINGS}: sandbox must be an object")
    conflict = False
    changed = False
    for key, value in SANDBOX.items():
        if sandbox.get(key) is not value:
            conflict |= key in sandbox
            sandbox[key] = value
            changed = True
    if not changed:
        return data, False
    return (json.dumps(obj, indent=2) + "\n").encode(), conflict


def save(folder, state):
    write(folder / "manifest.json", (json.dumps(state, indent=2).encode(), 0o600))


def load(folder):
    path = folder / "manifest.json"
    data, mode = read(path)
    if data is None:
        require(not folder.exists() or not any(folder.iterdir()),
                "Missing manifest. Inspect private backups before continuing.")
        return {"history": [], "pending": False}
    require(mode == 0o600, "Restore manifest permissions to 0600")
    state = parse(data, path)
    error = "Invalid manifest. Recover trusted state before continuing."
    require(set(state) == {"history", "pending"} and type(state["pending"]) is bool
            and isinstance(state["history"], list) and (state["history"] or not state["pending"]), error)
    seen = set()
    for entry in state["history"]:
        require(isinstance(entry, dict) and set(entry) == {"id", "before", "after"}
                and isinstance(entry["id"], str) and len(entry["id"]) == 32
                and all(c in "0123456789abcdef" for c in entry["id"])
                and entry["id"] not in seen
                and isinstance(entry["before"], dict) and isinstance(entry["after"], dict)
                and BASE_TARGETS <= set(entry["after"]) <= set(TARGETS)
                and set(entry["before"]) <= set(entry["after"]), error)
        seen.add(entry["id"])
        for table in (entry["before"], entry["after"]):
            for pair in table.values():
                require(isinstance(pair, list) and len(pair) == 2, error)
                sha, mode = pair
                if sha is None and mode is None and table is entry["before"]:
                    continue
                require(isinstance(sha, str) and len(sha) == 64
                        and all(c in "0123456789abcdef" for c in sha)
                        and type(mode) is int and 0 <= mode <= 0o777, error)
    return state


def backup(folder, entry, name):
    return folder / entry["id"] / name


def restore(home, folder, state, dry, *, allow_downgrade=False, keep_settings=False,
            automatic=False):
    history = state["history"]
    require(history, "No deployment to roll back")
    entry = history[-1]
    plan = {}
    downgrade = False
    require(not keep_settings or SETTINGS in entry["before"],
            "This operation did not change settings. Omit --keep-settings")
    for name, before in entry["before"].items():
        snapshot = read(home / name)
        current = signature(snapshot)
        if name == SETTINGS and keep_settings:
            require(snapshot[0] is not None and merge(snapshot[0])[0] == snapshot[0],
                    "Cannot keep missing or non-D010 settings. Reconcile sandbox protections first")
            if current != entry["after"][name]:
                print("Local change detected in", name)
            print("keep", name, "including D010 and all local changes")
            continue
        if state["pending"] and current == before:
            continue
        hint = " Review --keep-settings for unrelated changes." if name == SETTINGS else ""
        require(current == entry["after"][name], f"Local change in {name}. Reconcile before rollback.{hint}")
        data = None
        if before[0] is not None:
            path = backup(folder, entry, name)
            data, mode = read(path)
            require(mode == 0o600 and digest(data) == before[0], f"Invalid backup {path}. Recover trusted copy.")
        if name == SETTINGS and (data is None or merge(data)[0] != data):
            downgrade = True
            print("WARNING: rollback would weaken D010 sandbox protections.", file=sys.stderr)
        plan[name] = data, before[1]
        print("restore" if data is not None else "remove", name)
    if downgrade:
        if automatic:
            print("Recovering pre-transaction settings after failed deployment.", file=sys.stderr)
        elif not allow_downgrade:
            message = "Use --keep-settings or explicitly authorize --allow-d010-downgrade"
            require(dry, message)
            print(message)
    if dry:
        return
    state["pending"] = True
    save(folder, state)
    for name, snapshot in reversed(plan.items()):
        require(signature(read(home / name)) == entry["after"][name], f"Concurrent edit in {name}")
        write(home / name, snapshot)
    history.pop()
    state["pending"] = False
    save(folder, state)
    print("Rollback complete")


def deploy(args, folder, state):
    history = state["history"]
    previous = history[-1]["after"] if history else {}
    checking = args.command in ("status", "doctor")
    changes = {}
    after = {}
    conflicts = []
    sources = {src: (ROOT / src).read_bytes() for src in set(COPIES.values())}
    for name in TARGETS:
        old = read(args.home / name)
        data, mode = old
        if name == SETTINGS:
            desired, conflict = merge(data)
        else:
            desired = sources[COPIES[name]]
            conflict = data is not None
        after[name] = signature((desired, mode if mode is not None else 0o600))
        label = "matches"
        if data != desired:
            if name in previous:
                conflict = signature(old) != previous[name]
            if conflict:
                conflicts.append(name)
            label = "conflict" if conflict else "create" if data is None else "update"
            changes[name] = old, desired
        print(label, name)
        if state["pending"] and name in history[-1]["before"]:
            current = signature(old)
            if current == history[-1]["before"][name]:
                print("  already at pre-deployment state")
            elif current == previous[name]:
                print("  matches deployed snapshot")
            else:
                print("  local change blocks full rollback")
    if checking:
        return int(bool(changes))
    require(args.command != "update" or history, "Run install first to adopt existing copies")
    require(not conflicts or args.replace, "Review conflicts, then use --replace to authorize replacement")
    if args.dry_run or (history and not changes):
        return 0
    folder.mkdir(mode=0o700, exist_ok=True)
    if not history:
        save(folder, state)
    entry = {"id": uuid.uuid4().hex, "after": after,
             "before": {name: signature(old) for name, (old, _) in changes.items()}}
    for name, ((data, _), _) in changes.items():
        if data is not None:
            write(backup(folder, entry, name), (data, 0o600))
    history.append(entry)
    state["pending"] = True
    save(folder, state)
    try:
        for name, (old, desired) in changes.items():
            require(read(args.home / name) == old, f"Concurrent edit in {name}")
            write(args.home / name, (desired, after[name][1]))
        for name in TARGETS:
            require(signature(read(args.home / name)) == after[name], f"Verification failed for {name}")
        state["pending"] = False
        save(folder, state)
    except Exception:
        print("Deployment failed. Attempting rollback.", file=sys.stderr)
        try:
            recorded = load(folder)
            if recorded["pending"]:
                restore(args.home, folder, recorded, False, automatic=True)
        except Exception as recovery_error:
            print(f"Automatic recovery failed: {recovery_error}. Inspect status.", file=sys.stderr)
        raise
    print("Deployment verified")
    return 0


def doctor():
    missing = False
    for command, package in (("python3", "python3"), ("git", "git"), ("codex", "Codex CLI"),
                             ("claude", "Claude Code"), ("bwrap", "bubblewrap"), ("socat", "socat")):
        if shutil.which(command):
            print("found", command)
        else:
            print(f"Missing {command}. Provision {package} or check PATH.")
            missing = True
    for key in ("CODEX_HOME", "CLAUDE_CONFIG_DIR"):
        if os.environ.get(key):
            print(f"Check {key}. Deployment uses standard home paths.")
            missing = True
    return int(missing)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("command", choices=("install", "update", "status", "doctor", "rollback"))
    parser.add_argument("--home", type=Path, required=True, help="Existing Linux home directory")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--replace", action="store_true", help="Authorize listed deployment conflicts")
    parser.add_argument("--allow-d010-downgrade", action="store_true",
                        help="Rollback only: authorize removal or weakening of D010")
    parser.add_argument("--keep-settings", action="store_true",
                        help="Rollback only: retain the entire D010-compliant settings file")
    args = parser.parse_args(argv)
    old_mask = os.umask(0o077)
    try:
        require(not args.replace or args.command in ("install", "update"),
                "--replace requires install or update")
        require(not args.dry_run or args.command in ("install", "update", "rollback"),
                "--dry-run requires install, update or rollback")
        require(not (args.allow_d010_downgrade or args.keep_settings) or args.command == "rollback",
                "--allow-d010-downgrade and --keep-settings require rollback")
        require(not args.allow_d010_downgrade or not (args.keep_settings or args.dry_run),
                "Use --allow-d010-downgrade only for an actual rollback without --keep-settings")
        result = doctor() if args.command == "doctor" else 0
        args.home = args.home.absolute()
        require(args.home.resolve(strict=True) == args.home and args.home.is_dir(),
                "Use an existing real home directory without links or ..")
        require(not args.home.is_relative_to(ROOT.resolve()), "Use a home outside the checkout")
        folder = args.home / STATE
        fd = os.open(args.home, os.O_DIRECTORY)
        try:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                raise ValueError("Home locked by another operation. Wait and retry") from None
            if folder.exists():
                info = folder.lstat()
                require(stat.S_ISDIR(info.st_mode) and info.st_uid == os.getuid()
                        and stat.S_IMODE(info.st_mode) == 0o700, "Check private state directory ownership and mode 0700")
            state = load(folder)
            print("Recorded deployments", len(state["history"]))
            if args.command == "rollback":
                restore(args.home, folder, state, args.dry_run,
                        allow_downgrade=args.allow_d010_downgrade, keep_settings=args.keep_settings)
                return 0
            if state["pending"]:
                print("Pending operation", state["history"][-1]["id"],
                      "Review rollback --dry-run before retrying.")
                require(args.command in ("status", "doctor"), "Recover the pending operation first")
                result = 2
            return max(result, deploy(args, folder, state))
        finally:
            os.close(fd)
    except (ValueError, OSError, TypeError, KeyError, AttributeError, RuntimeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    finally:
        os.umask(old_mask)


if __name__ == "__main__":
    sys.exit(main())
