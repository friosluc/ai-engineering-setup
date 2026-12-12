# Validation of the shared record-decision skill

Structural validation passed. Codex CLI and Claude Code both passed
project-level functional tests. Global functional tests also passed in
an empty repository.

## Deployment

The original Claude Code skill was backed up before replacement.
The [canonical skill](../../skills/record-decision/SKILL.md) was deployed
to both global paths.

- Codex CLI: `~/.agents/skills/record-decision/SKILL.md`
- Claude Code: `~/.claude/skills/record-decision/SKILL.md`

The canonical source and both deployed copies had the same SHA-256 digest
at the time of verification.

```text
615e3f80f14b269b233f2202a65d8c9d370990fc3e580993ffce59cc359be333
```

## Scenarios and results

| Scenario | Expected result | Observed result |
| --- | --- | --- |
| Invoke the project skill explicitly and implicitly in Claude Code | Claude Code activates the skill in both cases. | Both activation modes were confirmed. |
| Trigger the project skill implicitly in Codex CLI | Codex reads the project skill. | JSONL events showed Codex reading the project's `SKILL.md`. |
| Invoke the project skill explicitly in Codex CLI | Codex loads the skill and produces the requested result. | The result was correct. Direct evidence of loading was not captured. |
| Draft a decision | Leave project files unchanged. | Git confirmed that drafting left files unchanged. |
| Authorize recording a decision | Record the decision. | Git diffs confirmed the new decision. |
| Authorize superseding an existing decision | Supersede the existing decision. | Git diffs confirmed the existing decision was superseded. |
| Draft with the global skill in an empty repository | Produce a draft without creating project files. | Global draft tests passed and created no project files. |

## Limitations

- Direct evidence of loading from either global skill path was not captured.
- Recovery from the backup was not tested.
- Automatic activation reliability was not measured statistically.
- Some outputs included inferred technical consequences.
- Native security enforcement requires separate validation.
