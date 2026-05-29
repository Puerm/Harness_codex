# Plan: selectable-init-runtime-deployment

## 1. Change Scope

### Files to create

| Path | Intent |
| ---- | ---- |
| `openspec/changes/selectable-init-runtime-deployment/recon.md` | Explorer output; created by Explorer. |
| `openspec/changes/selectable-init-runtime-deployment/change-summary.md` | Generator output; created after implementation. |
| `openspec/changes/selectable-init-runtime-deployment/review.md` | Reviewer output. |
| `openspec/changes/selectable-init-runtime-deployment/test-report.md` | Tester output. |

### Files to modify

| Path | Intent |
| ---- | ---- |
| `harness/scripts/init_project.py` | Add `--runtime {claude,codex,both}` CLI parsing; keep default `both`; deploy only selected runtime files; fill templates only for deployed runtime directories. |
| `harness/scripts/check_structure.py` | Make runtime requirements configurable for deployed projects so Codex-only does not require `.claude/` and Claude-only does not require `.codex/`; keep this repository's default structure check requiring both. |
| `tests/test_init_project.py` | Add coverage for default both, `--runtime codex`, `--runtime claude`, invalid runtime values, selected-runtime template filling, selected-runtime target structure checks, and runtime decoupling assertions. Update existing Claude tests for full Claude runtime deployment. |
| `tests/test_codex_agents.py` | Add or adjust assertions that Codex runtime files remain Codex-native and do not depend on `.claude/agents`; ensure init deployment tests account for runtime selection. |
| `README.md` | Document `init_project.py --runtime` usage, defaults, and when to choose each runtime. |
| `harness/project-map/command-map.md` | Register the updated `init_project.py` parameter and runtime behavior. |
| `harness/project-map/directory-map.md` | Document runtime-specific target deployment shape and current repository runtime directories. |
| `harness/project-map/module-map.md` | Update `harness/scripts/init_project.py` and `harness/scripts/check_structure.py` responsibilities after CLI/API behavior changes. |
| `harness/project-map/change-map.md` | Record completed change summary and verification results. |
| `harness/workflow/README.md` | Replace runtime-specific `.claude/agents` descriptions with runtime-neutral wording plus references to Claude and Codex registries. |
| `harness/workflow/full-cycle.md` | Remove Codex-hostile `.claude/agents/pm.md` instruction from shared workflow text or clarify it as Claude-only command behavior. |
| `harness/workflow/review-fix.md` | Same as full-cycle for PM re-entry wording. |
| `harness/project-map/data-flow.md` | If implementation adds a runtime config marker or changes deployment data flow, update the diagram/description. Otherwise mark no change needed in change summary. |

## 2. Task List

### IMP-1 -> Generator: Add runtime selection to init CLI

- Files: `harness/scripts/init_project.py`
- Work:
  - Replace positional-only `sys.argv` parsing with explicit argument parsing.
  - Add `--runtime` with choices `claude`, `codex`, `both`, default `both`.
  - Preserve existing command `python harness/scripts/init_project.py <target>` as `both`.
  - Keep `init_project(target_path)` backward compatible if tests or callers import it directly; add an optional runtime argument if needed.
- Completion standard:
  - Invalid runtime exits non-zero through argparse or equivalent validation.
  - Default invocation still deploys both runtime directories.
- Validation command:
  - `python -m pytest tests/test_init_project.py -q`

### IMP-2 -> Generator: Split runtime deployment routines

- Files: `harness/scripts/init_project.py`
- Work:
  - Extract Claude deployment into a dedicated helper.
  - Extract Codex deployment into a dedicated helper.
  - Claude helper must deploy `.claude/agents/`, `.claude/commands/pm/`, `.claude/commands/workflow/`, `.claude/commands/opsx/`, and `.claude/skills/openspec-*`.
  - Codex helper must deploy `.codex/agents/`, `.codex/commands/`, and `.codex/config.toml`.
  - Template filling must run only for deployed runtime directories.
- Completion standard:
  - `--runtime codex` creates no `.claude/`.
  - `--runtime claude` creates no `.codex/`.
  - Default/both creates both.
- Validation command:
  - `python -m pytest tests/test_init_project.py tests/test_codex_agents.py -q`

### IMP-3 -> Generator: Make deployed structure checks runtime-aware

- Files: `harness/scripts/check_structure.py`, `harness/scripts/init_project.py`
- Work:
  - Introduce a clear, testable mechanism that lets the target project's copied `check_structure.py` know the selected runtime.
  - Recommended approach: make `check_structure.py` read `harness/config/project.yaml` field such as `runtime: both|claude|codex`, while defaulting to `both` when the field is absent so this repository continues to check both.
  - Update `init_project.py` project.yaml generation to include the selected runtime.
  - Partition required dirs/files into common, Claude, and Codex sets.
- Completion standard:
  - Target `check_structure.py` passes for codex-only, claude-only, and both deployments.
  - Repository `python harness/scripts/check_structure.py` still passes.
- Validation command:
  - `python harness/scripts/check_structure.py`
  - `python -m pytest tests/test_init_project.py -q`

### IMP-4 -> Generator: Neutralize shared workflow runtime coupling

