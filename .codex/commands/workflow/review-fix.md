---
name: "Workflow: Review Fix"
description: Codex workflow for fixing Reviewer findings by class.
category: Workflow
tags: [workflow, review-fix, codex]
---

# Review Fix Workflow

Use this workflow to process `openspec/changes/{topic}/review.md`.

## Prerequisites

- `openspec/changes/{topic}/review.md`
- The user provides the topic name.

## Routing

Read only the review summary and class counts:

- Third class requirement/spec issues -> PM in main thread or `pm` custom agent.
- Second class implementation deviations -> `planner`.
- First class small fixes -> `generator`.
- Final verification -> `tester`.

Use `.codex/agents/*.toml` role contracts for all Codex stages.

## Local Context Boundary

- Each stage reads only the target project's local spec/review/plan artifacts, `AGENTS.md`, `harness/project-map/`, and `harness/rules/`.
- Do not route a stage with source harness project maps, source rules, historical OpenSpec archives, or feedback logs unless the user explicitly provides them as inputs.
- Missing local context should be treated as an open question, risk, or blocker according to the receiving agent contract.

## Orchestration

Read `harness/workflow/review-fix.md` frontmatter, skip unmet `condition` stages, and invoke Codex custom agents with a `Codex handoff packet`: stage id, role name, target project path, input paths, output path, and one bounded task.

Do not fork the full parent conversation context into stage agents. Reuse or resume an existing same-role agent when possible. Stage agents must not spawn child agents or route sibling stages. Close completed stage agents when no later `pause`, `loop_back`, or same-role reuse can target them.

Initialize workflow state:

```powershell
python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['tester'])"
```

## Tester Loop

If `test-report.md` contains `结论: 阻塞`, route to `generator-test-fix`, then back to `tester`, subject to workflow-state loop checks.

## Finish

Run `python harness/scripts/check_structure.py` and the focused validation commands named by the review-fix artifacts. Record new actionable errors or improvements manually in `harness/feedback/error-log.md` or `harness/feedback/improvement-log.md`; if this maintenance becomes broad or requires file edits, route it to `harness_maintainer` with a bounded `Codex handoff packet`.
