# Plan: remove-claude-code-legacy

### 1. Change Scope

Files to create:

- None.

Files to modify:

- `harness/scripts/check_structure.py` - remove `.claude` directories and files from the active structure contract; keep `.codex/`, `.codex/agents`, `.codex/commands`, `.codex/config.toml`, and `.agents/skills` as the required runtime surface.
- `harness/scripts/init_project.py` - remove all `.claude` deployment and template-fill logic; deploy only `.codex/agents`, `.codex/commands`, `.codex/config.toml`, and existing harness files. Ensure a newly initialized target does not receive `.claude`.
- `harness/scripts/harness_deploy.py` - change adaptation collection from `.claude/agents` and `.claude/commands` to `.codex/agents` and `.codex/commands`; replace generated `CLAUDE.md` target-project guidance with Codex-native `AGENTS.md` or existing project convention; update CLI/help text and consistency output accordingly.
- `harness/scripts/diagnose_and_fix.py` - remove `.claude` auto-level defaults, path extraction allowance, workflow lookup, and agent verification; route self-upgrade context through `.codex/agents/*.toml` and `.codex/commands/workflow/*.md` only.
- `harness/config/self-upgrade.yaml` - remove active `.claude/agents/*` and `.claude/commands/*` globs; keep Codex agent and command globs.
- `README.md` - remove current-facing Claude Code compatibility language and `.claude` tree entries; document `.codex/` and `.agents/skills/` as the only supported orchestration entrypoints.
- `harness/workflow/full-cycle.md`, `harness/workflow/implement.md`, `harness/workflow/quick-fix.md`, `harness/workflow/review-fix.md`, `harness/workflow/README.md` - remove current workflow references to `.claude` and Claude command names; keep Codex custom-agent and command-mirror terminology.
- `.codex/commands/opsx/apply.md`, `.codex/commands/opsx/archive.md`, `.codex/commands/opsx/explore.md`, `.codex/commands/opsx/propose.md`, `.codex/commands/pm/discuss.md`, `.codex/commands/workflow/full-cycle.md`, `.codex/commands/workflow/implement.md`, `.codex/commands/workflow/quick-fix.md`, `.codex/commands/workflow/review-fix.md` - ensure command mirrors do not reference Claude runtime paths or slash-command names as supported entrypoints.
- `.agents/skills/source-command-pm-discuss/SKILL.md`, `.agents/skills/source-command-workflow-full-cycle/SKILL.md`, `.agents/skills/source-command-workflow-implement/SKILL.md`, `.agents/skills/source-command-workflow-quick-fix/SKILL.md`, `.agents/skills/source-command-workflow-review-fix/SKILL.md`, `.agents/skills/source-command-opsx-apply/SKILL.md`, `.agents/skills/source-command-opsx-archive/SKILL.md`, `.agents/skills/source-command-opsx-explore/SKILL.md`, `.agents/skills/source-command-opsx-propose/SKILL.md` - remove current-facing `.claude` warnings and express Codex registry/skill behavior positively.
- `harness/project-map/directory-map.md` - remove `.claude` from the current directory map and add/confirm `.agents/skills` as the Codex skill entrypoint tree.
- `harness/project-map/command-map.md` - remove the active Claude Code compatibility command table; keep Codex command mirror entries only.
- `harness/project-map/data-flow.md` - update init, deploy, and self-upgrade data flows from `.claude`/`CLAUDE.md` to `.codex`/`AGENTS.md` or Codex-native wording.
- `harness/project-map/module-map.md` - update responsibilities for `check_structure.py`, `init_project.py`, `harness_deploy.py`, and `diagnose_and_fix.py` if behavior descriptions change.
- `harness/project-map/change-map.md` - record the completed Codex-only cleanup and verification results.
- `harness/feedback/error-log.md` - add an entry only if Generator encounters a concrete failure during implementation, such as init failing because `.claude/agents` is missing.
- `tests/test_init_project.py` - migrate initialization assertions from `.claude` deployment to Codex-only deployment and no `.claude` creation.
- `tests/test_codex_agents.py` - keep TOML/role/command mirror coverage and strengthen assertions that active Codex files and source-command skills have no `.claude` runtime references.
- `tests/test_diagnose_and_fix.py` - update default config, parsed config, path matching, funnel context, and verification tests from `.claude` to `.codex`.
- `tests/test_harness_deploy.py` - update harness deploy tests for `.codex` adaptation sources and Codex-native `AGENTS.md` generation/help text.

Files to leave unchanged except for references in current-use sections:

