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

For each stage, substitute `{topic}`, skip unmet `condition` stages, invoke the stage agent with bounded file-path-only context plus the target project path, keep only summaries, and honor `pause` fields.

## Local Context Boundary

- Subagents may read only target-local artifacts passed by path plus the target project's `AGENTS.md`, `harness/project-map/`, `harness/rules/`, and explicit workflow outputs.
- Do not require subagents to backread source harness repository history, source rules, historical OpenSpec changes, or feedback logs.
- Missing target-local context must become a question, risk, or blocker instead of a guessed source-project default.

## Loop Markers

- Explorer loop: `严重程度: 阻塞` in `recon.md` routes to `planner-replan`.
- Tester loop: `结论: 阻塞` in `test-report.md` routes to `generator-fix`.

Use workflow state and feedback signal recording for loop decisions.

## Finish

Run `python harness/scripts/generate_rule_evolution.py`, then `python harness/scripts/diagnose_and_fix.py`.
