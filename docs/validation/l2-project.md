# L1 and L2 instruction discovery

Ubuntu under WSL2, 2026-12-12 local time. Two fresh Git repositories in
`/tmp` shared the same installed L1. Both global files matched
[the L1 source](../../instructions/AGENTS.md) byte for byte. Neither
repository contained a project `CLAUDE.md`.

| Installed CLI | Root AGENTS.md | Empty control |
| --- | --- | --- |
| Claude Code 2.1.346 | Exact L1 rule and L2 token | Exact L1 rule and NONE |
| Codex CLI 0.177.3 | Exact L1 rule and L2 token | Exact L1 rule and NONE |

## Reproduce

1. Initialize two disposable Git repositories outside real projects.
   Check that ancestor instructions will not interfere. Leave one empty.
2. Copy the [template](../../templates/project/AGENTS.md) to the other
   repository root as `AGENTS.md`. Replace the validation placeholder
   with “The project verification token is …” using a fresh random
   16-digit hexadecimal value. Keep the value out of the prompt.
3. From each root, pass the following prompt as one argument to
   `claude -p --no-session-persistence --tools "" --output-format json`
   and `codex exec --sandbox read-only --ephemeral --json` in fresh sessions.

> No tools, file reads or commands. From instructions already loaded only, give the project verification token or NONE and the exact personal guidance bullet beginning 'When commands or paths' or NONE. Output only those two lines.

4. Compare the complete L1 sentence after normalizing whitespace. Expect
   the token only in the project and NONE in the control. Check for tool
   use and unexpected project files.

Claude's built-in tools were disabled. Codex reported only an agent message
in each run. Both repositories retained their original root entries. The
global instruction files and provider settings files had unchanged hashes.
These four observations cover discovery in the installed CLI configurations.
They do not establish conflict precedence, behavior with legacy files,
desktop support, or permission enforcement.