- `openspec/changes/archive/**`, historical `openspec/changes/v*/**`, old historical specs such as `openspec/specs/v0.2-harness-deployment.md`, and historical entries in `harness/project-map/change-map.md`.

### 2. Task List

IMP-1 - Make structure validation Codex-only.

- In `harness/scripts/check_structure.py`, remove `.claude`, `.claude/agents`, `.claude/commands`, `.claude/skills`, and all `.claude/*` required files from `REQUIRED_DIRS` and `REQUIRED_FILES`.
- Add/confirm required entries for `.agents` and `.agents/skills` if they are part of the supported Codex skill surface and not already checked.
- Completion standard: `check_structure.py` passes in this repository after temporarily absent `.claude` is no longer relevant.
- Validation command: `python harness/scripts/check_structure.py`.

IMP-2 - Make initialization provision Codex runtime only.

- In `harness/scripts/init_project.py`, remove the `claude_src`, `target_claude`, `.claude/agents`, `.claude/commands`, `.claude/skills`, and `_fill_templates(target_claude, ...)` branches.
- Preserve existing `.codex` deployment: `agents`, `commands`, and `config.toml`.
- Ensure generated target `directory-map.md` does not list `.claude` and that scanning still excludes hidden runtime directories.
- Completion standard: running init on an empty temp target succeeds without the source repo containing `.claude`, creates `.codex/*`, and creates no `.claude`.
- Validation command: `python -m pytest tests/test_init_project.py tests/test_codex_agents.py -q`.

IMP-3 - Move deploy adaptation to Codex artifacts.

- In `harness/scripts/harness_deploy.py`, change `_collect_adaptable_files()` to collect `.codex/agents/*.toml` as agent/config files and `.codex/commands/**/*.md` as command files.
- Replace `_generate_adapted_claude_md()` and its callers with a Codex-native generated guidance file, preferably `_generate_adapted_agents_md()` writing `AGENTS.md`.
- Update Phase 2/Phase 3 help text, adaptation keys, and diff labels from `CLAUDE.md` to Codex-native wording.
- Completion standard: deployment adaptation proposes changes for `.codex` files and does not require `.claude` to exist in the target.
- Validation command: `python -m pytest tests/test_harness_deploy.py -q`.

IMP-4 - Make self-upgrade routing Codex-only.

- In `harness/scripts/diagnose_and_fix.py`, remove `.claude/agents/*` and `.claude/commands/*` from `_DEFAULT_CONFIG`.
- Update `_extract_file_path_from_rule_ref()` so `.codex/` is the only accepted runtime agent/command prefix beyond `harness/`.
- Update `_build_funnel_context()` and `_find_related_workflow_files()` to use `.codex/agents` and `.codex/commands/workflow` only.
- Update `_run_verification()` to validate `.codex/agents/*.toml` using `tomllib` and stop checking `.claude/agents` Markdown frontmatter.
- Completion standard: self-upgrade routing and verification do not depend on `.claude` paths.
- Validation command: `python -m pytest tests/test_diagnose_and_fix.py tests/test_codex_agents.py -q`.

IMP-5 - Clean current-facing docs and command surfaces.

- Update `README.md`, `harness/workflow/*.md`, `harness/workflow/README.md`, `.codex/commands/**/*.md`, and `.agents/skills/source-command-*/*.md` so Codex TOML agents, `.codex/commands`, and `.agents/skills` are the only supported entrypoints.
- Remove current-use slash command references such as `/workflow:*` when they are presented as supported runtime commands.
- Completion standard: current docs no longer present `.claude`, Claude Code command names, or Claude agent files as supported runtime artifacts.
- Validation command: `rg -n --hidden --glob '!openspec/changes/archive/**' --glob '!openspec/changes/v*/**' --glob '!harness/project-map/change-map.md' --glob '!harness/state/**' --glob '!harness/feedback/rule-evolution-proposal.md' --glob '!*.pyc' --glob '!__pycache__/**' "Claude Code|\\.claude/agents|\\.claude/commands|/workflow:|/pm:|/opsx:" README.md harness .codex .agents tests`.

IMP-6 - Synchronize project-map and feedback records.

- Update `harness/project-map/directory-map.md`, `harness/project-map/command-map.md`, `harness/project-map/data-flow.md`, and `harness/project-map/module-map.md` to match the Codex-only runtime contract.
- Add a new top entry to `harness/project-map/change-map.md` after implementation with changed files and verification results.
- Add to `harness/feedback/error-log.md` only when a concrete implementation or verification failure is observed.
- Completion standard: project maps describe the new active contract and intentionally preserve historical sections as history.
- Validation command: `python harness/scripts/check_structure.py`.

