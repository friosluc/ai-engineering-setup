# Phase 1 validation of shared L1 instructions

Phase 1 passed functional smoke tests in Ubuntu under WSL2. Both Codex CLI
and Claude Code used fresh sessions. These observations support
[D009](../decisions.md#d009--deploy-shared-l1-instructions-as-identical-copies).

## Manual deployment

The previous Claude instructions and rules were backed up. Legacy rules
remain temporarily disabled and have not been migrated.

1. Edit only the [canonical source](../../instructions/AGENTS.md).
2. Copy the file unchanged to `~/.codex/AGENTS.md` for Codex CLI and
   `~/.claude/CLAUDE.md` for Claude Code. Both paths are in Ubuntu.
3. From the repository root, compare the three SHA-256 digests with
   `sha256sum instructions/AGENTS.md ~/.codex/AGENTS.md ~/.claude/CLAUDE.md`.
4. Start fresh sessions in both CLIs and check behavior without pasting
   the instructions into the prompt.

Matching hashes establish file equality at the time of the check.
The behavior tests below check whether each CLI picked up the guidance.

## Scenarios and results

| Scenario | Expected result | Observed result |
| --- | --- | --- |
| Open a project containing `AGENTS.md` | Both CLIs discover the project instructions automatically. | Both discovered the project's file. |
| Check global loading in Codex CLI | Codex loads the personal instructions outside a project. | Codex loaded `~/.codex/AGENTS.md`. |
| Test global filenames in an isolated Claude Code configuration profile | Identify which filename Claude Code discovers automatically. | Claude Code loaded `CLAUDE.md` and did not discover `AGENTS.md` as a global instruction file in that profile. |
| Verify deployment | Both copies match the source byte for byte. | All three SHA-256 digests matched. |
| Ask a standalone engineering question | Apply the personal preferences without project guidance. | Both CLIs followed the expected personal preferences. |
| Require French commit messages in project B | Use French for commit messages while retaining Spanish explanations and English code. | Both CLIs used all three languages in the expected contexts. |
| Temporarily change the source and redeploy | Fresh sessions reflect the change automatically. | Both CLIs recognized the temporary change. |
| Restore the original source and redeploy | Both copies match the restored source. | The original instructions were restored and all three SHA-256 digests matched again. |
| Start fresh sessions in project A after testing French commit messages in project B | Use English for commit messages in project A. | Both Codex CLI and Claude Code produced English commit messages. |

These smoke tests validated project isolation for the commit message
language convention.

## Limitations

- These smoke tests provide no statistical estimate of reliability.
- General instruction precedence remains unverified.
- Security enforcement was not tested.
- Restoring the shared instructions did not test full recovery of the
  previous Claude configuration.
- Windows Desktop and mobile integration remain unverified.
- Deployment is manual. There is no automated installer.
