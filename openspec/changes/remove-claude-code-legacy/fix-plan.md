# Fix Plan: remove-claude-code-legacy review findings

### 1. Change Scope

Files to create:

- None.

Files to modify:

- `harness/scripts/init_project.py` - fix the first-class issue by deploying the Codex skill surface under `.agents/skills` into initialized targets, in addition to the already-deployed `.codex` runtime.
- `.agents/skills/openspec-apply-change/SKILL.md` - fix the second-class deviation by replacing the `/opsx:apply` usage example with Codex-native wording.
- `.agents/skills/openspec-explore/SKILL.md` - fix the second-class deviation by replacing the `/opsx:explore` example with Codex-native skill or command-mirror wording.
- `.agents/skills/openspec-propose/SKILL.md` - fix the second-class deviation by replacing `/opsx:apply` implementation prompts with Codex-native wording.
- `tests/test_init_project.py` - add/adjust coverage proving initialized targets include `.agents/skills` and pass their own `harness/scripts/check_structure.py`.
- `tests/test_codex_agents.py` - extend active skill-surface regression coverage to include the non-`source-command-*` OpenSpec skills flagged by Reviewer.
- `harness/project-map/change-map.md` - record the focused review-fix completion and verification results after Generator/Tester finish.
- `harness/feedback/error-log.md` - update only if Generator or Tester encounters a concrete failure while executing this fix plan.

Files intentionally out of scope:

- `harness/scripts/check_structure.py` - Reviewer reported it is already Codex-only and passing; do not weaken its `.agents/skills` requirement.
- Historical OpenSpec archives, historical specs, and historical `change-map.md` entries.

### 2. Task List

IMP-1 - Deploy Codex skill files during initialization.

- In `harness/scripts/init_project.py`, add deployment from repository `.agents/skills` to target `.agents/skills`.
- Preserve existing `.codex/agents`, `.codex/commands`, and `.codex/config.toml` deployment.
- Do not create or copy `.claude`.
- If template filling is needed for copied skill files, run `_fill_templates()` on the target `.agents` tree after it is created; otherwise leave skill content unchanged.
- Completion standard: a target initialized by `init_project()` contains `.agents/skills` and its copied `harness/scripts/check_structure.py` returns 0.
- Validation command: `python -m pytest tests/test_init_project.py::test_init_deployed_project_passes_check_structure tests/test_init_project.py::test_init_project_deploys_codex_skills -q`.

IMP-2 - Clean flagged active OpenSpec skill slash-command references.

- In `.agents/skills/openspec-apply-change/SKILL.md`, replace the override example that uses `/opsx:apply <other>` with wording such as `ask to apply <other>` or the Codex skill name.
- In `.agents/skills/openspec-explore/SKILL.md`, replace the `User: /opsx:explore add-auth-system` example with a Codex-native invocation example.
- In `.agents/skills/openspec-propose/SKILL.md`, replace both `/opsx:apply` references with Codex-native wording such as `ask me to apply this change` or `use the openspec-apply-change skill`.
- Completion standard: the three flagged active skill files contain no `/opsx:` references while preserving their OpenSpec workflow meaning.
- Validation command: `rg -n --hidden "/opsx:" .agents/skills/openspec-apply-change/SKILL.md .agents/skills/openspec-explore/SKILL.md .agents/skills/openspec-propose/SKILL.md`.

IMP-3 - Record the focused review-fix.

- After implementation and test verification, add a concise top entry to `harness/project-map/change-map.md` describing the `.agents/skills` init deployment fix and active OpenSpec skill wording cleanup.
- Update `harness/feedback/error-log.md` only if a concrete failure occurs during this review-fix work.
- Completion standard: project history records the focused fix and no unrelated historical Claude references are rewritten.
- Validation command: `python harness/scripts/check_structure.py`.

TST-1 - Cover `.agents/skills` deployment through init.

- In `tests/test_init_project.py`, add `test_init_project_deploys_codex_skills` or equivalent.
- Assert the initialized target has `.agents/skills`.
- Assert representative skill files exist, including at least `.agents/skills/openspec-apply-change/SKILL.md` and `.agents/skills/source-command-workflow-full-cycle/SKILL.md`.
- Keep or update `test_init_deployed_project_passes_check_structure` so it proves the initialized target's own `check_structure.py` succeeds with `.agents/skills` present.
- Validation command: `python -m pytest tests/test_init_project.py -q`.

TST-2 - Cover active skill slash-command cleanup.

- In `tests/test_codex_agents.py`, extend the active skill scan to include `.agents/skills/openspec-apply-change/SKILL.md`, `.agents/skills/openspec-explore/SKILL.md`, and `.agents/skills/openspec-propose/SKILL.md`.
- Assert active skill files do not present `/opsx:`, `/pm:`, or `/workflow:` as supported runtime commands.
- Keep existing checks for `.codex/agents` references in source-command workflow skills unchanged unless they conflict with this narrow fix.
- Validation command: `python -m pytest tests/test_codex_agents.py -q`.

TST-3 - Focused final verification.

- Run `python harness/scripts/check_structure.py`.
- Run `python -m pytest tests/test_init_project.py tests/test_codex_agents.py -q`.
- Optionally re-run the scoped legacy scan from the original plan against `.agents/skills` to confirm the flagged `/opsx:` references are gone.
- Completion standard: both Reviewer findings are covered by passing focused tests or documented non-blocking residual risk.

### 3. Dependencies

- IMP-1 must happen before TST-1 can pass.
- IMP-2 must happen before TST-2 can pass.
- IMP-1/TST-1 and IMP-2/TST-2 are independent and can be executed in parallel.
- IMP-3 must run after IMP-1, IMP-2, TST-1, and TST-2 so `change-map.md` records real verification results.
- TST-3 runs last.

### 4. Risks

- Copying all `.agents/skills` into initialized targets may include both `openspec-*` and `source-command-*` skill mirrors. This matches the spec acceptance criteria that initialized targets receive workflow skill files needed for Codex operation; do not narrow the copy so much that `check_structure.py` still fails.
- Do not remove OpenSpec CLI references such as `openspec status` or `openspec instructions`; the Reviewer only flagged Claude-style slash-command runtime examples.
- If `rg -n "/opsx:" .agents/skills` still finds other active skill files after the three reviewed files are fixed, Tester should report whether those are active current instructions. Generator should only expand scope if the hit is the same active-runtime issue.
- Validation commands: `python -m pytest tests/test_init_project.py tests/test_codex_agents.py -q`; `python harness/scripts/check_structure.py`; `rg -n --hidden "/opsx:|/pm:|/workflow:" .agents/skills`.
