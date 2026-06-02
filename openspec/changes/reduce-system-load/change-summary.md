# reduce-system-load Generator change summary

## 结论

Generator 已完成 revised plan 中的 `IMP-1` 到 `IMP-5`。本批先迁移 `harness_deploy.py` 的最小 LLM helper，再删除旧 analyzer、自我诊断和规则演化脚本链路，并同步 active README、help、structure check、Codex command/skill/agent、rules 和 project-map 表面。

`tests/` 未修改；废弃测试删除和保留能力断言改写交给 Tester。

## 已完成实现

- `harness/scripts/harness_deploy.py`
  - 内联 `_load_dotenv`、`_get_llm_config`、`_call_llm`、`check_api_key_available`。
  - 移除对 `app.analyzer.llm_assistant` 的导入。
  - 删除帮助文本中的 `python app/analyze_project.py` 后续深度分析提示。

- 删除旧项目分析代码：
  - `app/analyze_project.py`
  - `app/analyzer/` 全部模块、prompts、缓存目录和空目录
  - 空 `app/` 目录

- 删除旧自我诊断/规则演化链路：
  - `harness/scripts/diagnose_and_fix.py`
  - `harness/scripts/generate_rule_evolution.py`
  - `harness/config/self-upgrade.yaml`
  - `harness/prompts/diagnosis.txt`
  - 空 `harness/prompts/` 目录

- 同步 active surfaces：
  - `harness/scripts/help.py` 仅列保留 CLI。
  - `harness/scripts/check_structure.py` 不再要求已删除脚本、配置和 prompt。
  - `.codex/commands/workflow/*.md` 与 `.agents/skills/source-command-workflow-*` 收尾改为结构检查、聚焦验证和手工反馈记录。
  - `.codex/agents/planner.toml` 不再强制读取 `rule-evolution-proposal.md`。
  - `.codex/agents/harness_maintainer.toml` 移除自我演化触发措辞。
  - `README.md`、`harness/rules/coding-rules.md`、`harness/project-map/*.md`、`harness/config/project.yaml` 已收敛到保留能力基线。

## 明确保留

- `harness/state/workflow_state.py`
- `harness/state/feedback_signal.py`
- `harness/state/feedback_engine.py`
- `AGENTS.md` 中外部 CodeGraph MCP 规则
- 历史 OpenSpec、feedback logs、change-map 旧条目

`harness/state/upgrade-history.json` 仍含历史自我升级文本，按 Explorer recon 视为历史状态残留，本批未清理。

## 验证结果

- `python -m py_compile harness/scripts/harness_deploy.py` 通过。
- `rg` 确认 `harness/scripts/harness_deploy.py` 不再引用 `app.analyzer` / `app/analyze_project.py`。
- 删除目标 `Test-Path` 均为 `False`：旧 analyzer、旧脚本、旧配置、旧 prompt 和空 prompt 目录均不存在。
- `python harness/scripts/help.py` 通过。
- `python harness/scripts/check_structure.py` 通过（58/58）。
- `python -m py_compile harness/scripts/help.py harness/scripts/check_structure.py harness/scripts/harness_deploy.py harness/scripts/export_report.py harness/scripts/search_notes.py harness/scripts/init_project.py` 通过。
- Codex TOML 解析通过。
- `python harness/scripts/export_report.py > $null` 通过。
- `git diff --check` 通过，仅有既有 LF/CRLF 提示。
- active 文档/命令面旧引用扫描通过；预期剩余命中位于 `tests/` 和历史状态文件。

## Tester 交接

- 删除或停止收集旧分析测试：
  - `tests/test_analyze_project.py`
  - `tests/test_guiding_files.py`
  - `tests/test_domain_analyzer.py`
  - `tests/test_dimension_analyzer.py`
  - `tests/test_digest_collector.py`
  - `tests/test_codegraph.py`

- 删除或改写旧脚本链路测试：
  - `tests/test_diagnose_and_fix.py`
  - `tests/test_generate_rule_evolution.py`

- 改写保留能力测试断言：
  - `tests/test_codex_agents.py` 仍导入已删除的 `harness.scripts.diagnose_and_fix`。
  - `tests/test_help.py` 仍期待旧脚本命令。
  - `tests/test_harness_deploy.py` 仍 patch/import `app.analyzer.llm_assistant`，需改为 `harness.scripts.harness_deploy` 内联 helper。
  - `tests/test_init_project.py`、`tests/test_project_yaml.py` 中模板变量相关断言需按当前保留部署语义复核。

未运行 pytest，因为当前废弃测试仍会导入已删除模块，且 Tester 拥有 `TST-*` 修改权。

## Generator-fix: init_project project-overview 泄漏修复

Tester 阻塞用例确认 `init_project.py` 在 `shutil.copytree(HARNESS_ROOT, target_harness)` 后，将来源项目的 `harness/project-map/project-overview.md` 原样留在目标项目中，导致目标本地上下文包含 `AI Project Notebook` 来源事实。

修复内容：

- 在 `harness/scripts/init_project.py` 新增 `make_template_project_overview(project_name)`。
- 将 `project-overview.md` 纳入 `TEMPLATES`，初始化目标项目时用目标项目本地待确认模板覆盖 copytree 复制来的来源文件。
- 保留 init/deploy、Codex workflow、OpenSpec、外部 CodeGraph MCP 和 workflow state 行为；未恢复旧 analyzer 或自我升级功能。
- 未修改 `tests/`，未修改 `test-report.md`。

验证：

- `python harness/scripts/check_structure.py` 通过（58/58）。
- `python -m py_compile harness/scripts/init_project.py` 通过。
- `python -m pytest tests/test_init_project.py::test_init_deployed_artifacts_do_not_leak_source_project_context -q` 通过（1 passed）。
