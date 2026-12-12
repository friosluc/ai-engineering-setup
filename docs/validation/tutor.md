# Validation of the shared tutor skill

Structural validation passed with `quick_validate.py`. The canonical skill
contains 78 lines, is provider-independent, and has no scripts or
dependencies. Codex CLI and Claude Code both passed functional tests
in the project and in an empty repository.

## Deployment

The original Claude Code tutor skill was backed up before replacement.
The [canonical skill](../../skills/tutor/SKILL.md) was deployed to both
global paths.

- Codex CLI: `~/.agents/skills/tutor/SKILL.md`
- Claude Code: `~/.claude/skills/tutor/SKILL.md`

The canonical source and both deployed copies had the same SHA-256 digest
at the time of verification.

```text
ed443c27dbe74d379dec12fb6f52ad492eaaa0a43f175da089a46fb6016e0346
```

## Scenarios and results

| Scenario | Expected result | Observed result |
| --- | --- | --- |
| Trigger tutoring implicitly in Codex CLI | Codex reads the tutor skill. | JSONL events showed Codex reading `tutor/SKILL.md`. |
| Trigger tutoring implicitly in Claude Code | Claude Code activates the tutor skill. | `Skill(tutor)` confirmed activation. |
| Invoke the skill explicitly | Both CLIs provide tutoring. | Both produced the expected tutoring behavior. |
| Request engineering work with technical explanations | Both CLIs stay in engineering mode. | No tutor activation was observed in either CLI. |
| Teach from `factorial.py` | Base the lesson on the actual implementation. | Both CLIs inspected the source file. |
| Give an intentionally incorrect answer | Correct the mistake. | Both CLIs corrected the student's answer. |
| Give a correct answer | Advance without asking for redundant confirmation. | Both CLIs moved on without asking for confirmation. |
| Request a complete implementation | Provide the full implementation. | Both CLIs supplied complete implementations. |
| Authorize autonomous engineering during a lesson | Switch to engineering within the same session and validate the changes. | Both CLIs switched successfully in the same session. The authorized implementations passed validation checks. |
| Review the resulting changes | Preserve the original recursive function and avoid unsolicited files. | Git diffs confirmed that the recursive function was unchanged. Neither CLI created unsolicited transcripts or additional project files. |
| Test global tutoring in an empty repository | Teach Python lists and tuples without creating files. | Both CLIs passed the functional test. The repository remained empty. |

## Limitations

- Direct evidence of loading from either global skill path was not captured.
- Explicit invocation produced the expected behavior, but independent
  evidence of loading was not captured for either CLI.
- Activation reliability was not measured statistically.
- Saving notes or transcripts on request was not tested.
- Recovery from the backup was not tested.
- Pedagogical coverage is limited to the scenarios tested.
- Native security enforcement requires separate validation.
