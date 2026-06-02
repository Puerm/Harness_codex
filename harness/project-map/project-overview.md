# AI Project Notebook 项目概览

## 项目定位

AI Project Notebook 是面向 AI 辅助开发的 Harness 工作台，用于沉淀项目上下文、规则、OpenSpec 变更和 Codex 多 agent 工作流。

## 当前保留能力

| 能力 | 状态 | 入口 |
| ---- | ---- | ---- |
| Harness 初始化 | 保留 | `python harness/scripts/init_project.py <目标路径>` |
| Harness 个性化部署 | 保留 | `python harness/scripts/harness_deploy.py <目标路径>` |
| Codex 多 agent workflow | 保留 | `.codex/commands/workflow/*.md` |
| OpenSpec 变更管理 | 保留 | `openspec/specs/`, `openspec/changes/` |
| 外部 CodeGraph MCP | 保留 | `AGENTS.md` 中的 `codegraph_*` 规则 |
| Workflow state / feedback signal | 保留 | `harness/state/*.py` |
| 手工错误与改进记录 | 保留 | `harness/feedback/*.md` |

## 当前边界

- 旧项目分析代码不再是 active 能力。
- 自我诊断、自动修复和规则演化脚本链路不再是 active 能力。
- 测试文件的废弃覆盖删除或改写由 Tester 阶段处理。
- 历史 OpenSpec、feedback log 和 change-map 旧条目保留为历史记录，不作为当前能力声明。

## 验证入口

```bash
python harness/scripts/help.py
python harness/scripts/check_structure.py
```
