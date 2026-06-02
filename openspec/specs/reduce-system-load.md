# Spec: reduce-system-load

## 1. Problem

项目经过多轮开发后，功能、规则、workflow、agent/skill/command 入口、反馈日志、项目地图和历史 OpenSpec 产物之间出现明显熵增。旧项目分析功能、自我诊断/规则演化链路、历史引用和文档说明已经形成维护负担，影响后续重新设计自动升级框架。

当前需要先清理出一个更轻、更明确的 Harness 基线，再在干净版本上重新设计新的自动升级框架。

## 2. Version Goal

完成第一批中等力度减负清理：

- 全面盘点项目模块、功能和引用关系。
- 直接删除明确不再保留的功能代码、测试、命令入口和结构检查要求。
- 同步 README、项目地图、规则和测试，使项目只保留当前确认的核心能力。
- 不在本轮重新设计自动升级框架，只为后续设计留下干净基线。

## 3. Feature List

### In Scope

| Feature | MVP Description | Acceptance Criteria |
| ---- | ---- | ---- |
| 全项目引用盘点 | 在删除前盘点模块、命令、测试、项目地图和 OpenSpec/skill/command 对旧功能的引用 | `openspec/changes/reduce-system-load/recon.md` 列出保留能力、删除候选、疑似依赖和风险 |
| 删除项目分析功能 | 删除旧项目分析入口与绑定代码，包括 `app/analyze_project.py`、`app/analyzer/` 和相关测试 | 项目不再提供 `python app/analyze_project.py`；README、help、command-map、module-map、data-flow 不再宣传旧项目分析功能 |
| 删除自我诊断与规则演化链路 | 删除 `diagnose_and_fix.py`、`generate_rule_evolution.py`、`self-upgrade.yaml`、`diagnosis.txt` 及相关测试/入口 | 结构检查不再要求这些文件；README/help/command-map/workflow finish 不再调用自我诊断或规则演化 |
| 保留 harness 初始化/部署 | 保留 `harness/scripts/init_project.py` 和 `harness/scripts/harness_deploy.py` 的可运行能力 | 聚焦测试覆盖 init/deploy 仍通过；结构检查通过 |
| 保留 Codex 多 agent workflow | 保留 `.codex/agents/`、`.codex/commands/`、`.agents/skills/` 和 `harness/workflow/` | Codex workflow 入口仍存在，相关回归测试通过 |
| 保留 OpenSpec 变更管理 | 保留 `openspec/` specs/changes 与 OPSX skill/command 入口 | OPSX apply/propose/explore/archive 文档与测试仍通过 |
| 保留 CodeGraph MCP 能力 | 保留项目外部 CodeGraph MCP/结构化代码查询能力，不保留绑定旧项目分析功能的 `app/analyzer/codegraph.py` | AGENTS/README 中不把旧 `--codegraph` 分析入口当作保留能力；CodeGraph MCP 使用说明不受删除影响 |
| 同步项目地图与测试 | 更新 `harness/project-map/`、`README.md`、`harness/scripts/help.py`、`harness/scripts/check_structure.py` 和测试集 | `python harness/scripts/check_structure.py` 和保留范围测试通过 |

### Out of Scope

- 本轮不重新设计新的自动升级框架。
- 本轮不删除 OpenSpec 历史变更记录，除非 Explorer 证明它们被当作主动入口或结构要求。
- 本轮不删除 Codex 多 agent workflow、OpenSpec 变更管理、harness 初始化/部署能力。
- 本轮不修改 CodeGraph MCP 服务或 AGENTS.md 中的 CodeGraph MCP 使用规则。

## 4. Risks and Open Questions

- 删除 `app/analyzer/llm_assistant.py` 可能影响 `harness_deploy.py` 的 LLM 检测路径；Explorer 必须确认实际 import 关系。
- 删除 `FeedbackEngine` 或 `FeedbackSignal` 可能影响 `WorkflowState.to_feedback_signal()` 或历史测试；第一批清理可先删除自我诊断/规则演化入口，状态层是否继续保留由 Explorer 盘点后决定。
- `harness/workflow/*.md` 的 Finish 阶段目前仍可能引用规则演化/自诊断，需要同步删除或改为普通验证总结。
- 项目地图中旧分析功能占比较高，清理后需要重写 module-map、command-map、data-flow 和 overview 的当前状态。
- 中等力度清理允许删除明确废弃内容，但任何会破坏保留核心能力的改动必须先降级为风险或待确认。
