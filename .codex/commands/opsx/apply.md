---
name: "OPSX: Apply"
description: Codex mirror for implementing tasks from an OpenSpec change.
category: Workflow
tags: [workflow, artifacts, experimental, codex]
---

# OPSX: Apply

Implement pending tasks from an OpenSpec change.

## Input

The user may provide a change name. If omitted, infer only when unambiguous; otherwise list active changes and ask the user to choose.

## Steps

1. Select the change and announce it.
2. Run `openspec status --change "<name>" --json` to identify schema and task artifact.
3. Run `openspec instructions apply --change "<name>" --json`.
4. Read every path listed in `contextFiles`.
5. Show progress and remaining tasks.
6. Implement pending tasks one at a time, keeping changes scoped.
7. Mark each completed task checkbox immediately.
8. Pause if the task is unclear, implementation reveals a design issue, or a blocker appears.

## Output

Report completed tasks, overall progress, and whether the change is ready to archive.

## Guardrails

- Always read CLI-provided context files before implementation.
- Do not guess through ambiguous tasks.
- Keep edits minimal and task-scoped.
- Use the project workflow agents when a task maps cleanly to Planner, Explorer, Generator, Reviewer, or Tester responsibility.
