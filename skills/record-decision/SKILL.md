---
name: record-decision
description: Draft or record an architecture decision record (ADR) when a user proposes, adopts, defers, or replaces a consequential engineering choice.
---

# Record a decision

Capture choices that future maintainers will need to understand, such as
architecture boundaries, compatibility commitments, or accepted trade-offs.
Skip routine implementation details with no lasting impact.

## Find the decision log

Check project documentation for the relevant decision log or ADR directory.
Read its guidance, recent entries, and any related decisions. Follow the
project's language, format, date conventions, identifiers, ordering, and links.
Check for an existing record of the same decision before assigning a new ID.

If there is no log, propose `docs/decisions.md` with a chronological list of
entries numbered from D001. Use the following fields for a new log only.

- Short title, ID, date, and status
- Context and constraints
- Decision and rationale
- Alternatives considered
- Consequences and follow-up work
- References to decisions replaced, if applicable

## Establish the facts

Use the conversation and project evidence. Never invent rationale, alternatives,
or user approval. Mark missing details as unknown or omit optional fields.
Ask for clarification if a gap changes the meaning or status of the decision.

Map the following states to the project's terminology.

- **Proposed** means the choice is under consideration.
- **Accepted** requires evidence of approval by the decision maker.
- **Deferred** means the decision maker explicitly postponed the choice.
- **Superseded** means an accepted replacement has displaced the decision.

## Draft or record

Approval of a choice and permission to edit the log are separate. For a draft
request or without write authorization, present the ADR and any proposed
status changes in the response only. An accepted choice can appear in a draft.

When authorized to record, edit only the decision records in scope. Create a
new log only if authorization covers its creation. Never edit project
instructions automatically.

Preserve historical entries and their original reasoning. When an accepted
decision replaces an earlier one, mark the earlier record as Superseded,
link it to its replacement, and reference the earlier ID in the new ADR.
If either edit is outside scope, draft the linked changes together and
explain what remains pending. A proposed replacement leaves the current
decision in force.

## Report

Check IDs, status, and cross-references against the log. Show the resulting
ADR, identify its actual or proposed location, and state what was written
or left as a draft. Flag related documentation or project instructions that
may need updates, citing specific sections and explaining why.
