---
name: "Workflow: Quick Fix"
description: Codex quick-fix workflow for narrow bug fixes or simple edits.
category: Workflow
tags: [workflow, quick-fix, codex]
---

# Quick Fix Workflow

Use this workflow for small bug fixes and narrow edits.

## Escalate Instead

Prefer full-cycle when the request is a new feature, changes more than three files, or changes architecture or public interfaces.

## Orchestration

Read `harness/workflow/quick-fix.md` frontmatter and route Codex custom agents from `.codex/agents/*.toml` with a `Codex handoff packet`: stage id, role name, target project path, input paths or original user input, output path, and one bounded task.

Quick-fix has no planned pause point. Pass `{user_input}` as the original user problem description. If Explorer reports a blocking issue, stop and report it to the user because quick-fix has no Planner stage.

Do not fork the full parent conversation context into stage agents. Reuse or resume an existing same-role agent when possible. Stage agents must not spawn child agents or route sibling stages. Close completed stage agents when no later `loop_back` or same-role reuse can target them.

Initialize workflow state:

```powershell
python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['tester'])"
```

## Tester Loop

If `test-report.md` contains `结论: 阻塞`, route to `generator-fix`, then back to `tester`, subject to workflow-state loop checks.

## Local Context Boundary

- Explorer, Generator, and Tester read target-local `AGENTS.md`, `harness/project-map/`, `harness/rules/`, and the stage artifacts they were passed.
- If that context is missing, Explorer/Tester should report a blocker and Generator should avoid guessing implementation details.
- Quick-fix must not substitute source harness repository assumptions for target-local facts.

## Finish

The final rule-evolution and self-diagnosis checks are orchestrator-owned maintenance, not a stage-agent responsibility. Run `python harness/scripts/generate_rule_evolution.py`, then `python harness/scripts/diagnose_and_fix.py`; if this maintenance becomes broad or requires file edits, route it to `harness_maintainer` with a bounded `Codex handoff packet`.