- Files: `harness/workflow/README.md`, `harness/workflow/full-cycle.md`, `harness/workflow/review-fix.md`
- Work:
  - Replace shared workflow wording that says agent definitions live only in `.claude/agents/`.
  - Describe agent registry as runtime-specific:
    - Claude Code: `.claude/agents/*.md`
    - Codex: `.codex/agents/*.toml`
  - Ensure shared workflow instructions do not tell Codex deployments to read `.claude/agents/pm.md`.
- Completion standard:
  - Shared workflow files no longer contain instructions that would require Codex-only deployments to have `.claude/agents`.
  - Claude-specific `.claude/commands/*` may still reference `.claude/agents` because they are only deployed for Claude runtime.
- Validation command:
  - `rg -n "\.claude/agents" harness/workflow .codex .agents/skills`

### IMP-5 -> Generator: Update docs and project maps

- Files: `README.md`, `harness/project-map/command-map.md`, `harness/project-map/directory-map.md`, `harness/project-map/module-map.md`, `harness/project-map/change-map.md`, optionally `harness/project-map/data-flow.md`
- Work:
  - Document `--runtime` examples and default behavior.
  - Explain runtime decoupling guarantee and smoke-test expectations.
  - Update module/command/directory maps to reflect runtime-aware init deployment.
  - Update change-map with final summary and verification.
- Completion standard:
  - Docs match implemented CLI and selected-runtime behavior.
- Validation command:
  - `python harness/scripts/check_structure.py`

## 3. Test Tasks

### TST-1 -> Tester: Runtime CLI and default compatibility tests

- Files: `tests/test_init_project.py`
- Coverage:
  - Existing no-flag invocation still deploys both.
  - `--runtime both` deploys both.
  - `--runtime codex` deploys only Codex runtime.
  - `--runtime claude` deploys only Claude runtime.
  - Invalid runtime value exits non-zero.
- Validation command:
  - `python -m pytest tests/test_init_project.py -q`

### TST-2 -> Tester: Target structure check smoke tests

- Files: `tests/test_init_project.py`
- Coverage:
  - After codex-only deployment, run the target project's `python harness/scripts/check_structure.py` and assert PASS.
  - After claude-only deployment, run the target project's `python harness/scripts/check_structure.py` and assert PASS.
  - After both deployment, run the target project's structure check and assert PASS.
- Validation command:
  - `python -m pytest tests/test_init_project.py -q`

### TST-3 -> Tester: Runtime decoupling assertions

- Files: `tests/test_init_project.py`, `tests/test_codex_agents.py`
- Coverage:
  - Codex-only target has no `.claude/`.
  - Claude-only target has no `.codex/`.
  - Codex runtime files do not reference `.claude/agents`.
  - Claude runtime files do not reference `.codex`.
  - Shared deployed harness runtime files do not contain a hard requirement for the unselected runtime.
- Validation command:
  - `python -m pytest tests/test_init_project.py tests/test_codex_agents.py -q`

### TST-4 -> Tester: Template filling tests

- Files: `tests/test_init_project.py`
- Coverage:
  - Codex-only deployment leaves no `{{test_command}}` or related placeholders in `.codex/`.
  - Claude-only deployment leaves no placeholders in `.claude/`.
  - Both deployment fills placeholders in both runtime directories.
- Validation command:
  - `python -m pytest tests/test_init_project.py -q`

## 4. Dependencies

1. IMP-1 must precede IMP-2 because deployment helpers need the selected runtime value.
2. IMP-2 must precede IMP-3 because structure checks depend on the deployed runtime shape.
3. IMP-4 can run after IMP-2, but before final decoupling tests.
4. IMP-5 should run after implementation behavior stabilizes.
5. TST-1 and TST-2 are required before considering the implementation complete.
6. TST-3 is the core acceptance proof for the user's coupling concern and must pass before Reviewer.
7. TST-4 can run after template filling behavior is updated.

## 5. Risks

| Risk | Mitigation |
| ---- | ---- |
| `check_structure.py` is copied before target project.yaml is generated | Implement runtime detection so absent config defaults to `both`, then target project config can narrow checks after generation. |
| Shared workflow files are used by both runtimes | Keep shared files runtime-neutral and put runtime-specific role-loading instructions only in `.claude/commands` or `.codex/commands`. |
| Existing tests assume Claude skills are empty | Update tests to reflect the confirmed spec: Claude runtime now deploys complete opsx commands and openspec skills. |
| Codex skills under `.agents/skills` may remain in target harness and mention `.codex` | Treat `.agents/skills` as Codex-side entrypoints only if deployed; decoupling tests should focus on runtime files that are actually copied by `init_project.py`. |
| `harness_deploy.py` still focuses on Claude adaptation | Out of scope for this change; document that `--runtime` applies only to `init_project.py`. |

## 6. Verification Commands

Run at minimum:

```powershell
python harness/scripts/check_structure.py
python -m pytest tests/test_init_project.py tests/test_codex_agents.py -q
```

If implementation touches self-upgrade verification behavior, also run:

```powershell
python -m pytest tests/test_diagnose_and_fix.py -q
```
