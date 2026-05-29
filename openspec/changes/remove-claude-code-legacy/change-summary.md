# Change Summary: remove-claude-code-legacy

## Summary

Generator completed `IMP-1` through `IMP-6` without editing `tests/`.

- Removed active `.claude` structure requirements from `check_structure.py` and added `.agents/skills` to the supported Codex skill surface.
- Removed `.claude` deployment and template-fill behavior from `init_project.py`; initialization now deploys `.codex/agents`, `.codex/commands`, and `.codex/config.toml` only.
- Moved harness deploy adaptation from `.claude` artifacts to `.codex` artifacts and changed generated project guidance from `CLAUDE.md` to `AGENTS.md`.
- Updated self-upgrade defaults, path routing, funnel context, workflow lookup, and verification to use Codex TOML agents and Codex workflow command mirrors.
- Cleaned planned active docs, workflow docs, command mirrors, and `source-command-*` skill surfaces to present Codex entrypoints only.
- Updated project maps and recorded the change in `harness/project-map/change-map.md`.

## Verification

- `python harness/scripts/check_structure.py` passed.
- Scoped legacy scan for planned active docs and command surfaces passed.

## Notes

- Historical archives, state, feedback history, and `harness/project-map/change-map.md` legacy entries were preserved as requested.
- Tests under `tests/` were not modified; `TST-*` migrations remain for Tester.

## Review-Fix: 2026-05-29

Generator addressed the two Reviewer findings only:

- `init_project()` now copies repository `.agents/skills` into initialized targets and fills templates in that tree.
- The three flagged OpenSpec skills no longer present `/opsx:` examples as active runtime invocations.

Verification:

- `python harness/scripts/check_structure.py` passed.
- Scoped `/opsx:` scan for the three flagged skills returned no matches.
- A fresh initialized target contained `.agents/skills/openspec-apply-change/SKILL.md` and its copied `harness/scripts/check_structure.py` passed.
