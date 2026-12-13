# Codex access across devices

Evidence from [issue #1](https://github.com/friosluc/ai-engineering-setu/issues/1)
on 2026-12-12 local time in Ubuntu WSL2 at `4340e7b`. The issue checks preceded
the L2 template. User reports below supplement those checks.

## Execution and instructions

- [Early Desktop checks](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7664496664)
  ran in Windows PowerShell. [Enabling the WSL connection](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665097209)
  did not move that conversation to Linux.
- [Desktop in Ubuntu](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665146395)
  ran Bash directly, matched the Git root and revision, showed active L1
  and listed both skills. This check established discovery only.
- [Mobile-initiated check](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665291750)
  confirmed WSL2, the same checkout and matching L1. Both skills matched
  their sources and passed explicit exercises, a Git explanation and an
  ADR review that recognized D008. The shell could not identify the phone
  or transport independently.

## Continuity and controls

[Matching environment and recalled context](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665331259)
initially suggested continuity. The [follow-up investigation](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665398010)
found two distinct threads visible in Desktop history for the same WSL
project. The issue independently confirms shared checkout access.

**User confirmation.** The user subsequently confirmed a successful
Android-to-Desktop handoff in Codex. This is a separate report from the
two-thread investigation. CLI resumption remains unverified and may
encounter an active session lock.

**Claude Remote Control.** The user also confirmed successful mobile use
of Claude Code running in Ubuntu WSL2 through [Remote Control](https://code.claude.com/docs/en/remote-control).
This was a user validation of the workflow. No independent Claude mobile
approval or sandbox probes were recorded.

[Desktop shell probes](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665505203)
confirmed creation in the workspace and allowed temporary locations,
denials in protected paths and blocked IPv4/IPv6 TCP socket creation.
Desktop approval prompts were not exercised. The Codex mobile check reported policy
and kernel indicators only. Neither write/network denials nor approval
handling were independently tested on mobile. Keep the [CLI evidence](native-security.md)
separate. The [cloud assessment](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665554110)
ran locally and established no cloud runtime result.

## Workspace cleanup

[Eight of nine fixtures were archived](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665865970).
At the [last check](https://github.com/friosluc/ai-engineering-setu/issues/1#issuecomment-7665931651),
`~/projects/harness-probe.AX2fBN` remained a Codex process's working
directory. Leave it in place while occupied. Cleanup is independent of
the release.
