---
name: "Workflow: Implement"
description: Codex implementation workflow for an existing spec and plan.
category: Workflow
tags: [workflow, implement, codex]
---

# Implement Workflow

Run implementation from an existing spec and plan.

## Prerequisites

- `openspec/specs/{topic}.md`
- `openspec/changes/{topic}/plan.md`

If either file is missing, ask the user to run the full-cycle workflow first.

## Orchestration

Read `harness/workflow/implement.md` frontmatter and route stages in order with Codex custom agents from `.codex/agents/*.toml`.

Initialize workflow state:

```powershell
python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['explorer', 'tester'])"
```

For each stage, substitute `{topic}`, skip unmet `condition` stages, and invoke the stage agent with a `Codex handoff packet`: stage id, role name, target project path, input paths, output path, and one bounded task. Keep only summaries and honor `pause` fields.

Do not fork the full parent conversation context into stage agents. Reuse or resume an existing same-role agent when possible. Stage agents must not spawn child agents or route sibling stages. Close completed stage agents when no later `pause`, `loop_back`, or same-role reuse can target them.

## Local Context Boundary

- Subagents may read only target-local artifacts passed by path plus the target project's `AGENTS.md`, `harness/project-map/`, `harness/rules/`, and explicit workflow outputs.
- Do not require subagents to backread source harness repository history, source rules, historical OpenSpec changes, or feedback logs.
- Missing target-local context must become a question, risk, or blocker instead of a guessed source-project default.

## Loop Markers

- Explorer loop: `严重程度: 阻塞` in `recon.md` routes to `planner-replan`.
- Tester loop: `结论: 阻塞` in `test-report.md` routes to `generator-fix`.

Use workflow state and feedback signal recording for loop decisions.

## Finish

Run `python harness/scripts/check_structure.py` and the focused validation commands named by the stage artifacts. Record new actionable errors or improvements manually in `harness/feedback/error-log.md` or `harness/feedback/improvement-log.md`; if this maintenance becomes broad or requires file edits, route it to `harness_maintainer` with a bounded `Codex handoff packet`.
