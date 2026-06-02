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
4. Read only the `contextFiles` needed to classify the next pending task and validate local preconditions; pass file paths, not copied file contents, to stage agents.
5. Show progress and remaining tasks.
6. Route each pending task through the Codex workflow boundary when it maps to a harness role:
   - planning or artifact mismatch -> `planner`
   - codebase validation -> `explorer`
   - implementation -> `generator`
   - review -> `reviewer`
   - verification or test work -> `tester`
7. Send each stage agent a bounded `Codex handoff packet`: change name, task id, role name, target project path, relevant input paths, output path, and one concrete task.
8. Keep only the returned summary in the main thread, then update the task checkbox only after the stage artifact and validation prove completion.
9. Reuse or resume same-role agents when possible; close completed stage agents when no later task or loop can target them.
10. Pause if the task is unclear, implementation reveals a design issue, or a blocker appears.

## Output

Report completed tasks, overall progress, and whether the change is ready to archive.

## Guardrails

- Always read CLI-provided context files before implementation.
- Do not guess through ambiguous tasks.
- Keep edits minimal and task-scoped.
- Do not fork the full parent conversation context into a task agent.
- Stage agents must not spawn child agents, route sibling tasks, or continue the workflow.
- Use the project workflow agents when a task maps cleanly to Planner, Explorer, Generator, Reviewer, or Tester responsibility; if custom-agent invocation is unavailable, use the role contract as an explicit fallback and record the limitation.
