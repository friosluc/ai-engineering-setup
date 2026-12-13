# Phase 3 installation and recovery

## Bootstrap in Ubuntu under WSL2

Use a normal Linux user on the Linux filesystem. Obtain a trusted checkout
with Git, select the reviewed revision and record `git rev-parse HEAD` and
`git status --short`. Review local changes, instructions, skills and installer
for secrets and private content. Deployment reads the working tree.

Provision Python and Git separately. Python 3.13 is the minimum validated
version. For the full native checks,
provision Codex CLI and Claude Code and authenticate each independently.
Ubuntu packages `bubblewrap` (executable `bwrap`) and `socat` are required for
Claude's D010 sandbox. Obtain authorization before package installation.
The installer never installs packages or handles login. File deployment can
run offline without the CLIs. Missing sandbox prerequisites can prevent
Claude from starting. Resolve them before use and keep fail-closed settings.

Run from the checkout root. Use the [README trial](../../README.md#installation-and-recovery)
first. Only after authorization for active changes, set `target="$HOME"`
in Ubuntu. For rehearsal use `target=$(mktemp -d)`. The target must exist
outside the checkout. Close clients and other writers before changing files.
Check custom profile overrides separately. The tool always uses standard
paths relative to the supplied target.

```bash
python3 harness.py doctor --home "$target"
python3 harness.py install --home "$target" --dry-run
python3 harness.py install --home "$target"
python3 harness.py status --home "$target"
python3 harness.py doctor --home "$target"
```

Doctor checks the current process PATH and flags CODEX_HOME and
CLAUDE_CONFIG_DIR overrides. It also runs the file comparison. Exit 0 means
the requested check or operation succeeded. Exit 1 reports differences or
environment warnings. Exit 2 indicates an error or blocked operation.
Executable discovery cannot prove authentication, version compatibility,
effective policy or sandbox enforcement.

## Ownership and synchronization

| Repository input | Managed paths under the target |
| --- | --- |
| `instructions/AGENTS.md` | `.codex/AGENTS.md`, `.claude/CLAUDE.md` |
| `skills/{record-decision,tutor}/SKILL.md` | Same relative paths under `.agents/` and `.claude/` |
| `SANDBOX` in `harness.py` | `.claude/settings.json` sandbox keys `enabled=true`, `failIfUnavailable=true`, `allowUnsandboxedCommands=false` |

Six copies must match the canonical bytes. Settings are checked by typed
key values. When merging, the tool serializes the JSON again and verifies
the full output digest. Other sandbox keys, hooks, permissions and unrelated
values survive. Repair malformed JSON, duplicate keys or unsupported numbers
before retrying. Other skills, rules, Codex TOML and provider state stay
outside deployment. Existing targets must be regular single-link files
owned by the user and primary group with ordinary mode bits and no extended
attributes. Review unsupported metadata or links manually.

Default ACLs on parent directories can propagate to new files and directories
despite the process umask. The installer checks for extended attributes on
temporary files before writing content and rejects unsupported target metadata.
It cannot certify the entire ACL inheritance chain or preserve custom ACLs.
Use a private Linux home with ordinary permissions. If ACL checks fail, inspect
the parent directories with `getfacl` when available and consult the owner.
Do not strip security controls to make installation succeed.

Historical entries must contain the original seven paths and may include
later managed skills. Only paths in the current allowlist are accepted.
Removing or renaming managed paths requires a separate migration.

Install adopts matching copies and records a baseline even if nothing needs
writing. Update requires that baseline. After reviewing a canonical edit run

```bash
python3 harness.py status --home "$target"
python3 harness.py update --home "$target" --dry-run
python3 harness.py update --home "$target"
python3 harness.py status --home "$target"
```

A conflict means a different pre-existing copy, conflicting sandbox value,
or local change to a file requiring synchronization. Preserve local work
separately and reconcile it first. Only with approval to replace **all**
reported conflicts, repeat install or update with `--replace --dry-run`,
then with `--replace`. Review again if anything changed between commands.
Repeated matching deployments create no extra history. Status compares
content and managed keys even without a baseline. Unrelated JSON edits and
mode-only changes do not trigger synchronization.

## Recovery

```bash
python3 harness.py rollback --home "$target" --dry-run
python3 harness.py rollback --home "$target"
python3 harness.py status --home "$target"
```

Run the preview first and review its output before executing a rollback.
Each successful rollback consumes the most recent entry, including adoption.
It restores original bytes and modes and removes newly created files.
Directories and adopted files remain. Status may report differences from
the checkout afterward.

A missing prior file or a prior sandbox missing any required D010 value
triggers a warning during preview. The ordinary command then exits 2 before
changing files. To keep the current protections, follow the procedure below.
Only when explicitly authorized to undo D010, use
`python3 harness.py rollback --home "$target" --allow-d010-downgrade`.
This authorization applies to that invocation alone and cannot override
local changes or backup errors. Keep clients closed until protections are
verified. The flag cannot be combined with `--dry-run` or `--keep-settings`.
`--replace` applies only to install and update.

### Reconcile unrelated Claude settings changes

When full rollback reports a local change in `.claude/settings.json`, close
writers and review the file privately. Confirm that the edits are legitimate
and all three D010 values remain in place. If this operation changed settings
and you want to keep the entire current file, preview the remaining changes
and record a digest in the shell.

```bash
settings="$target/.claude/settings.json"
before=$(sha256sum -- "$settings") &&
  python3 harness.py rollback --home "$target" --keep-settings --dry-run
```

Proceed only if the preview succeeded and lists the expected files.
Run in the same shell.

```bash
python3 harness.py rollback --home "$target" --keep-settings &&
  test "$before" = "$(sha256sum -- "$settings")" &&
  echo "Claude settings unchanged"
python3 harness.py status --home "$target"
```

This intentionally leaves all settings in place, including hooks, permissions
and sandbox values. It consumes the rollback entry without writing or merging
that file. Other changed targets still block recovery. Missing, malformed or
noncompliant settings block this option. Resolve such problems separately
with authorization. If interrupted, repeat the preview with the same option.
When the deployment never changed settings, use ordinary rollback.

### Journal and interrupted operations

The private `.ai-engineering-setup/` directory (0700) contains a 0600
`manifest.json` with operation IDs, fixed relative paths, hashes, modes and
pending state. Original files are separate 0600 copies under the operation
ID and relative path. They may contain sensitive settings. Keep them local,
outside version control and shared storage. Backups remain after rollback.
Protect the entire directory. Hashes detect corruption given a trusted
manifest. They do not authenticate it against a local attacker.

Before changing any target, the tool verifies backups and records a pending
operation. A deployment error triggers automatic recovery in the failing
process. This can restore a weaker pre-transaction state and prints a D010
warning when applicable. Both errors are reported if recovery also fails.
After interruption, status and doctor return 2, identify the pending operation
and show file comparisons. Run the rollback preview and choose the appropriate
procedure above. Manual recovery always enforces the D010 guard. Already restored
files are skipped. A changed file or damaged required backup blocks recovery.
Preserve edits separately, compare against the recorded after-hash and mode,
recover the expected deployed bytes or a trusted backup and retry. For
damaged state, stop and recover the journal from trusted storage. Never
clear a pending flag by hand. Check free space and permissions on I/O errors.

A Linux advisory lock serializes cooperating invocations. Atomic replacement
applies per file. Other writers can race checks. Power loss, hostile directory
changes and filesystem failure are outside the tested recovery model.
If the home is locked, wait for the other invocation to exit and retry.

### Installation interrupted before writing settings.json

The settings file may still be absent or contain its original, potentially
weaker settings. Run these commands individually. Status returns 2 while
recovery is pending. Confirm that settings are already at the pre-deployment
state or absent from the planned changes. Review the preview before proceeding.

```bash
python3 harness.py status --home "$target"
python3 harness.py rollback --home "$target" --dry-run
python3 harness.py rollback --home "$target"
```

Ordinary rollback skips a file that matches its original state, including
an absent file, and reverses the other writes. No downgrade authorization is
needed for a skipped file. Omit `--keep-settings` because it requires an
existing compliant file. If the preview reports a conflict or downgrade,
stop and follow the relevant procedure above. Even `install --replace`
cannot bypass pending recovery. Verify D010 before starting Claude again.

### Orphan temporary files

An interrupted atomic write can leave a sensitive sibling named
`.harness-*`. Earlier versions used Python's generic `tmp*` prefix.
Stop writers and check for active harness processes before inspection.
List candidates under the target without following directory symlinks.

```bash
find "$target/.ai-engineering-setup" "$target/.codex" "$target/.agents" \
  "$target/.claude" -type f -name '.harness-*' -print
```

Some roots may be absent on a partial install. Check ownership, timestamps,
modes and hashes privately. A name alone cannot identify a safe deletion.
Preserve confirmed orphans in a private 0700 quarantine outside the checkout
and state directory. Move only individually reviewed files with authorization.
Never promote a temporary file to a manifest or backup based on its name.
If a first interrupted save left only a confirmed orphan in the state
directory, quarantining it allows status to retry. If backups exist without
a manifest, recover trusted state before continuing. Run status again and
resolve pending operations before considering any cleanup.

## Evidence and release follow-up

On 2026-12-12, `python3 -B -m unittest discover -s tests -v` passed 12 tests
on Linux with Python 3.14.4. Each test used a temporary target and copied
sources. Coverage includes fresh and repeated deployment, manual adoption,
updates, dry-run snapshots, local drift, malformed settings, unrelated edits,
hooks and permissions, symlink rejection, missing executables, corrupt backup
refusal, byte and mode restoration, removal of new files, injected write
failure, interrupted deployment and interrupted rollback. Doctor found
Python, Git, both CLIs, bwrap and socat on the test host.

### Post-review validation

The original run above predates the rollback guard. Before correction, a
fresh install could lose D010 on ordinary rollback without warning. A
whitespace edit blocked restoration, extending the skill list invalidated
existing history, status accepted `--replace` and an extreme exponent raised
an uncaught decimal exception.

After correction, both commands passed all 27 tests in temporary Linux homes
using the existing Python 3.13.18 and 3.14.4 interpreters.

```bash
python3.13 -B -m unittest discover -s tests -v
python3.14 -B -m unittest discover -s tests -v
```

Independent literals specify the seven paths and three D010 booleans.
Regression cases include each weakened boolean, deleted settings, full-file
retention with unrelated edits, lock contention, pending diagnostics, late
deployment failure, concurrent edits during deployment and recovery, double
failure, malformed manifests, traversal, file and backup links, new skills,
invalid flags and extreme numbers. ACL inheritance and power loss were not
simulated. At this checkpoint D011 was still Proposed.

### Final follow-up review

[Accepted D011](../decisions.md#d011--automate-deployment-with-local-recovery)
automates D009's manual deployment procedure while retaining its source and
native delivery paths. The same two test commands passed all 29 tests on
Python 3.13.18 and 3.14.4 after independent follow-up review. The two added
regressions verify rejection of an unauthorized path in both manifest tables
and byte-for-byte preservation of the pending manifest when `install --replace`
is attempted before Claude settings have been written. Ordinary rollback
then restored the earlier instructions and left the absent settings absent.

### Clean WSL validation completed

[MVH v0.1 passed](clean-wsl.md) on 2026-12-13 UTC at
`c411d3a6e68c3c415566e51105bbea6f420eee3c`. Installation and repeat
runs succeeded on the dedicated profile. Two disposable homes covered
updates and recovery. Interruption tests used fault injection.

A later `theme` addition on the dedicated profile left D010 compliant.
Status still matched, but ordinary rollback preview exited 2 because it
checks the entire settings file. To retain that edit, preview rollback with
`--keep-settings` as described above. Only the preview ran on that profile.

See the [remaining limitations](clean-wsl.md#remaining-limitations) for
the scope of the native checks, fresh-session evidence and untested cases.
