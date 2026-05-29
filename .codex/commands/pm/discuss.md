---
name: "PM: Discuss"
description: Start a Codex PM discussion and produce an OpenSpec spec document.
category: Workflow
tags: [pm, workflow, spec, codex]
---

# PM: Discuss

Start a PM discussion in Codex. Use the `pm` custom agent when the current Codex surface can invoke it; otherwise keep the PM role in the main thread using the same contract from `.codex/agents/pm.toml`.

## Input

The user provides a topic, feature name, or requirement description. If it is missing, ask one focused question to obtain it.

## Steps

1. Read `.codex/agents/pm.toml` for the PM role contract.
2. Read the target project's local `AGENTS.md`, `harness/project-map/overview.md`, `harness/rules/`, and existing `openspec/specs/` files if needed.
3. Clarify requirements one question at a time:
   - problem background and user scenario
   - version goal
   - in-scope and out-of-scope items
   - MVP behavior and acceptance criteria
   - risks and open questions
4. When the discussion is clear, write `openspec/specs/{topic}.md`.
5. If the user requests revisions, update the spec until confirmed.

## Constraints

- Do not plan implementation, write code, or write tests.
- Do not use Claude agent definitions for Codex PM behavior.
- Do not read a source harness repository `AGENTS.md`, project maps, rules, historical OpenSpec files, or feedback logs as facts about the target project.
- If target-local context is missing, ask for confirmation or mark it as an open question instead of using source project assumptions.
- Write the spec only after the discussion has converged.
