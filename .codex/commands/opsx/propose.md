---
name: "OPSX: Propose"
description: Codex mirror for proposing a new OpenSpec change.
category: Workflow
tags: [workflow, artifacts, experimental, codex]
---

# OPSX: Propose

Create a new OpenSpec change and generate the artifacts required before implementation.

This is a main-thread artifact quick path, not a multi-agent implementation workflow. Do not spawn stage agents during propose. If the request is broad or ambiguous, clarify and confirm scope before writing spec-like artifacts; after artifacts are ready, implementation must enter `opsx-apply` or the appropriate Codex workflow.

## Input

The user provides a kebab-case change name or a natural-language description. If missing, ask what they want to build or fix, then derive a kebab-case name.

## Steps

1. Create the change directory with `openspec new change "<name>"`.
2. Run `openspec status --change "<name>" --json` and inspect artifact dependencies.
3. For each ready artifact, run `openspec instructions <artifact-id> --change "<name>" --json`.
4. Read completed dependency artifacts before writing the next artifact.
5. Write each artifact using the provided template and instruction. Treat CLI context and rules as constraints, not output content.
6. Continue until every `applyRequires` artifact is complete.
7. Show `openspec status --change "<name>"`.

## Output

Summarize the change name, artifact locations, and implementation readiness. Suggest the Codex apply workflow when all required artifacts are complete.

## Guardrails

- Do not proceed without understanding the requested change.
- Do not implement application code.
- Do not plan or execute implementation beyond the artifact templates required by OpenSpec.
- Do not continue into Planner, Generator, Tester, or workflow stages until the user explicitly starts apply/implementation.
- Verify each artifact exists before moving to the next.
- If a change already exists, ask whether to continue it or create a new one.
