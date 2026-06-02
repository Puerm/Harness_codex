# Command Map

## CLI 命令

| 命令 | 用途 | 来源文件 |
| ---- | ---- | ---- |
| `python harness/scripts/help.py` | 打印所有可用命令 | `harness/scripts/help.py` |
| `python harness/scripts/init_project.py <目标路径>` | 初始化目标项目的 harness 骨架与本地上下文 | `harness/scripts/init_project.py` |
| `python harness/scripts/harness_deploy.py <目标路径>` | 对已初始化目标项目生成个性化适配建议并交互确认 | `harness/scripts/harness_deploy.py` |
| `python harness/scripts/search_notes.py <关键词>` | 搜索 project-map 与 feedback | `harness/scripts/search_notes.py` |
| `python harness/scripts/export_report.py` | 导出项目理解报告 | `harness/scripts/export_report.py` |
| `python harness/scripts/check_structure.py` | 检查当前 harness 结构完整性 | `harness/scripts/check_structure.py` |

## Codex Custom Agents

Codex project-level custom agents are registered under `.codex/agents/*.toml`.
The active harness roles are `pm`, `planner`, `explorer`, `generator`, `reviewer`, `tester`, and `harness_maintainer`.
Codex OPSX, PM, and workflow command mirrors live under `.codex/commands/`.
Codex skill entrypoints remain under `.agents/skills/`.
Workflow stages are handed off with a bounded `Codex handoff packet`; the main thread remains the orchestrator.

## Codex Workflow Entrypoints

| 命令语义 | 用途 | Codex 定义位置 |
| ---- | ---- | ---- |
| `opsx-propose <name>` | 创建 OpenSpec 变更提案与实现前 artifacts | `.codex/commands/opsx/propose.md` |
| `opsx-explore <topic>` | 进入 OpenSpec 探索模式 | `.codex/commands/opsx/explore.md` |
| `opsx-apply <name>` | 执行 OpenSpec 变更任务 | `.codex/commands/opsx/apply.md` |
| `opsx-archive <name>` | 归档已完成 OpenSpec 变更 | `.codex/commands/opsx/archive.md` |
| `pm-discuss <topic>` | 启动 PM 讨论，产出 spec 文档 | `.codex/commands/pm/discuss.md` |
| `workflow-full-cycle <topic>` | 完整开发周期 PM -> Planner -> Explorer -> Generator -> Reviewer -> Tester | `.codex/commands/workflow/full-cycle.md` |
| `workflow-implement <topic>` | 执行已有 spec 和 plan | `.codex/commands/workflow/implement.md` |
| `workflow-quick-fix <描述>` | 快速修复窄范围问题 | `.codex/commands/workflow/quick-fix.md` |
| `workflow-review-fix <topic>` | 按 Reviewer 分类处理修复 | `.codex/commands/workflow/review-fix.md` |

## 搜索命令

| 命令 | 用途 |
| ---- | ---- |
| `rg "关键词" harness/project-map/` | 搜索项目地图 |
| `rg "关键词" harness/feedback/` | 搜索反馈日志 |
| `rg "关键词" harness/rules/` | 搜索规则 |

## 变更规则

- 新增命令后必须在本文档登记。
- 修改命令参数后必须更新对应行。
- 删除命令后从 active 命令表移除，并在 `change-map.md` 记录。
