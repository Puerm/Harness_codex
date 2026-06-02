---
name: "Workflow: Full Cycle"
description: Codex full development cycle: PM -> Planner -> Explorer -> Generator -> Reviewer -> Tester.
category: Workflow
tags: [workflow, full-cycle, codex]
---

# Full Cycle Workflow

Run the complete Codex harness workflow for a confirmed topic.

## Prerequisite

The user must provide a kebab-case topic. If missing, ask: "你要开发什么功能？（提供 kebab-case 名称，如 add-note-feature）"

## Stage 0: PM Discussion

Run PM discussion in the main thread or through the `pm` custom agent. Use `.codex/agents/pm.toml` as the role contract. Write the confirmed spec to `openspec/specs/{topic}.md`, then pause for user confirmation.

## Orchestration

Read `harness/workflow/full-cycle.md` frontmatter and route stages in order. Use Codex custom agents from `.codex/agents/*.toml` when available.

Initialize workflow state:

```powershell
python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['explorer', 'tester'])"
```

For each stage:

1. Substitute `{topic}` in inputs and outputs.
2. Skip unmet `condition` stages.
3. Invoke the matching Codex custom agent with a `Codex handoff packet`: stage id, role name, target project path, topic, input paths, output path, and one bounded task.
4. Keep only the returned summary in the main thread.
5. Pause for user confirmation when `pause = true`.
6. When `on_blocked` exists, inspect only the first section of the output file for the required loop marker.

Do not fork the full parent conversation context into stage agents. Reuse or resume an existing same-role agent when possible. Stage agents must not spawn child agents or route sibling stages. Close completed stage agents when no later `pause`, `loop_back`, or same-role reuse can target them.

## Local Context Boundary

- The orchestrator passes target project path and artifact paths only; subagents read target-local `AGENTS.md`, `harness/project-map/`, and `harness/rules/` themselves.
- The orchestrator must not ask subagents to read source harness repository context, historical OpenSpec archives, or feedback logs as target-project facts.
- If target-local context is absent, route the stage by asking the user, recording an open question/risk, or accepting the subagent's blocker marker. Do not fill the gap with source project assumptions.

## Loop Markers

- Explorer loop: `openspec/changes/{topic}/recon.md` contains `严重程度: 阻塞` -> route to `planner-replan`, then back to `explorer`.
- Tester loop: `openspec/changes/{topic}/test-report.md` contains `结论: 阻塞` -> route to `generator-fix`, then back to `tester`.

Use `WorkflowState.record_stage`, `WorkflowState.should_continue_loop`, and `FeedbackEngine` as described in the workflow file. Stop and ask the user when the loop no longer improves or exceeds the configured limit.

## Finish

Summarize stage outputs. Run `python harness/scripts/check_structure.py` and the focused validation commands named by the stage artifacts. Record new actionable errors or improvements manually in `harness/feedback/error-log.md` or `harness/feedback/improvement-log.md`; if this maintenance becomes broad or requires file edits, route it to `harness_maintainer` with a bounded `Codex handoff packet`.
