---
name: "source-command-workflow-implement"
description: "Run the Codex implement workflow with project custom agents"
---

# source-command-workflow-implement

Use this skill when the user asks to continue implementation from an existing spec and plan.

## Prerequisites

- `openspec/specs/{topic}.md`
- `openspec/changes/{topic}/plan.md`

## Codex Agents

Use the project custom agents from `.codex/agents/*.toml` when available:

- `explorer`
- `generator`
- `reviewer`
- `tester`

## Rules

- Use `.codex/agents/*.toml` as the Codex workflow role contracts.
- Do not route Codex stages through `.agents/agents/*.md`.
- Each delegated stage gets only the current stage id, input paths, output path, and bounded task.
- Detailed work goes into `openspec/changes/{topic}/`; the main thread keeps only summaries.

## Execution

1. Read `harness/workflow/implement.md` frontmatter.
2. Initialize workflow state:
   `python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['explorer', 'tester'])"`
3. Route each stage in order, honoring `condition`, `pause`, and loop rules.
4. Use main-thread fallback only when the current Codex surface cannot invoke the requested custom agent.

## Finish

- Run `python harness/scripts/generate_rule_evolution.py`.
- Run `python harness/scripts/diagnose_and_fix.py`.
