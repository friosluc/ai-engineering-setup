# AI Engineering Setup

This repository is the authoritative source for the L1 Personal Harness.
Claude Code and Codex are the initial providers. The architecture allows others. The goal is to carry engineering practices across tools
and projects while letting each tool handle execution through its native features.

**Phases 1 and 2 complete.** Codex CLI and Claude Code passed the
[shared instruction smoke tests](docs/validation/l1-instructions.md)
in Ubuntu under WSL2. Both skills passed functional tests
([tutor](docs/validation/tutor.md), [record-decision](docs/validation/record-decision.md)).
[Native security checks](docs/validation/native-security.md) confirmed sandbox
enforcement and human-declined approvals in both CLIs, with documented
residual risks. Phase 3 automation is accepted. The final 29 tests passed on
both Python 3.13.18 and 3.14.4 in temporary Linux homes.

**MVH v0.1 passed [clean WSL validation](docs/validation/clean-wsl.md)**
on 2026-12-13 UTC at `c411d3a6e68c3c415566e51105bbea6f420eee3c`.
Both CLIs demonstrated sandbox enforcement and human-declined operations.
See the [evidence limits](docs/validation/clean-wsl.md#remaining-limitations)
before applying these results to another environment.
See the [decision log](docs/decisions.md).

## Scope

The intended workflow covers Python, C/C++, Java, machine learning, and other
projects. It also supports learning, research, mathematics, and documentation.
For example, a code change may require a passing test, while a mathematical
explanation may require checking a derivation against a known case.

The reported environment includes Windows 11, Ubuntu on WSL2, Claude Code and
Codex CLI in Ubuntu, and Codex Desktop on Windows with mobile access. Git,
VS Code, Warp, and uv are available. This inventory is context, not a list of
requirements for every project.

Building an agent framework, synchronizing arbitrary provider settings, and wholesale
migration of existing provider configurations are outside v0.1. Selective
adaptation of the `tutor` and `record-decision` skills remains in scope.

## Design principles

- **KISS and YAGNI** — Start with the smallest workflow that addresses a real task.
- **Single source of truth** — Give each rule one authoritative home and reference it elsewhere.
- **Provider independence** — Express shared expectations in terms of outcomes that either tool can demonstrate.
- **Native capabilities first** — Try built-in features before adding custom tooling.
- **Progressive disclosure** — Keep common guidance short and load specialized material when relevant.
- **Least privilege** — Limit access to the files and actions needed for the task.
- **Human control** — Obtain explicit authorization for consequential actions such as publishing or replacing configuration.
- **Reproducibility** — Record the inputs, environment, and steps needed to repeat a check.
- **Evidence-based validation** — Report observed results and identify checks that were skipped.
- **Incremental improvement** — Change one practice at a time and compare the outcome with the baseline.

## Conceptual architecture

A harness is the set of instructions, constraints, and checks surrounding a task.
The levels describe where information belongs. They do not define how a provider
loads instructions or resolves conflicts.

| Level | Responsibility | Example |
| --- | --- | --- |
| L0 Infrastructure | Host, runtime, storage, installed tools, and access boundaries | Ubuntu on WSL2 and its resource settings |
| L1 Personal Harness | Reusable preferences and working practices | Report what was checked and what remains uncertain |
| L2 Project Harness | Project conventions, domain context, and validation procedures | The project's documented test command |
| L3 Task Context | Current objective, inputs, permitted changes, and acceptance criteria | Fix one failing test without changing the public API |

### Logical precedence

L2 project conventions may specialize general L1 preferences. L3 instructions
may further specialize behavior within the authorized task scope. A standalone
question can omit L2. For example, L1 may ask for validation evidence, L2 may
name the test command, and L3 may limit the run to one test.

No instruction can grant permissions or override security boundaries. If scope
is unclear, pause the affected action and clarify it with the user. This policy
describes intended behavior. Each provider's native loading order and conflict
resolution require separate verification.

### Source and enforcement

[instructions/AGENTS.md](instructions/AGENTS.md) is the canonical L1 source
(D005, D009). [harness.py](harness.py) copies it unchanged to
`~/.codex/AGENTS.md` and `~/.claude/CLAUDE.md`, verifies SHA-256 digests,
installs both shared skills and merges only the three D010 sandbox keys.

Declarative instructions cannot enforce access restrictions. D010 requires
using each provider's native permissions, sandbox, and approval controls.
Treat a restriction as unverified until observed in the relevant environment.
Preserve existing protections throughout integration.

## Installation and recovery

Use a trusted checkout in Linux and the Python standard library.
Python 3.13 is the minimum validated version.
Try an empty target first. The initial doctor check reports missing files
and exits 1 even when all executables are present.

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

Read the [bootstrap, managed boundaries and recovery procedure](docs/validation/installation-recovery.md)
before targeting a real home. The trial keeps the complete Claude settings
file and rolls back the other files. Full rollback refuses to weaken D010
unless explicitly authorized with `--allow-d010-downgrade`. Review the
dry-run warning first. Neither option forces replacement of local edits.
[Accepted D011](docs/decisions.md#d011--automate-deployment-with-local-recovery)
replaces D009’s manual copy procedure and retains its canonical source and
native paths. If installation stopped before writing Claude settings, preview
and use ordinary rollback as described in the recovery guide.

## Minimum Viable Harness v0.1

The accepted target (D007) is a versioned, reproducible installation in Ubuntu
on WSL2. Completion requires all of the following.

- One canonical instruction source used by Codex CLI and Claude Code.
- Working `tutor` and `record-decision` skills in both tools.
- Native security controls with evidence of their behavior in each tool.
- Installation steps that another clean WSL setup can reproduce.
- Versioned harness content free of credentials and private data.

Windows Desktop and mobile integration are later work. Shared configuration,
filesystem access, and session continuity with the WSL CLI are all unverified.

## Roadmap

Phases 1–3 define the v0.1 release criteria.

| Phase | Deliverable | Acceptance criteria |
| --- | --- | --- |
| 1. WSL integration (complete) | A canonical source and a documented native delivery method for each CLI (D009) | After one source edit and the documented deployment steps, fresh sessions in both CLIs reflect the change without manual prompt insertion. A project-specific convention works within its scope. |
| 2. Skills and safeguards (complete) | Both skills and a record of native control checks (D010) | In each CLI, `tutor` explains a sample problem and `record-decision` drafts an ADR from supplied facts. An allowed action succeeds, a prohibited write is blocked, and declining approval leaves the target unchanged. Existing protections remain intact. |
| 3. WSL release (clean validation passed) | Versioned v0.1 contents and installation and recovery instructions | Review the versioned files for credentials and private data. Repeat installation from the same revision in a clean WSL environment, rerun phases 1–2, and verify recovery without losing prior settings. |
| 4. Agent behavior | A short assessment of manual task briefs (D008) | Record whether the brief helped on one engineering task and one standalone question in both CLIs. Decide whether to keep, revise, or drop it. |
| 5. Windows Desktop | A separate Codex Desktop integration assessment | Document the observed configuration source, accessible test files, session continuity with WSL, and approval behavior. Mark unsupported or unverified capabilities explicitly. |
| 6. Mobile | A separate mobile access assessment | Trace a harmless task to its execution environment. Check configuration, file visibility, session continuity, and approval boundaries independently before relying on mobile access. |

## Future capabilities

These possibilities are outside v0.1. Their implementation order is open.

- Reusable project harness templates and project initialization
- Specialized skills, including machine learning
- MCP and plugin integrations
- Hooks, subagents, and automated validation
- Git worktrees and parallel development
- Collaboration between agents from different providers
- Local and cloud execution
- Harness evaluations and continuous improvement
