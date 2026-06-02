# reduce-system-load — Explorer 复核侦察报告

## 路由

严重程度: 无阻塞

结论：修订后的 plan 已覆盖上一轮发现的关键前置条件，Generator 可以从 `IMP-1` 安全开始。当前项目仍然存在旧 analyzer、自我诊断/规则演化和测试引用，但 plan 已要求先迁移 `harness_deploy.py` 的最小 LLM helper，再删除旧 analyzer；第一批明确保留 `harness/state/feedback_signal.py`、`feedback_engine.py`、`workflow_state.py`；测试删除/改写归 Tester，不归 Generator。

## 计划假设 vs 实际情况

| 关注点 | 修订计划假设 | 当前实际情况 | 结论 |
| ---- | ---- | ---- | ---- |
| deploy LLM helper | `IMP-1` 先在 `harness/scripts/harness_deploy.py` 迁移或内联 `_load_dotenv`、`_get_llm_config`、`_call_llm`、`check_api_key_available`，然后才删除 `app/analyzer/llm_assistant.py` | CodeGraph callers 确认 `_llm_detect_project`、`_adapt_agent_content`、`_adapt_rule_content` 仍调用 `_call_llm`；`_check_llm_available` 仍调用 `check_api_key_available`；literal 引用在 `harness_deploy.py:245,252,511,619` | 计划顺序正确，可开工 |
| 旧分析入口 | `IMP-2` 依赖 `IMP-1`，删除 `app/analyze_project.py`、`app/analyzer/` 和旧 prompts | 目标文件/目录均存在；README、project-map、测试仍有旧引用 | 需按 plan 同步 active surfaces，测试交给 Tester |
| 自我诊断/规则演化 | `IMP-3` 删除脚本/config/prompt，并同步 help/check_structure/README/project-map/.codex/.agents/planner | 目标文件存在；active 引用仍在 `README.md`、`help.py`、`check_structure.py`、`.codex/commands/workflow/*`、`.agents/skills/source-command-workflow-*`、`.codex/agents/planner.toml`、部分测试 | 计划覆盖这些 active 引用 |
| 状态层 | 第一批保留 `workflow_state.py`、`feedback_signal.py`、`feedback_engine.py` | CodeGraph 确认 `WorkflowState.to_feedback_signal()` 直接返回 `FeedbackSignal`；`.codex/commands/workflow/full-cycle.md:52` 仍引用 `FeedbackEngine` | 保留策略正确 |
| 历史引用 | 历史 OpenSpec、feedback、change-map 旧条目不作为 active surface 清理对象 | `openspec/**`、`harness/feedback/**`、`harness/project-map/change-map.md` 中有大量历史文本 | 不阻塞；不得重写历史 |
| 测试边界 | Generator 不修改 `tests/`；TST-1/TST-2 删除或改写废弃测试 | 旧测试均存在，且大量导入 `app.analyzer.*`、`diagnose_and_fix`、`generate_rule_evolution` | 不阻塞；Generator 只记录交接 |

## 保留能力

| 能力 | 保留文件/入口 | 复核结果 | 给 Generator 的前提 |
| ---- | ---- | ---- | ---- |
| Harness init/deploy | `harness/scripts/init_project.py`、`harness/scripts/harness_deploy.py`、`harness/config/project.yaml` | 文件存在；deploy 仍依赖旧 LLM helper | `IMP-1` 必须先完成，且不得继续 import `app.analyzer.*` |
| Codex 多 agent workflow | `.codex/agents/*.toml`、`.codex/commands/**`、`.agents/skills/source-command-*`、`harness/workflow/*.md` | 入口存在；旧收尾脚本调用在 command mirror/skills，不在 `harness/workflow/*.md` | 清理 command mirror/skills，保留 handoff/loop 语义 |
| OpenSpec 变更管理 | `openspec/specs/**`、`openspec/changes/**` | 当前 change 和历史 change 存在 | 历史文本不清理，本轮只写 change-summary/test-report |
| 外部 CodeGraph MCP | AGENTS 中 `codegraph_*` MCP 规则 | 与旧 `app/analyzer/codegraph.py` 不同 | 删除旧 analyzer codegraph 模块时保留 AGENTS MCP 说明 |
| workflow state / feedback signal | `harness/state/workflow_state.py`、`feedback_signal.py`、`feedback_engine.py` | 三个文件存在；结构依赖仍成立 | 第一批不删除、不重写状态层 |
| 手工反馈记录 | `harness/feedback/error-log.md`、`improvement-log.md` | 文件存在；规则要求手工记录错误/改进 | 不运行旧自我诊断/规则演化脚本 |

## 可直接删除

“可直接删除”指计划已有安全前置和后续同步任务；Generator 仍需按依赖顺序执行。

| 删除对象 | 可删除条件 | 当前状态 |
| ---- | ---- | ---- |
| `app/analyze_project.py` | `IMP-1` 完成后，随 `IMP-2` 删除 | 文件存在 |
| `app/analyzer/codegraph.py`、`digest_collector.py`、`dimension_analyzer.py`、`domain_analyzer.py`、`guiding_files.py`、`map_writer.py`、`scanner.py`、`parser.py`、`overview.py`、`prompts/*` | `harness_deploy.py` 不再 import `app.analyzer.*` 后删除 | 文件/目录存在 |
| `app/analyzer/llm_assistant.py` | 仅在 deploy 最小 LLM helper 已迁移/内联后删除 | 文件存在且当前仍被 deploy 使用 |
| `app/analyzer/`、`app/analyzer/prompts/`、空 `app/` | 子文件删除后若为空再删除 | 目录存在 |
| `harness/scripts/diagnose_and_fix.py`、`harness/scripts/generate_rule_evolution.py` | `IMP-3` 同步 active 引用和 `check_structure.py` 后删除 | 文件存在 |
| `harness/config/self-upgrade.yaml`、`harness/prompts/diagnosis.txt`、空 `harness/prompts/` | `check_structure.py` 与文档同步后删除 | 文件/目录存在 |

