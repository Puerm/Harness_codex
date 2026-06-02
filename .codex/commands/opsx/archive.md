---
name: "OPSX: Archive"
description: Codex mirror for archiving a completed OpenSpec change.
category: Workflow
tags: [workflow, archive, experimental, codex]
---

# OPSX: Archive

Archive a completed OpenSpec change.

## Input

The user may provide a change name. If omitted, run `openspec list --json` and ask the user to choose an active change.

## Steps

1. Run `openspec status --change "<name>" --json` and check artifact completion.
2. Read the tasks file when present and count incomplete tasks.
3. If delta specs exist, assess sync with main specs and ask whether to sync before archive. If sync is requested, keep it main-thread owned or route it to `harness_maintainer` with a bounded `Codex handoff packet`; do not use a generic child agent.
4. Create `openspec/changes/archive` if needed.
5. Move the change to `openspec/changes/archive/YYYY-MM-DD-<name>`.
6. Show archive location, schema, spec sync status, and any warnings.

## Guardrails

- Do not guess the change when ambiguous.
- Warn before archiving incomplete artifacts or tasks.
- Do not overwrite an existing archive target.
- Do not fork full parent conversation context into a child agent.
- Do not spawn generic child agents for sync or archive work.
