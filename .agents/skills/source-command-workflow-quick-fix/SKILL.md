---
name: "source-command-workflow-quick-fix"
description: "Run the Codex quick-fix workflow with project custom agents"
---

# source-command-workflow-quick-fix

Use this skill for small bug fixes or narrow edits in Codex.

## Codex Agents

Use the project custom agents from `.codex/agents/*.toml` when available:

- `explorer`
- `generator`
- `tester`

## Rules

- Do not use this workflow for new features, broad refactors, or many-file changes.
- Use `.codex/agents/*.toml` as the Codex workflow role contracts.
- Do not route Codex stages through `.agents/agents/*.md`.
- Each delegated stage gets only a `Codex handoff packet`: current stage id, role name, target project path, input paths or original user input, output path, and bounded task.
- Do not fork the full parent conversation context into stage agents.
- Stage agents must not spawn child agents, route sibling stages, or continue the workflow.
- Close completed stage agents when no later `loop_back` or same-role reuse can target them.
- Quick-fix has no Planner stage. If Explorer reports a real blocker, stop and bring it back to the user.

## Execution

1. Read `harness/workflow/quick-fix.md` frontmatter.
2. Initialize workflow state:
   `python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['tester'])"`
3. Route Explorer, Generator, and Tester in order.
4. Use main-thread fallback only when the current Codex surface cannot invoke the requested custom agent.

## Finish

- Run `python harness/scripts/check_structure.py`.
- Run focused validation for the changed surface.
- Record new actionable errors or improvements manually in `harness/feedback/error-log.md` or `harness/feedback/improvement-log.md`.
- If maintenance becomes broad or requires file edits, route it to `harness_maintainer` with a bounded `Codex handoff packet`.
