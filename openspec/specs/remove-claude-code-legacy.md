# Spec: remove-claude-code-legacy

## 1. Problem

This project was originally built for Claude Code and was later migrated to Codex. The migration currently leaves mixed runtime contracts in project scripts, validation expectations, current workflow documentation, project maps, and deployment logic. That mixed state creates real failures: Codex health checks can pass while project initialization still expects missing `.claude/agents`, and current documentation can still describe Claude Code commands or agent locations in places that should be Codex-native.

The project needs a clear Codex-only runtime contract so the seven configured Codex subagents and workflow command mirrors are the only supported way to run the harness workflow.

## 2. Version Goal

Remove active Claude Code dependencies and current-facing references from runtime entrypoints, project initialization, structure validation, workflow commands, tests, Codex skills, README-style documentation, and project-map documentation. After this change, Codex runtime artifacts under `.codex/` and `.agents/skills/` are the only supported orchestration entrypoints.

## 3. Feature List

### In Scope

| Feature | MVP Description | Acceptance Criteria |
| ---- | ---- | ---- |
| Codex-only structure contract | The project structure contract no longer requires or treats `.claude/` directories or files as active harness artifacts. | Structure validation succeeds for a repository that has `.codex/` and `.agents/skills/` but no `.claude/` directory. |
| Codex-only initialization | Project initialization provisions Codex runtime artifacts only. | A newly initialized target receives `.codex/agents`, `.codex/commands`, `.codex/config.toml`, and the workflow skill files needed for Codex operation; no `.claude` runtime files are created or required. |
| Test expectation migration | Test expectations describe the Codex-only runtime contract rather than Claude Code compatibility behavior. | No active test requires `.claude/agents/*.md`, `.claude/commands/*`, or Claude Code command names as supported runtime artifacts. |
| Workflow and documentation cleanup | Current user-facing and maintainer-facing docs describe Codex commands, Codex agent TOML files, and Codex skill mirrors as the supported workflow surface. | README, project maps, workflow docs, command docs, and Codex skills no longer present Claude Code commands, `.claude` paths, or Claude Code agent files as current supported entrypoints. |
| Self-upgrade routing cleanup | Self-upgrade and workflow routing behavior targets Codex files and command mirrors only. | Self-upgrade diagnosis, routing, and workflow lookup do not depend on `.claude/` paths or Claude Code command names. |

### Out of Scope

- Rewriting old archived changelog content solely to remove historical mentions of Claude Code.
- Deleting historical OpenSpec archives that document how the project evolved.
- Changing the seven agent role responsibilities beyond removing Claude Code references.
- Adding new third-party dependencies.
- Changing the external LLM provider configuration or API behavior.

## 4. Risks and Open Questions

- Historical docs in `harness/project-map/change-map.md` and archived OpenSpec files may contain Claude Code references as project history. The current scope removes active/current support references, not provenance records.
- Some compatibility tests may currently expect `.claude` deployment. Those expectations need to become Codex-only expectations rather than skipped coverage.
- The current Codex tool surface may not hot-load project custom agents until the session is refreshed. This cleanup can make repository files correct, but runtime invocation may still require a Codex session refresh.
- If the user wants a hard scrub of every historical Claude Code mention, including archives and changelog history, that is a separate scope decision.
