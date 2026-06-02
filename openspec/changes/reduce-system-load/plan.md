# Plan: reduce-system-load

### 1. Change Scope

Files to create:

- `C:\Users\21093\Desktop\Harness_codex\openspec\changes\reduce-system-load\change-summary.md` — Generator 记录本轮实际删除、迁移、保留、文档同步和已知测试交接结果。
- `C:\Users\21093\Desktop\Harness_codex\openspec\changes\reduce-system-load\test-report.md` — Tester 记录结构检查、聚焦测试、全量测试、废弃测试删除范围和最终结论。

Files already created and used as inputs:

- `C:\Users\21093\Desktop\Harness_codex\openspec\changes\reduce-system-load\recon.md` — Explorer 阻塞盘点已确认：`harness_deploy.py` 仍依赖旧 `app.analyzer.llm_assistant`，且第一批不得删除 `harness/state/feedback_signal.py` / `feedback_engine.py`。
- `C:\Users\21093\Desktop\Harness_codex\openspec\changes\reduce-system-load\plan.md` — 本文件，按 recon 修订后供 Generator 和 Tester 执行。

Files to delete after required active references are handled:

- `C:\Users\21093\Desktop\Harness_codex\app\analyze_project.py` — 删除旧项目分析 CLI 入口；依据 spec 第 3 节“删除项目分析功能”。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\__init__.py` — 删除旧 analyzer 包入口。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\guiding_files.py` — 删除旧引导文件收集模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\domain_analyzer.py` — 删除旧 LLM 业务板块识别模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\llm_assistant.py` — 不得直接删除；必须先在 `harness/scripts/harness_deploy.py` 中迁移或内联最小 LLM helper 后再删除。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\codegraph.py` — 删除绑定旧 `--codegraph` 分析入口的模块；保留 AGENTS.md 中外部 CodeGraph MCP 规则。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\digest_collector.py` — 删除旧 digest 分析模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\dimension_analyzer.py` — 删除旧三维度分析模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\map_writer.py` — 删除旧项目地图生成模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\scanner.py` — 删除旧扫描模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\parser.py` — 删除已标记移除的旧解析模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\overview.py` — 删除已标记移除的旧概览模块。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\prompts\__init__.py` — 删除旧分析 prompt 加载器。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\prompts\architecture.txt` — 删除旧架构分析 prompt。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\prompts\user_stories.txt` — 删除旧用户故事分析 prompt。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\prompts\risk.txt` — 删除旧风险分析 prompt。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\prompts\` — 若上述文件删除后为空，删除空目录。
- `C:\Users\21093\Desktop\Harness_codex\app\analyzer\` — 迁移 `llm_assistant.py` 后删除旧 analyzer 目录。
- `C:\Users\21093\Desktop\Harness_codex\app\` — 若删除旧分析入口后为空，删除空目录。
- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\diagnose_and_fix.py` — 删除自我诊断/自我升级入口；依据 spec 第 3 节“删除自我诊断与规则演化链路”。
- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\generate_rule_evolution.py` — 删除规则演化建议生成入口。
- `C:\Users\21093\Desktop\Harness_codex\harness\config\self-upgrade.yaml` — 删除自我升级配置。
- `C:\Users\21093\Desktop\Harness_codex\harness\prompts\diagnosis.txt` — 删除自我诊断 prompt。
- `C:\Users\21093\Desktop\Harness_codex\harness\prompts\` — 若删除 `diagnosis.txt` 后为空，删除空目录并同步 `check_structure.py`。

Files to preserve explicitly in the first batch:

- `C:\Users\21093\Desktop\Harness_codex\harness\state\workflow_state.py` — 保留 workflow 回环状态能力。
- `C:\Users\21093\Desktop\Harness_codex\harness\state\feedback_signal.py` — 保留，因 `WorkflowState.to_feedback_signal()` 直接构造 `FeedbackSignal`。
- `C:\Users\21093\Desktop\Harness_codex\harness\state\feedback_engine.py` — 第一批保留，因 `.codex/commands/workflow/full-cycle.md` 仍把 `FeedbackEngine` 作为 active workflow mirror 的回环记录能力。
- `C:\Users\21093\Desktop\Harness_codex\AGENTS.md` — 保留 CodeGraph MCP 使用说明；仅在 active 文本仍宣传旧 CLI/脚本时才修改。
- `C:\Users\21093\Desktop\Harness_codex\openspec\specs\*`、`C:\Users\21093\Desktop\Harness_codex\openspec\changes\*`、`C:\Users\21093\Desktop\Harness_codex\harness\feedback\*` — 历史 OpenSpec 和 feedback 日志不作为 active surface 清理对象。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\change-map.md` — 保留历史记录，只追加本次清理记录，不重写旧条目。

