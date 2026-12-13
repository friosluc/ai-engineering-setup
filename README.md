# AI Engineering Harness

Use Codex or Claude Code in Ubuntu on WSL2 with shared engineering
practices and a single set of instructions per project. The proposed
v0.2 release adds a project template and documents native access from
Codex Desktop and mobile. The v0.1 installer and tests are frozen.

## Architecture

| Layer | Responsibility | Where it lives |
| --- | --- | --- |
| L0 | Execution and permissions | Ubuntu, provider tools and native controls |
| L1 | Personal preferences and two skills | [Shared instructions](instructions/AGENTS.md) and [skills](skills/) |
| L2 | Project conventions, commands and checks | One root `AGENTS.md` per participating project |
| L3 | Objective, constraints and acceptance criteria | The current request |

Project conventions can specialize personal preferences. Instructions
cannot grant permissions. Verify controls in the environment doing the work.

## Quick start

1. If L1 is missing, follow [installation and recovery](#installation-and-recovery).
2. Open a trusted project in Ubuntu. Review existing instructions first.
   When useful, adapt the [L2 template](templates/project/AGENTS.md) to
   the repository's actual commands and boundaries.
3. Start either CLI from the project root. Describe one outcome, review
   the changes and check the evidence. See the [user guide](docs/user-guide.md)
   for provider selection, project setup and device access.

## Current capabilities

- Deploy and recover personal instructions, `tutor`, `record-decision`
  and three Claude sandbox settings. See [clean WSL results](docs/validation/clean-wsl.md).
- Load [L1 and L2 together](docs/validation/l2-project.md) in the tested
  CLIs without a project `CLAUDE.md`.
- Access a connected Ubuntu workspace through Codex Desktop and mobile.
  See [observed behavior and limits](docs/validation/multi-device.md).

## Installation and recovery

Use a trusted Linux checkout and Python 3.13 or later (3.13 and 3.14 tested).
Rehearse in a disposable home from the checkout root. Initial `doctor`
returns 1 for missing files. The last step retains the trial settings file.

```bash
trial=$(mktemp -d)
python3 harness.py doctor --home "$trial"
python3 harness.py install --home "$trial" --dry-run
python3 harness.py install --home "$trial"
python3 harness.py status --home "$trial"
python3 harness.py update --home "$trial"
python3 harness.py rollback --home "$trial" --dry-run
python3 harness.py rollback --home "$trial" --keep-settings
```

Before targeting a real home, review [prerequisites, conflicts and rollback](docs/validation/installation-recovery.md).

## Known limitations

- `doctor` checks both providers even when only one is used.
- Review legacy Claude instruction files before adopting L2.
- Mobile sandbox and approval enforcement were not independently proven.
  CLI resumption may encounter an active session lock.
- One [validation directory](docs/validation/multi-device.md#workspace-cleanup)
  remained occupied at the last check.

Cloud execution, custom orchestration, synchronization between environments,
additional automation and mandatory task briefs are unplanned. See the
[decision log](docs/decisions.md) for scope and rationale.