## 删除前需处理引用

| 引用面 | 当前命中 | plan 覆盖位置 | 注意 |
| ---- | ---- | ---- | ---- |
| `harness_deploy.py` 旧 LLM import | `harness/scripts/harness_deploy.py:245,252,511,619` | `IMP-1` | 这是唯一必须先迁移的代码依赖 |
| `harness_deploy.py` 旧深度分析提示 | `harness/scripts/harness_deploy.py:1064` | `IMP-1` | 删除 `python app/analyze_project.py` 提示 |
| README/project-map 旧能力基线 | README、overview、directory-map、module-map、command-map、data-flow 均仍宣传旧功能 | `IMP-4` | active 文档需收敛，change-map 历史旧条目保留 |
| help/check_structure | `help.py:18-19` 列旧脚本；`check_structure.py:38,53,55` 要求旧文件 | `IMP-3` | 删除脚本前同步，否则结构检查失败 |
| Codex command mirror | `.codex/commands/workflow/full-cycle.md:56`、`implement.md:48`、`quick-fix.md:42`、`review-fix.md:52` | `IMP-3` | 删除旧收尾调用；`FeedbackEngine` 回环记录保留 |
| workflow skills | `.agents/skills/source-command-workflow-*/SKILL.md` 仍要求运行旧脚本 | `IMP-3` | 同步 Finish 段 |
| planner agent | `.codex/agents/planner.toml:32` 仍读取 `rule-evolution-proposal.md` pending suggestions | `IMP-3` | 改为显式输入 artifacts / 手工 feedback 风险 |
| project config | `harness/config/project.yaml:14` 指向 `app/analyze_project.py` | `IMP-4` | 改为保留入口或待确认字段 |
| tests | 多个测试导入旧 analyzer 或旧脚本；`tests/test_harness_deploy.py:257` patch 旧 helper | `TST-1`、`TST-2` | Generator 不修改测试，只在 `change-summary.md` 交接 |

## 暂不处理历史引用

| 历史范围 | 当前情况 | 处理判断 |
| ---- | ---- | ---- |
| `openspec/specs/**`、历史 `openspec/changes/**` | 保留旧项目分析、自我升级、规则演化上下文 | 不清理 |
| `harness/feedback/**` | `rule-evolution-proposal.md`、error/improvement log 中有旧链路文本 | 不清理 |
| `harness/project-map/change-map.md` 旧条目 | 已有大量历史记录，且当前顶部已有 planner-replan 记录 | 只追加本次清理记录，不重写旧历史 |
| `harness/state/upgrade-history.json` | literal 扫描会命中旧 self-upgrade 文本 | 视为历史状态数据；若 Generator 的 clean scan 命中，应记录为历史残留，不为清零而改测试或状态层 |
| 本 change 的 `plan.md` / `recon.md` | 必然引用删除对象和旧脚本名 | 不作为清理失败依据 |

## 风险

| 风险 | 影响 | 缓解 |
| ---- | ---- | ---- |
| Generator 跳过 `IMP-1` 直接删 analyzer | `harness_deploy.py` 运行时 ImportError | 严格按依赖：`IMP-1` 先清零 `app.analyzer` import |
| `IMP-2` / `IMP-3` 的 `rg` 验证命令包含 `tests` | Generator 阶段会看到预期测试命中，但不能编辑测试 | 按 plan 记录到 `change-summary.md`，交给 TST-1/TST-2 |
| `rg` 扫描 `harness` 会命中 `harness/state/upgrade-history.json` | 该文件是旧自我升级历史，不是 active command/doc surface | 不为清零历史状态而删除保留状态层；必要时在 change-summary 标注 |
| 删除脚本早于更新 `check_structure.py` | 结构检查失败 | `IMP-3` 同步结构要求后再验证 |
| active command mirror 与 canonical workflow 差异 | `harness/workflow/*.md` 无旧脚本调用，但 `.codex/commands/workflow/*` 有 | 以 `.codex` command mirror 和 skills 作为用户入口重点清理 |
| 未填充 `{{test_command}}` | active coding rule 仍有占位符 | `IMP-4` 已列入修正 |
| 文档编码 | 项目中文文档需保持 UTF-8 | 后续写入统一 UTF-8 |

## 执行前提（给 Generator）

1. 从 `IMP-1` 开始，不得先删 `app/analyzer/llm_assistant.py`。
2. 第一批保留 `harness/state/workflow_state.py`、`feedback_signal.py`、`feedback_engine.py`。
3. 只清理 active surfaces；历史 OpenSpec、feedback、change-map 旧条目保留。
4. 不修改 `tests/`；测试导入/patch 目标失败写入 `change-summary.md` 交 Tester。
5. 若 clean scan 命中测试或历史状态数据，不要把它解释为需要 Generator 扩大写集。