Files to modify:

- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\harness_deploy.py` — 在删除 `app/analyzer/llm_assistant.py` 前，迁移或内联 `_load_dotenv`、`_get_llm_config`、`_call_llm`、`check_api_key_available` 的最小实现；删除部署后提示中的 `python app/analyze_project.py`。
- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\help.py` — 删除 `generate_rule_evolution.py`、`diagnose_and_fix.py` 和任何旧 `analyze_project.py` 命令；保留 help/init/search/export/harness_deploy。
- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\check_structure.py` — 移除已删除脚本、配置、prompt、旧分析目录和空 `harness/prompts` 的结构要求，重新计算检查总数。
- `C:\Users\21093\Desktop\Harness_codex\harness\config\project.yaml` — 将 `entry_point: "app/analyze_project.py"` 改为保留入口或待确认字段，避免新部署继续指向废弃 CLI。
- `C:\Users\21093\Desktop\Harness_codex\README.md` — 删除旧项目分析、自我诊断、规则演化、自我升级说明；保留 init/deploy、Codex multi-agent workflow、OpenSpec、外部 CodeGraph MCP 边界说明。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\full-cycle.md` — 删除 `generate_rule_evolution.py`、`diagnose_and_fix.py` 收尾调用；保留 `WorkflowState` / `FeedbackEngine` 回环记录，除非另有专门任务先移除该依赖。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\implement.md` — 删除旧收尾脚本调用，改为结构检查、测试和手工记录。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\quick-fix.md` — 同步删除旧收尾脚本调用。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\review-fix.md` — 同步删除旧收尾脚本调用。
- `C:\Users\21093\Desktop\Harness_codex\.agents\skills\source-command-workflow-full-cycle\SKILL.md` — 删除 Finish 中的旧脚本调用，保留 Codex handoff 和 harness_maintainer bounded handoff 说明。
- `C:\Users\21093\Desktop\Harness_codex\.agents\skills\source-command-workflow-implement\SKILL.md` — 同步删除旧脚本调用。
- `C:\Users\21093\Desktop\Harness_codex\.agents\skills\source-command-workflow-quick-fix\SKILL.md` — 同步删除旧脚本调用。
- `C:\Users\21093\Desktop\Harness_codex\.agents\skills\source-command-workflow-review-fix\SKILL.md` — 同步删除旧脚本调用。
- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\planner.toml` — 删除对 `harness/feedback/rule-evolution-proposal.md` pending suggestions 的强制读取要求，改为使用显式输入 artifacts 和手工 feedback/risk 记录；避免旧规则演化链路继续作为 active planner 上下文。
- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\harness_maintainer.toml` — 删除自我诊断/规则演化作为触发条件的维护职责，保留文档、规则、project-map、workflow/runtime registration 维护职责。
- `C:\Users\21093\Desktop\Harness_codex\harness\rules\coding-rules.md` — 将 `{{test_command}}` 占位符改为当前项目实际测试命令 `python -m pytest tests/ -q`，或明确由后续部署模板填充；本仓库 active 规则不能保留未填充占位符。
- `C:\Users\21093\Desktop\Harness_codex\harness\rules\workflow-rules.md` — 保留 stage-agent 边界、手工错误/改进记录；删除任何自我诊断/规则演化收尾约束。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\overview.md` — 重写当前能力基线，移除旧项目分析、自我升级、规则演化作为核心能力。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\directory-map.md` — 删除 `app/`、`harness/prompts/diagnosis.txt`、`harness/config/self-upgrade.yaml` 和废弃测试条目。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\module-map.md` — 删除旧 analyzer 模块、`diagnose_and_fix.py`、`generate_rule_evolution.py` 条目；保留 `workflow_state.py`、`feedback_signal.py`、`feedback_engine.py`。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\command-map.md` — 删除 `python app/analyze_project.py`、`generate_rule_evolution.py`、`diagnose_and_fix.py` 命令；保留 Codex workflow/OPSX/PM 入口。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\data-flow.md` — 删除旧分析、digest、旧 `--codegraph` 分析、自我升级数据流；保留 harness_deploy、project.yaml 填充、Codex handoff、workflow state/feedback signal 数据流。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\change-map.md` — 追加本次 reduce-system-load 清理记录，历史条目原样保留。

Test files for Tester only:

- `C:\Users\21093\Desktop\Harness_codex\tests\test_analyze_project.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_guiding_files.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_domain_analyzer.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_dimension_analyzer.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_digest_collector.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_codegraph.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_diagnose_and_fix.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_generate_rule_evolution.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_codex_agents.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_help.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_init_project.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_harness_deploy.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_workflow_state.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_feedback_signal.py`
- `C:\Users\21093\Desktop\Harness_codex\tests\test_feedback_engine.py`

### 2. Task List

**IMP-1 — 先迁移 harness_deploy 的最小 LLM helper**

Owner: Generator.

Task: 依据 spec 第 3 节“保留 harness 初始化/部署”和 Explorer recon 的阻塞结论，修改 `harness/scripts/harness_deploy.py`，在本文件内迁移或内联旧 `app.analyzer.llm_assistant` 中 deploy 实际需要的最小 helper：`.env` 加载、LLM 配置读取、API Key 可用性检查、基础 `_call_llm` 调用。不得引入第三方依赖，不得继续 import `app.analyzer.llm_assistant`。

Completion standard:

- `harness/scripts/harness_deploy.py` 不再导入 `app.analyzer.llm_assistant` 或 `app.analyzer.*`。
- `_check_llm_available()`、`_llm_detect_project()`、`_adapt_agent_content()`、`_adapt_rule_content()` 仍能调用本地 helper 或等价内联逻辑。
- `harness/scripts/harness_deploy.py` 中不再输出 `python app/analyze_project.py` 作为后续深度分析提示。
- 若现有测试因 patch 目标仍指向旧 import 而失败，Generator 只在 `change-summary.md` 记录并交给 Tester，不修改 `tests/`。

Validation command:

- `python -m py_compile harness/scripts/harness_deploy.py`
- `rg -n "app\.analyzer|app/analyze_project.py|python app/analyze_project.py" harness/scripts/harness_deploy.py`

**IMP-2 — 删除旧项目分析代码与目录**

Owner: Generator.

Task: 在 IMP-1 完成后，删除 `app/analyze_project.py` 和 `app/analyzer/` 全部旧分析代码、prompt 与空目录。保留外部 CodeGraph MCP 规则，不修改 `AGENTS.md` 中的 CodeGraph MCP 使用说明。

Completion standard:

- `app/analyze_project.py` 不存在。
- `app/analyzer/` 不存在；若 `app/` 为空，则 `app/` 也不存在。
- active surfaces 不再把旧 `--digest` 或旧 `--codegraph` 分析入口作为当前能力。
- `harness/state/*` 不被本任务删除或改写。

Validation command:

- `Test-Path app/analyze_project.py; Test-Path app/analyzer`
- `rg -n "app/analyze_project.py|--digest|--codegraph|app/analyzer|app\\analyzer" README.md harness .codex .agents tests --glob '!harness/project-map/change-map.md' --glob '!harness/feedback/**'`

**IMP-3 — 删除自我诊断与规则演化脚本链路**

Owner: Generator.

Task: 依据 spec 第 3 节“删除自我诊断与规则演化链路”，删除 `harness/scripts/diagnose_and_fix.py`、`harness/scripts/generate_rule_evolution.py`、`harness/config/self-upgrade.yaml`、`harness/prompts/diagnosis.txt` 和空 `harness/prompts/` 目录；同步 `harness/scripts/help.py`、`harness/scripts/check_structure.py`、README、project-map、Codex command mirror、workflow skills、planner/harness_maintainer agent 契约中的 active 引用。

Completion standard:

- 上述脚本、配置、prompt 文件不存在。
- `harness/scripts/check_structure.py` 不再要求 `diagnose_and_fix.py`、`generate_rule_evolution.py`、`self-upgrade.yaml`、`diagnosis.txt` 或空 `harness/prompts/`。
- `harness/scripts/help.py` 不再列出旧脚本命令。
- `.codex/commands/workflow/*.md` 和 `.agents/skills/source-command-workflow-*/SKILL.md` 不再要求运行旧脚本。
- `.codex/agents/planner.toml` 不再把 `rule-evolution-proposal.md` pending suggestions 作为必读 active 上下文。
- `harness/state/feedback_signal.py`、`harness/state/feedback_engine.py`、`harness/state/workflow_state.py` 保留。

Validation command:

- `python harness/scripts/check_structure.py`
- `rg -n "diagnose_and_fix|generate_rule_evolution|self-upgrade|diagnosis.txt|rule-evolution-proposal" README.md AGENTS.md harness .codex .agents tests --glob '!harness/feedback/**' --glob '!harness/project-map/change-map.md' --glob '!openspec/**'`

**IMP-4 — 收敛 README、规则和项目地图 active baseline**

Owner: Generator.

Task: 更新 `README.md`、`harness/rules/coding-rules.md`、`harness/rules/workflow-rules.md`、`harness/project-map/overview.md`、`directory-map.md`、`module-map.md`、`command-map.md`、`data-flow.md`、`change-map.md`、`harness/config/project.yaml`，使 active 文档只声明当前保留能力：init/deploy、Codex multi-agent workflow、OpenSpec 变更管理、外部 CodeGraph MCP、workflow state/feedback signal 手工记录。

Completion standard:

- README 不再包含旧项目分析、自我诊断、规则演化、自我升级命令说明。
- `overview.md` 的核心能力不再包含旧项目分析、规则演化、自我升级。
- `module-map.md` 不再登记旧 analyzer、`diagnose_and_fix.py`、`generate_rule_evolution.py`；仍登记 `workflow_state.py`、`feedback_signal.py`、`feedback_engine.py`。
- `command-map.md` 只列保留 CLI 和 Codex workflow/OPSX/PM 入口。
- `data-flow.md` 删除旧分析/digest/旧 `--codegraph`/自我升级数据流，保留 harness_deploy、project.yaml、Codex handoff、workflow state 数据流。
- `coding-rules.md` 中 `{{test_command}}` 不再作为未填充占位符出现。
- `change-map.md` 追加本次清理记录，历史条目不改写。

Validation command:

- `python harness/scripts/check_structure.py`
- `rg -n "python app/analyze_project.py|--digest|diagnose_and_fix.py|generate_rule_evolution.py|self-upgrade.yaml|diagnosis.txt|{{test_command}}" README.md harness/project-map harness/rules harness/config/project.yaml`

**IMP-5 — 保留能力回归自检与交接**

Owner: Generator.

Task: 在不修改 `tests/` 的前提下，运行结构检查和可运行的非测试验证；将删除清单、保留状态层、已知待 Tester 更新的测试导入/patch 目标写入 `change-summary.md`。

Completion standard:

- `openspec/changes/reduce-system-load/change-summary.md` 写明：迁移了 deploy LLM helper、删除了旧 analyzer、删除了旧脚本链路、保留了 `harness/state/*`、历史 OpenSpec/feedback/change-map 未清理。
- 如果 pytest 因废弃测试仍导入已删除模块而失败，记录为 Tester 任务，不由 Generator 修改。
- 运行 `python harness/scripts/check_structure.py` 并记录结果。

Validation command:

- `python harness/scripts/check_structure.py`
- `python -m py_compile harness/scripts/help.py harness/scripts/check_structure.py harness/scripts/harness_deploy.py`

**TST-1 — 删除废弃功能测试文件**

Owner: Tester.

Task: 删除或停止收集旧项目分析、自我诊断、规则演化测试：`tests/test_analyze_project.py`、`test_guiding_files.py`、`test_domain_analyzer.py`、`test_dimension_analyzer.py`、`test_digest_collector.py`、`test_codegraph.py`、`test_diagnose_and_fix.py`、`test_generate_rule_evolution.py`。

Completion standard:

- pytest 不再收集上述废弃测试。
- 删除测试数量和原因写入 `test-report.md`。
- 不删除 `tests/test_workflow_state.py`、`tests/test_feedback_signal.py`、`tests/test_feedback_engine.py`，除非另有新计划先移除 active workflow mirror 的状态依赖。

Validation command:

- `python -m pytest tests/ -q`

**TST-2 — 改写保留能力测试断言**

Owner: Tester.

Task: 更新 `tests/test_codex_agents.py`、`tests/test_help.py`、`tests/test_init_project.py`、`tests/test_harness_deploy.py` 的过期断言：移除对 `diagnose_and_fix._DEFAULT_CONFIG`、`_run_verification`、旧 help 命令、旧 analyze_project/deep analysis 提示、旧 `app.analyzer.llm_assistant` patch 目标的依赖。

Completion standard:

- `tests/test_codex_agents.py` 仍验证 Codex agent/command/skill/handoff 边界，但不导入已删除自我升级脚本。
- `tests/test_help.py` 断言 help 只列保留命令。
- `tests/test_init_project.py` 与 `tests/test_harness_deploy.py` 不再期待旧项目分析或自我升级 artifact。
- `tests/test_harness_deploy.py` 的 LLM patch 目标指向 IMP-1 迁移后的 helper。

Validation command:

- `python -m pytest tests/test_codex_agents.py tests/test_help.py tests/test_init_project.py tests/test_harness_deploy.py -q`

**TST-3 — 保留状态层和全量回归验证**

Owner: Tester.

Task: 验证第一批清理后保留能力仍通过：结构检查、help/init/deploy/Codex workflow/state 聚焦测试、全量测试，并写入 `test-report.md`。

Completion standard:

- `test-report.md` 首段包含 `结论: 通过` 或 `结论: 阻塞`。
- 若阻塞，明确归类为测试需更新、实现 bug、或计划范围问题。
- `harness/state/feedback_signal.py`、`feedback_engine.py`、`workflow_state.py` 的测试仍通过，证明第一批未破坏 workflow 回环状态层。

Validation command:

- `python harness/scripts/check_structure.py`
- `python -m pytest tests/test_help.py tests/test_init_project.py tests/test_harness_deploy.py tests/test_codex_agents.py tests/test_workflow_state.py tests/test_feedback_signal.py tests/test_feedback_engine.py -q`
- `python -m pytest tests/ -q`

### 3. Dependencies

- `IMP-1` 必须最先执行；这是 Explorer recon 的阻塞点。未完成前不得删除 `app/analyzer/llm_assistant.py` 或 `app/analyzer/`。
- `IMP-2` 依赖 `IMP-1`，只能在 `harness_deploy.py` 不再 import `app.analyzer.*` 后执行。
- `IMP-3` 可在 `IMP-2` 后执行；删除脚本前必须同步 `help.py`、`check_structure.py`、`.codex/commands/workflow/*`、`.agents/skills/source-command-workflow-*`、`.codex/agents/planner.toml`。
- `IMP-4` 依赖 `IMP-2` 和 `IMP-3` 的实际删除清单；它负责收敛 active 文档和 project-map。
- `IMP-5` 必须在 `IMP-1` 到 `IMP-4` 完成后执行，用于生成 Generator 交接产物。
- `TST-1` 和 `TST-2` 只能在 Generator 完成后执行；Generator 不修改 `tests/`。
- `TST-3` 最后执行；如失败且属于实现 bug，进入 Tester -> Generator 回环。
- 本批不包含删除 `harness/state/feedback_signal.py` / `feedback_engine.py` 的任务。若后续要删除，必须先新增计划：移除 `.codex/commands/workflow/full-cycle.md` 等 active workflow mirror 对 `FeedbackEngine` 的依赖，再改 `workflow_state.py` 和测试。

### 4. Risks

- 直接删除 `app/analyzer/llm_assistant.py` 会破坏 `harness/scripts/harness_deploy.py`；必须通过 `rg -n "app\.analyzer" harness/scripts/harness_deploy.py` 验证依赖已清零。
- `harness/state/feedback_signal.py` / `feedback_engine.py` 不是本批删除对象；`WorkflowState.to_feedback_signal()` 和 `.codex/commands/workflow/full-cycle.md` 仍构成 active 依赖。
- active surface 清理必须排除历史范围：`openspec/specs/**`、历史 `openspec/changes/**`、`harness/feedback/**`、`harness/project-map/change-map.md` 旧条目不改写。
- `tests/test_harness_deploy.py` 当前 patch `app.analyzer.llm_assistant`；Generator 迁移 helper 后，该测试必须由 Tester 改写。
- `tests/test_codex_agents.py` 当前导入 `diagnose_and_fix._DEFAULT_CONFIG` / `_run_verification`；删除脚本后该测试必须由 Tester 改写。
- 删除废弃测试会降低测试数量，这是第一批减负的预期结果；Tester 需要在 `test-report.md` 说明删除依据和保留覆盖。
- `coding-rules.md` 当前含 `{{test_command}}`，这是 active 规则占位符风险；本计划要求在 IMP-4 清理。
- 所有文档写入必须使用 UTF-8；当前部分 project-map 曾出现编码显示问题，Generator/Tester 不得扩大乱码。
- 验证命令汇总：`python harness/scripts/check_structure.py`；`python -m py_compile harness/scripts/help.py harness/scripts/check_structure.py harness/scripts/harness_deploy.py`；`python -m pytest tests/test_help.py tests/test_init_project.py tests/test_harness_deploy.py tests/test_codex_agents.py tests/test_workflow_state.py tests/test_feedback_signal.py tests/test_feedback_engine.py -q`；`python -m pytest tests/ -q`。
