---
name: "source-command-pm-discuss"
description: "Start a PM discussion in Codex and produce a spec document"
---

# source-command-pm-discuss

Use this skill when the user asks to run the migrated source command `pm-discuss` in Codex.

## Codex Agent

Use the project custom agent registered at `.codex/agents/pm.toml` when delegation is available.
If the current Codex surface cannot invoke the custom agent directly, perform the PM discussion in the main thread using the same role contract.

## Inputs

- A topic name or requirement description from the user.
- Existing project context:
  - `harness/project-map/overview.md`
  - relevant existing files under `openspec/specs/`

## Execution

1. Keep the discussion in requirements mode.
2. Ask one focused question at a time.
3. Clarify problem, version goal, in-scope behavior, out-of-scope behavior, acceptance criteria, risks, and open questions.
4. When the scope is clear, write `openspec/specs/{topic}.md`.
5. Ask the user to confirm the spec before planning or implementation begins.

## Constraints

- Use `.codex/agents/pm.toml` as the Codex PM role contract when delegation is available.
- Do not plan implementation, write code, or write tests during PM discussion.
- Do not proceed to Planner until the user confirms the spec.
