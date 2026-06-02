# AI Project Notebook

AI Project Notebook 是面向 AI 辅助开发的 Harness 工作台。当前 active baseline 聚焦在框架部署、Codex 多 agent 工作流、OpenSpec 变更管理、项目地图、规则和反馈记录。

## 核心能力

- Harness 初始化：`init_project.py` 将 harness 骨架、项目地图、规则、Codex agents、commands 和 skills 部署到目标项目。
- Harness 个性化部署：`harness_deploy.py` 读取目标项目特征，生成 Codex artifacts、`AGENTS.md`、`project.yaml`、workflow 和 rules 的适配建议，并逐项交互确认。
- Codex 多 agent 工作流：PM、Planner、Explorer、Generator、Reviewer、Tester 和 Harness Maintainer 通过 bounded `Codex handoff packet` 协作。
- OpenSpec 变更管理：`openspec/specs/` 与 `openspec/changes/` 保存需求、计划、侦察、实现、审查和测试阶段产物。
- 外部 CodeGraph MCP：结构性代码问题通过 `codegraph_*` MCP 工具处理；该能力由 `AGENTS.md` 约束，不依赖仓库内旧分析模块。
- Workflow state 与反馈记录：`harness/state/` 保留 workflow loop 状态、`FeedbackSignal` 与 `FeedbackEngine`；错误和改进仍手工记录到 `harness/feedback/`。

## Codex Custom Agents

Codex project-level custom agents live in `.codex/agents/*.toml`.

This repository registers these harness roles:

- `pm`
- `planner`
- `explorer`
- `generator`
- `reviewer`
- `tester`
- `harness_maintainer`

`.codex/commands/` mirrors OPSX, PM, and workflow command semantics for Codex orchestration. `.agents/skills/` contains Codex skill entrypoints; it is not the custom-agent registry. If a Codex session was already open before these files were added, restart or refresh the session so the custom-agent registry is reloaded.

Codex workflow orchestration is main-thread led:

- the main thread stays as the lightweight orchestrator;
- each stage receives a small `Codex handoff packet` rather than the full parent conversation;
- same-role agents are reused or resumed when possible and closed when no later loop can target them;
- stage agents write detailed artifacts under `openspec/changes/{topic}/` and return only concise summaries;
- stage agents do not spawn child agents or route sibling stages.

## 启动 Codex 多 Agent 工作流

在 Codex 对话中直接输入工作流请求即可启动。`<topic>` 建议使用 kebab-case，例如 `add-note-search`。

```text
运行 workflow-full-cycle <topic>：<你要实现的功能>
```

| 入口 | 适用场景 |
| ---- | ---- |
| `workflow-full-cycle <topic>` | 新功能，从 PM 需求讨论开始，走完整 PM -> Planner -> Explorer -> Generator -> Reviewer -> Tester 流程 |
| `workflow-implement <topic>` | 已有 `openspec/specs/{topic}.md` 和 `openspec/changes/{topic}/plan.md`，直接进入实现工作流 |
| `workflow-quick-fix <描述>` | 小 bug、小文案、配置或窄范围修改 |
| `workflow-review-fix <topic>` | 已有 `openspec/changes/{topic}/review.md`，按 Reviewer 分类分流修复 |
| `pm-discuss <topic>` | 只做需求讨论并产出 spec，不进入实现 |

启动后主线程会作为轻量编排器：PM 先澄清需求并等待你确认 spec；`pause = true` 的 Planner/Reviewer 阶段也会停下来等你确认。若当前 Codex 会话没有热加载 `.codex/agents/*.toml`，编排器会读取同一份 agent 契约并显式 fallback 执行；刷新或重启 Codex 会话后，项目 custom agents 更可能被原生识别。

## 版本

**v1.0** — Harness 框架个性化部署与 Codex 多 agent 工作流。当前批次已收敛 active surface，保留 init/deploy、workflow、OpenSpec、外部 CodeGraph MCP、workflow state 和手工反馈记录。

## 快速开始

```bash
# 查看所有可用命令
python harness/scripts/help.py

# 初始化目标项目的 harness 骨架
python harness/scripts/init_project.py <目标项目路径>

# 对已初始化目标项目生成个性化适配建议
python harness/scripts/harness_deploy.py <目标项目路径>

# 搜索项目地图和反馈记录
python harness/scripts/search_notes.py <关键词>

# 导出项目理解报告
python harness/scripts/export_report.py

# 检查当前 harness 结构
python harness/scripts/check_structure.py
```

LLM 只增强 `harness_deploy.py` 的目标项目检测和适配建议；无 API Key 时会降级到静态检测和模板替换。配置 API Key：在项目根目录创建 `.env` 并写入 `ANTHROPIC_API_KEY=...` 或 `LLM_API_KEY=...`。

## 目录结构

```text
AI-Project-Notebook/
├── README.md
├── AGENTS.md
├── data/                      # 用户数据（不可删除）
├── tests/                     # 测试代码，Tester 阶段维护
├── openspec/
│   ├── changes/               # 活跃变更与历史变更
│   └── specs/                 # 能力规范
├── harness/
│   ├── rules/                 # coding / data-safety / workflow 规则
│   ├── scripts/               # help / init / deploy / search / export / check_structure
│   ├── workflow/              # full-cycle / implement / quick-fix / review-fix
│   ├── config/                # project.yaml 模板变量
│   ├── state/                 # workflow state、feedback signal、feedback engine
│   ├── project-map/           # 项目知识地图
│   └── feedback/              # 手工错误与改进日志
├── .codex/
│   ├── agents/                # Codex 项目级 agent 定义
│   ├── commands/              # Codex OPSX / PM / workflow 编排说明
│   └── config.toml            # Codex agent 并发与深度配置
└── .agents/
    └── skills/                # Codex skill entrypoints
```

## 规则

- 修改目录结构后更新 `harness/project-map/directory-map.md`。
- 添加或删除命令后更新 `harness/project-map/command-map.md`。
- 修改模块职责后更新 `harness/project-map/module-map.md`。
- 修改数据流或文件格式后更新 `harness/project-map/data-flow.md`。
- 不得删除 `data/` 下的用户数据。
- 代码修改后运行 `python harness/scripts/check_structure.py`，并按变更风险运行聚焦验证。
