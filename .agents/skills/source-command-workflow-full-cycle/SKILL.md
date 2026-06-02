---
name: "source-command-workflow-full-cycle"
description: "Run the Codex full-cycle workflow with project custom agents"
---

# source-command-workflow-full-cycle

Use this skill when the user asks to run the migrated source command `workflow-full-cycle` in Codex.

## Codex Agents

Codex project custom agents are registered in `.codex/agents/*.toml`:

- `pm`
- `planner`
- `explorer`
- `generator`
- `reviewer`
- `tester`

Use those custom agents when the current Codex surface can invoke them. If project custom-agent invocation is unavailable, pass the matching `.codex/agents/{role}.toml` contract to an available child agent. Use main-thread fallback only when no agent tool is available, child-agent creation/resume fails, `agent thread limit reached` occurs, or the user explicitly asks for main-thread execution.

## Rules

- Read `harness/rules/workflow-rules.md` before orchestration and obey its Codex custom-agent workflow rules.
- PM discussion stays in the main thread until the user confirms the spec.
- Planner, Explorer, Generator, Reviewer, and Tester must run in child agents whenever an agent tool is available.
- Use `.codex/agents/*.toml` as the Codex workflow role contracts.
- Run stages strictly in the order declared by `harness/workflow/full-cycle.md`; do not parallelize sequential stages for speed.
- Reuse or resume an existing same-role agent in the current session before spawning a new one.
- Stop at every `pause = true` stage and wait for user confirmation.
- If project custom-agent invocation is unavailable, read `.codex/agents/{role}.toml` and pass that role contract to an available child agent with a bounded handoff packet.
- Use main-thread fallback for Planner/Explorer/Generator/Reviewer/Tester only when no agent tool is available, child-agent creation or resume fails, `agent thread limit reached` occurs, or the user explicitly asks for main-thread execution; record the limitation.
- Do not route Codex stages through `.agents/agents/*.md`; Codex custom agents live in `.codex/agents/*.toml`.
- Each delegated stage gets a `Codex handoff packet` with stage id, role name, target project path, input paths, output path, and one concrete task.
- Do not fork the full parent conversation context into stage agents.
- Stage agents must not spawn child agents, route sibling stages, or continue the workflow.
- Close completed stage agents when no later `pause`, `loop_back`, or same-role reuse can target them.
- Each stage writes detailed output to `openspec/changes/{topic}/` and returns only a short summary.

## Execution

1. Discuss requirements and write `openspec/specs/{topic}.md`.
2. Pause for user confirmation.
3. Read `harness/workflow/full-cycle.md` frontmatter and route stages in order.
4. Initialize workflow state:
   `python -c "from harness.state.workflow_state import WorkflowState; WorkflowState.init('{topic}', ['explorer', 'tester'])"`
5. For each stage:
   - substitute `{topic}`
   - skip unmet `condition`
   - invoke the matching Codex custom agent when available, otherwise use an available child agent with the matching TOML contract
   - pass only the Codex handoff packet
   - keep only the returned summary in the main thread
   - stop for user confirmation when `pause = true`
6. Follow `on_blocked` loop rules from `harness/workflow/full-cycle.md`.

## Finish

- Summarize stage outputs.
- Run `python harness/scripts/check_structure.py`.
- Run focused validation commands named by the stage artifacts.
- Record new actionable errors or improvements manually in `harness/feedback/error-log.md` or `harness/feedback/improvement-log.md`.
- If maintenance becomes broad or requires file edits, route it to `harness_maintainer` with a bounded `Codex handoff packet`.
