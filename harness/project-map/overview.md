# Project Overview

## 项目名称

AI Project Notebook

## 一句话描述

面向 AI 辅助开发的 Harness 工作台：负责把项目上下文、规则、OpenSpec 变更和 Codex 多 agent 工作流组织成可交接、可验证的本地协作系统。

## 当前版本

v1.0 — Harness 框架个性化部署与 Codex 多 agent 工作流。

## 当前核心能力

1. **Harness 初始化** — `init_project.py` 将 harness 骨架、项目地图、规则、Codex agents、commands 和 skills 部署到目标项目。
2. **Harness 个性化部署** — `harness_deploy.py` 读取目标项目特征，生成适配建议，并通过交互式确认写入目标项目。
3. **Codex 多 agent 工作流** — PM、Planner、Explorer、Generator、Reviewer、Tester 和 Harness Maintainer 通过 bounded `Codex handoff packet` 协作。
4. **OpenSpec 变更管理** — `openspec/specs/` 和 `openspec/changes/` 保存需求、计划、侦察、实现、审查、测试和归档产物。
5. **外部 CodeGraph MCP 规则** — 结构性代码问题通过 `codegraph_*` MCP 工具回答；该规则保留在 `AGENTS.md`，不依赖仓库内旧分析模块。
6. **Workflow state 与反馈记录** — `workflow_state.py`、`feedback_signal.py` 和 `feedback_engine.py` 保留，用于 workflow loop 状态、反馈信号模型和手工反馈记录。

## 当前状态

| 指标 | 状态 |
| ---- | ---- |
| 应用入口 | `harness/scripts/help.py`, `init_project.py`, `harness_deploy.py` |
| Codex agent | 7 个：pm / planner / explorer / generator / reviewer / tester / harness_maintainer |
| 工作流入口 | full-cycle / implement / quick-fix / review-fix |
| OpenSpec | active changes 与 specs 保留 |
| 状态层 | `workflow_state.py`, `feedback_signal.py`, `feedback_engine.py` 保留 |
| 第一批减负 | 删除旧 analyzer 与自我诊断链路；测试迁移交给 Tester |

## 下一步

1. 由 Tester 删除或改写废弃功能测试，恢复全量测试通过。
2. 在实际目标项目中验证 `init_project.py` 与 `harness_deploy.py` 的部署体验。
3. 后续如需继续瘦身状态层，先新增计划并移除 active workflow mirror 对 `FeedbackEngine` 的依赖。
