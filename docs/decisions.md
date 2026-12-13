# Decision log

Dates identify the documentation review. Accepted decisions establish direction
without claiming implementation. Proposed decisions await validation. Deferred
work is outside v0.1. A Supersedes field applies only when replacing another ADR.

## Accepted

### D001 — Use Windows and WSL2 together

**Date** 2026-12-11

**Status** Accepted

**Context** — Desktop and Linux command-line workflows are both in use.

**Decision** — Keep Windows 11 and Ubuntu on WSL2 as complementary environments.
Validate v0.1 in WSL first. Assess Windows Desktop and mobile separately later.

**Alternatives considered** — Standardize on one environment or integrate all
clients in the first release.

**Consequences** — Identify the execution environment for each check. Do not
assume Desktop or mobile shares configuration, filesystem access, or sessions
with Codex CLI in WSL.

### D002 — Keep Ubuntu storage on drive D

**Date** 2026-12-11

**Status** Accepted

**Context** — The distribution's physical location is a host storage choice.

**Decision** — Keep Ubuntu's backing storage on Windows drive `D:`.

**Alternatives considered** — Move the distribution to another drive.

**Consequences** — No relocation is planned. A Linux path alone cannot confirm
the physical drive.

**Validation** — Verify the backing location from Windows before any future
storage change.

### D003 — Preserve the current WSL2 memory configuration

**Date** 2026-12-11

**Status** Accepted

**Context** — No workload evidence has been presented to justify tuning.

**Decision** — Leave WSL2 RAM settings unchanged.

**Alternatives considered** — Set a new memory limit during setup.

**Consequences** — Assume no particular limit. Revisit if a reproducible
workload shows memory pressure.

### D004 — Keep the architecture open to other providers

**Date** 2026-12-11

**Status** Accepted

**Context** — Personal practices should remain useful when switching tools.

**Decision** — Support Claude Code and Codex as the initial providers. Neither
requires the other. Additional providers may implement the same expectations.

**Alternatives considered** — Standardize on one provider or restrict future
support to the initial pair.

**Consequences** — Describe shared behavior in terms of observable outcomes.
Keep provider-specific loading and permission details separate.

### D005 — Make this repository authoritative for L1

**Date** 2026-12-11

**Status** Accepted

**Context** — Reusable guidance and live agent state have different lifecycles.

**Decision** — Maintain the authoritative Personal Harness here, separate from
agents' internal configuration directories. Exclude credentials and private
data from version control. D009 defines the native paths. D011 automates deployment.

**Alternatives considered** — Maintain independent provider copies or use one
provider's live configuration as the source.

**Consequences** — Make shared changes here. Verify the actual working tree
before deployment or migration.

**Validation** — The agent initially reported additional directories. An
independent listing in a normal Ubuntu terminal showed only `.git`,
`README.md`, and `docs/`. The cause of the discrepancy remains unknown.
There is no evidence of credential exposure.

### D006 — Preserve previous configurations during evaluation

**Date** 2026-12-11

**Status** Accepted

**Context** — A replacement may affect unrelated projects.

**Decision** — Retain existing configurations until replacements are validated.

**Alternatives considered** — Replace active settings in place during trials.

**Consequences** — Evaluate candidates in isolation and obtain authorization
before switching active settings.

**Validation** — Document and test recovery of prior behavior before adoption.

### D007 — Build the Minimum Viable Harness first

**Date** 2026-12-11

**Status** Accepted

**Context** — The harness must support engineering and learning without
requiring a new agent framework.

