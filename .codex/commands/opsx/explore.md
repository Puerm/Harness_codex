---
name: "OPSX: Explore"
description: Codex mirror for OpenSpec exploration mode.
category: Workflow
tags: [workflow, explore, experimental, thinking, codex]
---

# OPSX: Explore

Enter exploration mode. This is for thinking, investigation, and requirement clarification, not implementation.

## Stance

- Ask questions naturally instead of following a fixed script.
- Explore the actual codebase when relevant.
- Compare options, surface risks, and sketch diagrams when useful.
- Create or update OpenSpec artifacts only when the user asks to capture decisions.

## OpenSpec Awareness

At the start, check active work with `openspec list --json` when useful. If the user references a change, read its relevant artifacts before discussing details.

## Guardrails

- Do not write application code or implement features.
- Do not force the user into a proposal.
- Do not auto-capture decisions; offer first.
