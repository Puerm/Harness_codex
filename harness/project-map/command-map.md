# Command Map

## Codex custom agents

Codex project-level custom agents are registered under `.codex/agents/*.toml`.
The active harness roles are `pm`, `planner`, `explorer`, `generator`, `reviewer`, `tester`, and `harness_maintainer`.
Codex OPSX, PM, and workflow command mirrors live under `.codex/commands/`.
Codex skill entrypoints remain under `.agents/skills/`.
Workflow stages are handed off with a bounded `Codex handoff packet`; the main thread remains the orchestrator, does not fork the full parent conversation into stage agents, reuses/resumes same-role agents when possible, and closes completed stage agents when no later loop can target them.

所有可执行命令索引。

## CLI 命令

| 命令 | 用途 | 来源文件 |
| ---- | ---- | ---- |
| `python harness/scripts/help.py` | 打印所有可用命令 | `harness/scripts/help.py` |
| `python harness/scripts/init_project.py <目标路径>` | 初始化新项目地图 | `harness/scripts/init_project.py` |
| `python harness/scripts/search_notes.py <关键词>` | 搜索笔记 | `harness/scripts/search_notes.py` |
| `python harness/scripts/export_report.py` | 导出项目理解报告 | `harness/scripts/export_report.py` |
| `python harness/scripts/generate_rule_evolution.py` | 扫描反馈信号，生成规则演化建议 | `harness/scripts/generate_rule_evolution.py` |
| `python harness/scripts/diagnose_and_fix.py` | 自我升级引擎 — 扫描反馈信号的重复模式，自动诊断并应用修复（沙盒验证） | `harness/scripts/diagnose_and_fix.py` |
| `python harness/scripts/harness_deploy.py <目标路径>` | Harness 框架个性化部署 — LLM 检测新项目并生成适配建议，交互式确认 | `harness/scripts/harness_deploy.py` |
| `python app/analyze_project.py <目标路径>` | 智能项目分析引擎 (v0.5.1: 渐进式披露 / --digest 聚焦三维度分析 / --codegraph 图谱增强) [--digest] [--max-size N] [--codegraph] | `app/analyze_project.py` |

## Codex workflow entrypoints

| 命令语义 | 用途 | Codex 定义位置 |
| ---- | ---- | ---- |
| `opsx-propose <name>` | 创建 OpenSpec 变更提案与实现前 artifacts | `.codex/commands/opsx/propose.md` |
| `opsx-explore <topic>` | 进入 OpenSpec 探索模式 | `.codex/commands/opsx/explore.md` |
| `opsx-apply <name>` | 执行 OpenSpec 变更任务 | `.codex/commands/opsx/apply.md` |
| `opsx-archive <name>` | 归档已完成 OpenSpec 变更 | `.codex/commands/opsx/archive.md` |
| `pm-discuss <topic>` | 启动 PM 讨论，产出 spec 文档 | `.codex/commands/pm/discuss.md` |
| `workflow-full-cycle <topic>` | 完整开发周期 (PM→Planner→Explorer→Generator→Reviewer→Tester) | `.codex/commands/workflow/full-cycle.md` |
| `workflow-implement <topic>` | 执行已有计划 (Explorer→Generator→Reviewer→Tester) | `.codex/commands/workflow/implement.md` |
| `workflow-quick-fix <描述>` | 快速修复 (Explorer→Generator→Tester) | `.codex/commands/workflow/quick-fix.md` |
| `workflow-review-fix <topic>` | 审查反馈修复 (三类问题自动路由) | `.codex/commands/workflow/review-fix.md` |

## 搜索命令

| 命令 | 用途 |
| ---- | ---- |
| `grep -r "关键词" harness/project-map/` | 搜索项目地图 |
| `grep -r "关键词" harness/feedback/` | 搜索反馈日志 |
| `grep -r "关键词" harness/rules/` | 搜索规则 |

## 变更规则

- 新增命令后必须在本文档中登记
- 修改命令参数后必须更新对应行
- 删除命令后标记为 `~~已移除~~`
