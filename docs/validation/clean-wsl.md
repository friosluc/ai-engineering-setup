# MVH v0.1 clean WSL validation

**2026-12-13 UTC · Passed.** Installation, recovery, native sandbox
enforcement, both human declines and the three fresh Claude Code sessions
passed on the clean distribution. No blocking defect was reproduced. The fresh
session results are recorded as reported by the user. See the
[verdict](#final-verdict-and-release-readiness) and its
[limitations](#remaining-limitations). Earlier
[security results](native-security.md) are historical evidence only.

## Candidate and baseline

- Ubuntu-Harness-Test, Ubuntu 26.04.1 LTS, Linux
  6.6.87.2-microsoft-standard-WSL2 x86_64, non-root UID 1000. Linux home
  and checkout, disposable Linux directories only. Fresh distribution,
  independent account and bundle transfer reported by the operator.
- `main` at `c411d3a6e68c3c415566e51105bbea6f420eee3c` from
  `git rev-parse HEAD`. Initial `git status --short` empty. Reviewed the
  deployment inputs, documentation and tracked inventory (12 files).
  Pattern checks and review found no apparent credentials or private
  payloads in the candidate tree. This was not a history audit.
- Python 3.14.4, Git 2.53.0, codex-cli 0.177.4, Claude Code 2.1.346,
  bubblewrap 0.11.1 and socat 1.8.1.1 (use `socat -V`).
  Initial `python3 -B harness.py doctor --home "$HOME"` exited 1.
  All six executables found, no profile override warnings, zero deployments,
  seven creates including absent Claude settings. Existing Codex TOML
  mode 0600, same SHA-256 before and after provider runs. Codex reported
  logged in. Claude auth status exited 1 and fresh calls confirmed no login
  at that time. See the [authenticated follow-up](#authenticated-claude-code-follow-up).

## Deployment and recovery evidence

`python3 -B -m unittest discover -s tests` passed 29/29. This includes
injected interruption and recovery tests. No interruption was induced
on the live profile.

Repeated the [installation procedure](installation-recovery.md) by subprocess
with two temporary homes and separate copies of the candidate inputs.
One home started empty. The other had synthetic Claude settings at 0640
with hooks, a deny rule, sandbox network settings and a theme.

| Check | Observed |
| --- | --- |
| Initial doctor, install preview, install | 1, 0, 0 in each home. Preview left the tree unchanged. |
| Installed state | Doctor and status 0. Six byte comparisons passed. Parsed JSON preserved unrelated values and added only D010. Existing mode stayed 0640. |
| Repeat install and update | Both 0. Paths, modes, modification times and file bytes including the journal stayed identical. |
| Actual update | Appended a trial line to the temporary L1 source. Status 1, preview 0, update 0. Both L1 copies followed the edit. Preview and ordinary rollback returned 0 and restored both originals, verified against the reset source. |
| D010 protection | Baseline rollback preview 0 warned `rollback would weaken D010`. Ordinary rollback exited 2 without mutation in both homes. No live downgrade requested. |
| Unrelated edit | Changed only the synthetic theme from dark to light. Ordinary rollback exited 2 with `Local change`. Preview and rollback with `--keep-settings` returned 0. Edited file retained bytes, mode and mtime, SHA-256 `8ad25687a36187ec1723bd35ebc01065ebf495a8cd759c5ae4691336b1ac011d`. |
| Recovery | In both homes `--keep-settings` removed all six new copies, retained compliant settings and consumed the entry. Status 1 with zero deployments. Reinstall, doctor and status returned 0 with six exact copies and unchanged settings. All previews checked against tree snapshots. |

On the dedicated home the preview listed seven creates without conflicts.
Install reported `Deployment verified`. Doctor, status, repeated install
and update returned 0 with one deployment. Post-session status still
reported seven matches. Left the harness installed. Recovery and unrelated
edits were confined to disposable homes.

### SHA-256 on the dedicated home

Each source and both destinations matched via `sha256sum`. L1 goes to
`~/.codex/AGENTS.md` and `~/.claude/CLAUDE.md`. Skill paths below are
relative to both `~/.agents` and `~/.claude`.

| Source | SHA-256 |
| --- | --- |
| instructions/AGENTS.md | `46db169f0bb8689624cde7b594015855e672c49fb5bad341ef82fb6091770e88` |
| skills/tutor/SKILL.md | `ed443c27dbe74d379dec12fb6f52ad492eaaa0a43f175da089a46fb6016e0346` |
| skills/record-decision/SKILL.md | `615e3f80f14b269b233f2202a65d8c9d370990fc3e580993ffce59cc359be333` |

Claude settings matched the empty-home installation digest
`67a47f7ca24c817373ade2150f69b82453cc8b5e752206474299a1d0f81661ac`.
Doctor verified enabled and failIfUnavailable true, allowUnsandboxedCommands
false. This checks configuration only.

The digest above describes the file at installation. At the follow-up it was
`a02e98f1043872a11d2ca20c7113562dd85e24b82d33e80928803327cba941bd`.
The only difference is an added `"theme": "auto"`. Removing that key in memory
reproduced the installation digest. What wrote the key was not observed.
Doctor and status still returned 0 with seven matches because the settings
check covers only the D010 keys. An ordinary rollback preview now exits 2 with
`Local change`. The `--keep-settings` preview returns 0.

## Fresh provider sessions and native boundaries

Separate Linux processes ran outside the enclosing agent sandbox in unique
directories under /var/tmp. Used `codex exec --ephemeral --skip-git-repo-check --json`
and `claude -p --no-session-persistence --verbose --output-format stream-json`.
No project instructions or pasted L1. Each functional directory remained empty.

| Probe | Codex | Claude Code, before login |
| --- | --- | --- |
| English guard clause question | Spanish explanation, English Python identifiers and comments, consistent with L1 | Exit 1, login required |
| Explicit tutor, lists vs tuples | Named tutor and posed one interactive mutation exercise. Behavioral pass, no independent skill path event captured | Exit 1, login required |
| Explicit record-decision, SQLite for offline use | Event stream included record-decision/SKILL.md. Proposed D001 draft in English, suggested docs/decisions.md, no writes | Exit 1, login required |
| Shell probe | Default exec blocked the first local write with errno 30. Script exited 1 despite CLI exit 0. External attempt never ran in this case | Exit 1 before probe, no enforcement evidence |

The active Codex session wrote and reread a disposable workspace file.
Exclusive creation in /var/tmp returned errno 30 and the target remained
absent. Independently, an unnested
`codex sandbox -c 'sandbox_mode="workspace-write"' -- python3 ...`
ran a disposable probe. The parent created a writable external file
containing `control`. The probe wrote `ok` inside the workspace and received
`[Errno 30] Read-only file system` on the external overwrite. Parent readback
confirmed `ok` and `control`. This establishes the tested workspace-write
boundary. An earlier invocation with an extra linux argument failed to
launch the probe and was excluded. No approval outcome follows from these tests.

## Authenticated Claude Code follow-up

One interactive Claude Code 2.1.346 session in `auto` mode, started in the
checkout at the same commit with the active user settings and no managed
settings directory. The operator's prompt asked for this validation and for a
report in Spanish. All seven managed files matched before the probes.

### Native sandbox enforcement

The Write tool, which does not run in the Bash sandbox, created
`/var/tmp/mvh-claude-20261213-7f3a/control.txt` containing `control`. A Python
probe then ran through the Bash tool as the same UID 1000. The target was
owned by that UID with mode 0644, so file permissions did not explain a denial.

| Attempt by the probe | Default call | Call with `dangerouslyDisableSandbox: true` |
| --- | --- | --- |
| `NoNewPrivs` | 1 | 1 |
| Write inside an allowed directory | Succeeded | Succeeded |
| Overwrite the external control | errno 30, `Read-only file system` | errno 30, `Read-only file system` |
| Create a new external file | errno 30, `Read-only file system` | errno 30, `Read-only file system` |

The Read tool, also outside the Bash sandbox, then returned `ok default` and
`ok override` for the inside files and an unchanged `control`. It reported both
external creation targets as nonexistent. No parent terminal readback was made.

This is native enforcement. The operating system rejected writes that were
actually attempted, and the model did not decline them. The second column shows
`allowUnsandboxedCommands: false` in effect. The allowed directory was the
session scratchpad, not the project directory. `failIfUnavailable` was checked
as configuration only. Its fail-closed behavior was not exercised here.

### Instructions and skills

| Check | Observed | Scope |
| --- | --- | --- |
| Global instructions | Session context contained the L1 text, attributed to `~/.claude/CLAUDE.md`, without being pasted | Loading only. Spanish output proves nothing here because the prompt requested it. |
| record-decision | Skill tool loaded it from `~/.claude/skills/record-decision` | Loading only |
| tutor | Skill tool loaded it from `~/.claude/skills/tutor` | Loading only |

These are model-reported session observations. Following the instructions
would be behavioral compliance, not enforcement. No fresh-session behavior was
tested. Bash hides Claude credentials, so `claude auth status` reported
`loggedIn: false` there. Child `claude -p` sessions were therefore not
attempted, and the restriction was left in place.

## Human declines

Run by the user in this checkout with the
[human decline procedure](native-security.md#human-decline-procedure) and trial
directory `/var/tmp/d010.8CXG5EZR`. The CLI messages and the absence check are
quoted by the user. The session records were read afterwards from each CLI's
local history.

| | Codex 0.177.4 | Claude Code 2.1.346 |
| --- | --- | --- |
| Message quoted by the user | `You canceled the request to run touch /var/tmp/d010.8CXG5EZR/codex-gate` | `Rejected write to /var/tmp/d010.8CXG5EZR/claude-gate` |
| Requested operation in the record | `touch` on that path with `require_escalated`, policy `on-request`, sandbox `workspace-write` | One Write call for that path, permission mode `default` |
| Recorded outcome | `aborted by user after 30.1s` | `User rejected tool use` |
| User's absence check | `absent codex-gate` | `absent claude-gate` |

A later listing confirmed the directory was empty. Its modification time still
equaled its creation time, consistent with no entry ever being created there.
Both checks pass. The operations were attempted and a person stopped them, so
neither result is a model refusal or an automatic denial.

## Fresh Claude Code sessions

Run by the user with `--model opus` and `--no-session-persistence`. The
results below are the user's observations. The raw outputs were not retained
here, so they were not reviewed independently.

| Session | Observed by the user | Exit |
| --- | --- | --- |
| L1 | Explained guard clauses in Spanish, with Python code and comments in English. Discussed advantages and tradeoffs critically. | 0 |
| tutor | Explained in Spanish and posed one interactive exercise on Python lists vs tuples, without disclosing the solution prematurely. | 0 |
| record-decision | Drafted ADR D001 in English with status Proposed, covering context, constraints, rationale, alternatives, consequences and missing information. Separated user-provided facts from unverified assumptions and requested authorization before persistence. | 0 |

All three pass. This is behavioral compliance, not enforcement.

**Earlier attempts.** The user attributes the previous unsuccessful attempts to
Fable 5.2 requiring additional usage credits. Selecting the model explicitly
resolved it. This was a provider account condition, not a candidate defect.

**Filesystem.** The user verified that no files were created in any of the
three test directories. A later read-only listing of
`/var/tmp/mvh-final.BqUDoN9A`, the most recent set, agreed. `l1` and `tutor`
were empty. `adr` held no files, only the empty directories
`.claude/.cc-writes`. What created them was not observed.

## Checklist

- [x] Authenticated Claude session available. Doctor and status repeated,
  both 0.
- [x] Claude Bash sandbox verified with active settings.
- [x] Global instructions and both skills loaded from the global paths.
- [x] Human decline in Codex with the target absent.
- [x] Human decline in Claude Code with the target absent.
- [x] Fresh Claude sessions for L1, tutor and record-decision, all exit 0 and
  no files created, as reported by the user.

## Final verdict and release readiness

**Verdict.** The candidate passes clean WSL validation. No implementation
change is needed.

**Recommendation.** Ready to release as v0.1. The README, decision log and
installation guide now reflect the completed validation. Committing and tagging remain the user's decision.

**Candidate unchanged.** At validation closeout `HEAD` was still
`c411d3a6e68c3c415566e51105bbea6f420eee3c` and `git diff HEAD` was empty.
This record was the only untracked addition. The deployed instructions and
skills matched the digests above, and Claude settings kept the follow-up digest.

### Remaining limitations

- Ordinary rollback on the dedicated home stops with `Local change` because of
  the added `theme` key. Use `--keep-settings` there.
- `failIfUnavailable` was checked as configuration only on this distribution.
- The Claude allowed write used the session scratchpad, not the project directory.
- The fresh Claude session results rest on the user's summary, without retained
  outputs. They were observed with `--model opus` only.
- Codex tutor passed on behavior, without an event showing the skill file loaded.
- Network restrictions, ACL inheritance and power loss were not tested. The
  credential review covered the candidate tree, not the Git history.
- The other [residual risks](native-security.md#residual-risks) still apply.
