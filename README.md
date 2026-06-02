# AI Project Notebook

## Codex custom agents

Codex project-level custom agents live in `.codex/agents/*.toml`.

This repository registers the harness roles as Codex custom agents:

- `pm`
- `planner`
- `explorer`
- `generator`
- `reviewer`
- `tester`
- `harness_maintainer`

`.codex/commands/` mirrors the PM and workflow command semantics for Codex orchestration.
`.agents/skills/` contains Codex skill entrypoints. It is not the custom-agent registry.
If a Codex session was already open before these files were added, restart or refresh the session so the custom-agent registry is reloaded.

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

常用入口：

| 入口 | 适用场景 |
| ---- | ---- |
| `workflow-full-cycle <topic>` | 新功能，从 PM 需求讨论开始，走完整 PM → Planner → Explorer → Generator → Reviewer → Tester 流程 |
| `workflow-implement <topic>` | 已有 `openspec/specs/{topic}.md` 和 `openspec/changes/{topic}/plan.md`，直接进入实现工作流 |
| `workflow-quick-fix <描述>` | 小 bug、小文案、配置或窄范围修改 |
| `workflow-review-fix <topic>` | 已有 `openspec/changes/{topic}/review.md`，按 Reviewer 分类自动分流修复 |
| `pm-discuss <topic>` | 只做需求讨论并产出 spec，不进入实现 |

启动后主线程会作为轻量编排器：PM 先澄清需求并等待你确认 spec；`pause = true` 的 Planner/Reviewer 阶段也会停下来等你确认。若当前 Codex 会话没有热加载 `.codex/agents/*.toml`，编排器会读取同一份 agent 契约并显式 fallback 执行；刷新或重启 Codex 会话后，项目 custom agents 更可能被原生识别。

面向 AI 辅助开发的项目理解与 Harness 反馈工作台。

**核心能力：** 项目分析（渐进式披露 + LLM 三维度分析）→ Agent 工作流编排 → 反馈信号收集 → 规则演化 → **框架自我升级**（自动检测→诊断→修复→沙盒验证）→ **Harness 框架通用化**（语言无关，可部署到非 Python 项目）。

## 版本

**v1.0** — Harness 框架个性化部署。新增 `harness_deploy.py` — LLM 自动检测新项目技术栈并生成适配建议，逐项交互式确认（y/n/e），确认后原子写入。Agent 定义文件引入可适配区标记（ADAPTABLE_ZONE），部署时 LLM 只修改标记内的语言特定内容。

### 版本历史

| 版本 | 关键能力 |
| ---- | ---- |
| v0.3 | 智能项目分析引擎 — 自动扫描 + LLM 语义增强 |
| v0.4 | 渐进式披露 — 引导文件 + LLM 业务板块识别 |
| v0.5 | codebase-digest + 三维度聚焦分析 |
| v0.6 | Agent 工作流编排 — PM→Planner→Explorer→Generator→Reviewer→Tester |
| v0.7 | 反馈调节系统 — FeedbackSignal + 重复模式检测 + 偏差趋势自适应回环 |
| v0.8 | 自我升级引擎 — LLM 诊断 + worktree 沙盒 + 自动修复合并 |
| v0.9 | Harness 框架通用化 — project.yaml 模板变量 + 语言无关 agent/规则 + 目录结构分离 |
| v1.0 | Harness 框架个性化部署 — LLM 检测新项目 + 适配建议生成 + 交互式确认 |

## 快速开始

```bash
# 查看所有可用命令
python harness/scripts/help.py

# 查看项目总览
cat harness/project-map/overview.md

# 渐进式分析项目（无 LLM 也能运行，LLM 增强分析深度）
python app/analyze_project.py <目标路径>

# 聚焦三维度分析（架构/用户故事/风险，需 LLM）
pip install codebase-digest
python app/analyze_project.py <目标路径> --digest

# CodeGraph 图谱增强分析（需预先安装 CodeGraph 并完成索引，可与 --digest 组合使用）
python app/analyze_project.py <目标路径> --codegraph

# 规则演化检查（扫描反馈信号，检测重复模式，不依赖 LLM）
python harness/scripts/generate_rule_evolution.py

# Harness 自我升级（自动诊断并修复重复问题，LLM 提升诊断精度）
python harness/scripts/diagnose_and_fix.py          # 交互模式
python harness/scripts/diagnose_and_fix.py --yes    # 自动确认 semi-auto
python harness/scripts/diagnose_and_fix.py --dry-run # 仅诊断不修改

# Harness 框架个性化部署（LLM 驱动，交互式确认）
python harness/scripts/harness_deploy.py <目标项目路径>
```

## 在新项目中使用

```bash
# 初始化 harness 骨架
python harness/scripts/init_project.py <目标项目路径>

# 分析目标项目
python app/analyze_project.py <目标项目路径>
```

> **提示**：LLM 增强分析深度，但不是硬依赖。无 API Key 时，项目分析降级为纯静态扫描，自我升级引擎降级为规则匹配模式。配置 API Key：在 Notebook 根目录创建 `.env` 写入 `ANTHROPIC_API_KEY=你的Key`。

## 目录结构

```
AI-Project-Notebook/
├── README.md
├── AGENTS.md
├── app/
│   ├── analyze_project.py      # 智能项目分析引擎入口
│   └── analyzer/              # 智能项目分析引擎
│       ├── prompts/           # 分析 prompt 模板
│       ├── scanner.py         # 目录扫描 + 源码根检测
│       ├── llm_assistant.py   # LLM 调用基础设施
│       ├── map_writer.py      # 项目地图生成
│       └── ...
├── data/                      # 用户数据（不可删除）
├── tests/                     # 测试代码
├── openspec/
│   ├── changes/               # 活跃变更 + 归档
│   └── specs/                 # 能力规范
├── harness/
│   ├── rules/                 # 可执行规则（coding / data-safety / workflow）
│   ├── scripts/               # CLI 脚本
│   │   ├── generate_rule_evolution.py
│   │   ├── diagnose_and_fix.py   # 自我升级引擎
│   │   └── harness_deploy.py     # 个性化部署引擎
│   ├── workflow/              # 工作流定义（full-cycle / implement / quick-fix / review-fix）
│   ├── config/                # 配置
│   │   ├── project.yaml       # 项目模板变量
│   │   └── self-upgrade.yaml  # 自我升级配置
│   ├── prompts/               # LLM prompt 模板
│   │   └── diagnosis.txt
│   ├── state/                 # 运行时状态 + 反馈引擎
│   │   ├── feedback_signal.py
│   │   ├── feedback_engine.py
│   │   └── workflow_state.py
│   ├── project-map/           # 项目知识地图
│   └── feedback/              # 错误与改进日志
├── .codex/
│   ├── agents/                # Codex 项目级 Agent 定义（pm / planner / explorer / generator / reviewer / tester）
│   ├── commands/              # Codex OPSX/PM/workflow 编排说明
│   └── config.toml            # Codex agent 并发与深度配置
└── .agents/
    └── skills/                # Codex skill entrypoints
```

## 规则

- 修改目录结构后必须更新 `harness/project-map/directory-map.md`
- 添加新命令后必须更新 `harness/project-map/command-map.md`
- 不得删除 `data/` 下的用户数据
- 任何代码修改后运行项目配置的结构验证命令
- 修改 harness 规则/agent 后运行 `python harness/scripts/diagnose_and_fix.py` 检查是否有可自动修复的重复模式