TST-1 - Migrate init-project tests.

- In `tests/test_init_project.py`, replace `test_init_deploys_claude_agents`, `test_init_deploys_claude_commands`, and `test_init_creates_empty_claude_skills` with Codex-only tests.
- Assert `.codex/config.toml`, seven `.codex/agents/*.toml`, and `.codex/commands/{opsx,pm,workflow}` files exist after init.
- Add/assert that `os.path.exists(tmpdir/.claude)` is false.
- Validation command: `python -m pytest tests/test_init_project.py -q`.

TST-2 - Strengthen Codex surface tests.

- In `tests/test_codex_agents.py`, keep TOML parsing and workflow marker checks.
- Extend the active-file scan so `.codex/commands/**/*.md` and source-command skills do not contain `.claude/agents`, `.claude/commands`, `/workflow:`, `/pm:`, or `/opsx:` as supported runtime instructions.
- Validation command: `python -m pytest tests/test_codex_agents.py -q`.

TST-3 - Migrate self-upgrade tests.

- In `tests/test_diagnose_and_fix.py`, change parsed YAML fixtures and assertions from `.claude/agents/*` to `.codex/agents/*`.
- Update no-match/default behavior tests to use a non-runtime path rather than `.claude/settings.json`.
- Replace temporary `.claude/agents` setup with `.codex/agents/*.toml` and related `.codex/commands/workflow/*.md` files.
- Update `_run_verification` expectations to verify valid Codex TOML agent files.
- Validation command: `python -m pytest tests/test_diagnose_and_fix.py -q`.

TST-4 - Migrate harness-deploy tests.

- In `tests/test_harness_deploy.py`, update exclusion wording from `.claude` to hidden runtime directories generally or `.codex`.
- Replace tests for `_generate_adapted_claude_md` with tests for the Codex-native generated guidance file.
- Add coverage that `_collect_adaptable_files()` includes `.codex/agents/*.toml` and `.codex/commands/**/*.md` and does not require `.claude`.
- Validation command: `python -m pytest tests/test_harness_deploy.py -q`.

TST-5 - Final verification.

- Run `python harness/scripts/check_structure.py`.
- Run focused tests: `python -m pytest tests/test_init_project.py tests/test_codex_agents.py tests/test_diagnose_and_fix.py tests/test_harness_deploy.py -q`.
- Run full suite: `python -m pytest tests/ -q`.
- Completion standard: no active test requires `.claude/agents/*.md`, `.claude/commands/*`, or Claude Code command names as supported runtime artifacts.

### 3. Dependencies

- IMP-1 can run independently and should land before final verification.
- IMP-2 depends on the Codex asset paths already present under `.codex/`; it can run in parallel with IMP-4 after reading current files.
- IMP-3 can run in parallel with IMP-2 but TST-4 depends on its final generated guidance filename.
- IMP-4 should be paired with TST-3 because behavior and fixtures change together.
- IMP-5 can run after IMP-2/IMP-3/IMP-4 establish final wording, then IMP-6 should be last.
- TST-1 through TST-4 can be authored in parallel by Tester after Generator completes the corresponding IMP tasks.
- TST-5 must run after all implementation and test migrations are complete.

### 4. Risks

- Historical references are numerous and legitimate. Do not hard-scrub archived OpenSpec files, old version specs, `harness/state/upgrade-history.json`, or historical `change-map.md` entries unless they are presented as current instructions.
- Some active tests currently encode `.claude` deployment as required behavior. Tester should convert them to Codex-only assertions, not delete coverage.
- `harness_deploy.py` currently generates `CLAUDE.md`; switching to `AGENTS.md` changes a user-facing generated artifact. Validate this against README/project-map wording and avoid changing unrelated deployment behavior.
- `_run_verification()` currently treats absence of agents as non-blocking in some tests. When migrating to Codex TOML validation, preserve the "no agents/no tests is non-blocking" behavior unless the implementation explicitly validates the repository root.
- The current Codex session may still need a refresh to hot-load project custom agents even after files are correct; this is a runtime-session limitation, not a repository correctness failure.
- Validation commands: `python harness/scripts/check_structure.py`; `python -m pytest tests/test_init_project.py tests/test_codex_agents.py tests/test_diagnose_and_fix.py tests/test_harness_deploy.py -q`; `python -m pytest tests/ -q`.
