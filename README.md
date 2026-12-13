# AI Engineering Harness

Use Codex or Claude Code in Ubuntu on WSL2 with shared engineering
practices and a single set of instructions per project. The v0.2 candidate
adds a project template and documents native Desktop and mobile access.
The v0.1 installer and tests are frozen.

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
- Access local WSL2 sessions through Codex Desktop, mobile or Claude
  Remote Control.
  See [observed behavior and limits](docs/validation/multi-device.md).

## Installation and recovery

Follow the [installation and recovery guide](docs/validation/installation-recovery.md)
from a trusted Linux checkout. Rehearse in a temporary home first.
Configure [Codex CLI defaults](docs/user-guide.md#codex-en-ubuntu) separately.

## Known limitations

- `doctor` checks both providers even when only one is used.
- Claude Code requires [2.1.277+ for native AGENTS.md](https://code.claude.com/docs/en/memory#agentsmd).
  Legacy Claude files can suppress discovery. User-level
  [`allowUnsandboxedCommands: false` precedence](https://code.claude.com/docs/en/settings-reference#sandboxallowunsandboxedcommands)
  requires 2.1.285+. Review project settings before granting trust.
- Mobile sandbox and approval enforcement were not independently proven.
  CLI resumption may encounter an active session lock.

For this personal harness, cloud execution, custom orchestration,
synchronization between environments, additional automation and mandatory
task briefs are unplanned. See the
[decision log](docs/decisions.md) for scope and rationale.