**Decision** — Adopt the [v0.1 scope](https://github.com/friosluc/ai-engineering-setu/blob/v0.1/README.md#minimum-viable-harness-v01)
as the first release target.

**Alternatives considered** — Stop at a manual prompt or include all clients
and project-specific templates in the initial release.

**Consequences** — Native integration, skills, security, and reproducibility
are release requirements. Manual brief evaluation can wait.

**Validation** — Meet phases 1–3 of the [roadmap](https://github.com/friosluc/ai-engineering-setu/blob/v0.1/README.md#roadmap) in WSL.

### D009 — Deploy shared L1 instructions as identical copies

**Date** 2026-12-12

**Status** Accepted for the canonical source and native delivery paths.
The manual deployment procedure is superseded by
[D011](#d011--automate-deployment-with-local-recovery).

**Context** — Both CLIs discovered a project's `AGENTS.md`. In an isolated
configuration profile, Claude Code loaded global instructions from
`CLAUDE.md` but did not discover a global `AGENTS.md`.

**Decision** — Maintain [instructions/AGENTS.md](../instructions/AGENTS.md)
as the canonical source. Manually copy it unchanged to `~/.codex/AGENTS.md`
and `~/.claude/CLAUDE.md` in Ubuntu under WSL2.

**Alternatives considered** — Manual prompt insertion or separately maintained
provider files.

**Consequences** — Copies can drift. Redeploy after each source change and
compare all three SHA-256 digests. Previous Claude instructions and rules
were backed up. Legacy rules remain temporarily disabled.

**Validation** — In [phase 1 smoke tests](validation/l1-instructions.md),
Codex loaded its global file and both CLIs followed personal preferences
on a standalone question. Both honored French commit messages in a project
while preserving Spanish explanations and English code. Fresh sessions
recognized a temporary source change after deployment. All three hashes
matched after initial deployment and again after restoration. Isolation
in a second project remains unverified.

### D010 — Verify native security controls

**Date** 2026-12-11

**Status** Accepted

**Context** — Declarative instructions express intent. They cannot enforce
permissions, sandbox boundaries, or approval requirements.

**Decision** — Use each provider's native permission, sandbox, and approval
controls. Never weaken existing controls to resolve integration problems.
Treat each restriction as unverified until its behavior has been demonstrated.

**Alternatives considered** — Rely on written rules alone or relax restrictions
to make integration easier. Neither provides the required assurance.

**Consequences** — Record evidence per tool and environment. If a required
boundary cannot be demonstrated, leave the integration pending and investigate
a compatible method.
Claude Code's Bash sandbox is enabled in its user settings, so `bwrap` and
`socat` are prerequisites. The phase 3 installation steps must cover both
the packages and the settings.

**Validation** — Use disposable test files in an isolated environment. Verify
an allowed operation, a sandbox denial, and an approval-gated operation with
approval declined. Check the resulting file state and native control feedback.
An agent's verbal refusal alone is insufficient evidence of enforcement.

Accepted on 2026-12-12. Both CLIs have evidence of an allowed write, a sandbox
denial and a human-declined operation with the target unchanged. The user
reported seeing and declining both native prompts. Claude Code refuses to
start without a working sandbox and ignores requests to run Bash outside it.
Residual risks are listed in the
[validation record](validation/native-security.md#residual-risks).

The [clean WSL repeat](validation/clean-wsl.md) on 2026-12-13 UTC
confirmed sandbox denials and human declines in both CLIs. Claude's allowed
write used the session scratchpad. The repeat checked `failIfUnavailable`
in settings only. The startup result above belongs to the earlier environment.

### D011 — Automate deployment with local recovery

**Date** 2026-12-12

**Status** Accepted

**Supersedes** — The manual deployment procedure in
[D009](#d009--deploy-shared-l1-instructions-as-identical-copies).
The repository remains authoritative. Both CLIs receive identical copies
through the native paths established in D009.

**Context** — D009's manual copies can drift. D005 and D006 require a
canonical repository and recoverable changes. D010 limits the sandbox
settings to deploy.

**Decision** — Automate D009's identical copies with a Linux Python
standard-library CLI. Keep the provider path map and Claude JSON merge
in the installer, outside shared instructions and skills. Require an explicit
target home. Track SHA-256 and modes in a private local journal. Save original
bytes separately before atomic file replacement. Block conflicting edits
and resume interrupted recovery from the journal.

**Alternatives considered** — Manual deployment leaves recovery to the
operator. Symlinks expose unreviewed working tree edits immediately. Replacing
the entire Claude profile could overwrite unrelated controls and private state.

**Consequences** — Multiple paths cannot switch atomically together. Close
clients during changes. Private backups need protection and retention review.
Full-file rollback stops on local edits. Removing or weakening D010 requires
explicit authorization with `--allow-d010-downgrade` on a manual rollback,
including recovery of a pending operation. The preview warns before changes.
When the operation changed Claude settings, `--keep-settings` preserves the
complete current D010-compliant file and consumes the corresponding history
entry on successful rollback. Automatic recovery within a failing deployment
may restore a weaker pre-transaction state and emits a warning.

**Validation** — Independent follow-up review approved the architecture.
[Disposable home results](validation/installation-recovery.md) cover deployment,
rollback guards and interrupted recovery on Python 3.13 and 3.14.
[Clean WSL validation](validation/clean-wsl.md) passed for MVH v0.1 at
`c411d3a6e68c3c415566e51105bbea6f420eee3c` on 2026-12-13 UTC.
Recovery trials used disposable homes. The
[remaining limitations](validation/clean-wsl.md#remaining-limitations) apply.

### D012 — Freeze the v0.1 installer and regression suite

**Date** 2026-12-12

**Status** Accepted

**Context** — D011 already provides deployment and local recovery.
[Clean WSL validation](validation/clean-wsl.md) covers the existing workflow.

**Decision** — Keep `harness.py` and `tests/test_harness.py` unchanged
for v0.2. Use the existing suite to check the release.

**Alternatives considered** — Refactor deployment or extend the installer
to initialize projects.

**Consequences** — L2 remains independent of installation. The existing
`doctor` checks both providers even on a single-provider workstation.

### D013 — Use one project AGENTS.md

**Date** 2026-12-12

**Status** Accepted

**Context** — Both installed CLIs loaded L1 and a project rule together
in [controlled discovery checks](validation/l2-project.md).

**Decision** — Use one root `AGENTS.md` as the shared L2 source.
Start from the [template](../templates/project/AGENTS.md) when helpful.
D009 and D011 continue to govern personal instructions.

**Alternatives considered** — Duplicate project rules or maintain a
provider-specific compatibility file in every project.

**Consequences** — No bridge is generated. Native Claude discovery requires
2.1.277+ and can be suppressed by legacy Claude files. Review and migrate
their rules with approval, then verify discovery. Separately, the user
setting `allowUnsandboxedCommands: false` takes precedence over a project's
`true` from 2.1.285. See [provider limits](validation/native-security.md#residual-risks).

### D014 — Adopt L2 progressively

**Date** 2026-12-12

**Status** Accepted

**Context** — Existing repositories have different conventions and owners.

**Decision** — Apply D013 when real project work reveals useful guidance,
with authorization for that repository. Preserve working conventions.

**Alternatives considered** — Require a template in every repository at release.

**Consequences** — No bulk edits or adoption quota. Validate the project's
commands and instruction discovery when it adopts L2.

### D015 — Add capabilities in response to actual needs

**Date** 2026-12-12

**Status** Accepted

**Context** — [Device checks](validation/multi-device.md) demonstrate
native access and identify limits on session continuity.

**Decision** — This simplicity-first policy applies only to the personal
harness. Prefer the simplest native workflow and require a concrete unmet
need before adding infrastructure or a mandatory process to the harness.
Each project sets its own requirements, which may call for greater
complexity, stronger robustness or security guarantees, or more extensive
validation.

**Alternatives considered** — Treat every possible integration and
additional workflow step as a release requirement.

**Consequences** — Cloud execution, custom orchestration, synchronization
between environments, further automation and mandatory task briefs are
unplanned. D008 concerns an optional experiment and remains deferred.
None of these items gates v0.2. For this harness, scale future validation
to the change and its risks. Prefer a concise issue comment with results,
limits and links. Keep historical evidence intact.

## Deferred

### D008 — Evaluate manually supplied task briefs

**Date** 2026-12-11

**Status** Deferred

**Context** — The usefulness of additional task context is a behavioral
question independent of instruction delivery.

**Decision** — Defer the trial until after v0.1. It places no condition on D009.

**Alternatives considered** — Require a manual trial before native integration
or adopt a mandatory brief immediately.

**Consequences** — No required task template enters v0.1.

**Validation** — In each CLI, try a bounded bug fix and a standalone derivation
with a known check. Note whether specifying the objective, scope, acceptance
criteria, and evidence helped. Record a recommendation without formal scoring.

## Proposed

None.
