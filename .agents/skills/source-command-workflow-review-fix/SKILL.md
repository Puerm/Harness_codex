---
name: "source-command-workflow-review-fix"
description: "Run the Codex review-fix workflow with project custom agents"
---

# source-command-workflow-review-fix

Use this skill when the user asks to address an existing review report.

## Prerequisites

- `openspec/changes/{topic}/review.md`

## Codex Agents

Use the project custom agents from `.codex/agents/*.toml` when available:

- `pm` for requirement ambiguity
- `planner` for implementation-deviation repair plans
- `generator` for code/doc fixes
- `tester` for verification

## Rules

- Use `.codex/agents/*.toml` as the Codex workflow role contracts.
- Do not route Codex stages through `.agents/agents/*.md`.
- Third-category requirement issues stay in the main thread until the user confirms the updated spec.
- Each delegated stage gets only a `Codex handoff packet`: current stage id, role name, target project path, input paths, output path, and bounded task.
- Do not fork the full parent conversation context into stage agents.
- Stage agents must not spawn child agents, route sibling stages, or continue the workflow.
- Close completed stage agents when no later `pause`, `loop_back`, or same-role reuse can target them.
- Detailed work goes into `openspec/changes/{topic}/`; the main thread keeps only summaries.

## Execution

1. Read the review summary and classify remaining issues.
2. Handle requirement ambiguity with PM discussion first.
3. Read `harness/workflow/review-fix.md` frontmatter.
4. Initialize workflow state:
   `python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['tester'])"`
5. Route remaining stages, honoring `condition`, `pause`, and loop rules.
6. Use main-thread fallback only when the current Codex surface cannot invoke the requested custom agent.

## Finish

- Run `python harness/scripts/check_structure.py`.
- Run focused validation commands named by the review-fix artifacts.
- Record new actionable errors or improvements manually in `harness/feedback/error-log.md` or `harness/feedback/improvement-log.md`.
- If maintenance becomes broad or requires file edits, route it to `harness_maintainer` with a bounded `Codex handoff packet`.
