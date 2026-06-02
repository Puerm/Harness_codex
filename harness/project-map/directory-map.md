# Directory Map

## Codex Runtime Registration

`.codex/config.toml` configures Codex custom-agent concurrency and depth.
`.codex/agents/*.toml` registers the project-level Codex custom agents used by the harness workflow.
`.codex/commands/` mirrors OPSX, PM, and workflow command semantics for Codex-native orchestration.
`.agents/skills/` contains Codex skill entrypoints.
`AGENTS.md` is the required target-local context entrypoint for deployed harness projects.

## 当前目录结构

```text
AI_Project_Notebook/
├── AGENTS.md
├── README.md
├── data/
├── openspec/
│   ├── specs/
│   └── changes/
├── harness/
│   ├── config/
│   │   └── project.yaml
│   ├── feedback/
│   │   ├── error-log.md
│   │   └── improvement-log.md
│   ├── project-map/
│   │   ├── overview.md
│   │   ├── project-overview.md
│   │   ├── directory-map.md
│   │   ├── module-map.md
│   │   ├── command-map.md
│   │   ├── data-flow.md
│   │   └── change-map.md
│   ├── rules/
│   │   ├── coding-rules.md
│   │   ├── data-safety-rules.md
│   │   └── workflow-rules.md
│   ├── scripts/
│   │   ├── check_structure.py
│   │   ├── export_report.py
│   │   ├── harness_deploy.py
│   │   ├── help.py
│   │   ├── init_project.py
│   │   └── search_notes.py
│   ├── skills/
│   ├── state/
│   │   ├── __init__.py
│   │   ├── feedback_engine.py
│   │   ├── feedback_signal.py
│   │   └── workflow_state.py
│   └── workflow/
│       ├── README.md
│       ├── full-cycle.md
│       ├── implement.md
│       ├── quick-fix.md
│       └── review-fix.md
├── .codex/
│   ├── agents/
│   ├── commands/
│   │   ├── opsx/
│   │   ├── pm/
│   │   └── workflow/
│   └── config.toml
├── .agents/
│   └── skills/
└── tests/
```

## 目录职责

| 目录 | 职责 |
| ---- | ---- |
| `harness/scripts/` | 保留 CLI：help、init、deploy、search、export、structure check |
| `harness/workflow/` | canonical workflow frontmatter 与阶段定义 |
| `.codex/commands/` | Codex 命令镜像，指导主线程编排 |
| `.codex/agents/` | Codex custom-agent 角色契约 |
| `.agents/skills/` | Codex skill entrypoints |
| `harness/state/` | workflow loop 状态、反馈信号模型与反馈引擎 |
| `harness/feedback/` | 手工错误和改进日志 |
| `openspec/` | 需求、计划、阶段产物与历史变更 |

## 变更规则

- 新增、删除或重命名目录后必须更新本文档。
- 修改目录职责后检查 `overview.md` 是否需要同步。
