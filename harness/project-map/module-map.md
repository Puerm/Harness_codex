# Module Map

当前 active 模块职责、接口和边界。

## Harness Scripts

| 文件路径 | 模块描述 | 主要函数 | 主要类 |
| ---- | ---- | ---- | ---- |
| `harness/scripts/check_structure.py` | 结构完整性检查，验证 AGENTS、harness、Codex runtime、commands 和 skills 必要文件 | `check_structure` | - |
| `harness/scripts/help.py` | 打印当前保留 CLI 与手工操作入口 | `_load_project_config` | - |
| `harness/scripts/init_project.py` | 初始化目标项目：复制 harness、生成或保留 AGENTS、本地 project-map/rules 骨架、Codex agents/commands/skills | `init_project`, `scan_tree`, `generate_directory_map`, `_ensure_agents_md`, `_make_agents_md` | - |
| `harness/scripts/harness_deploy.py` | 个性化部署：检测目标项目、生成适配建议、逐项确认并原子写入 | `main`, `detect_project`, `generate_adaptations`, `_load_dotenv`, `_get_llm_config`, `_call_llm`, `check_api_key_available`, `_generate_adapted_agents_md`, `_generate_adapted_project_yaml` | - |
| `harness/scripts/search_notes.py` | 搜索 project-map 和 feedback 中的关键词 | `search_files`, `main` | - |
| `harness/scripts/export_report.py` | 导出项目地图与反馈摘要 | `collect_sections`, `main` | - |

## Workflow State

| 文件路径 | 模块描述 | 主要函数 | 主要类 |
| ---- | ---- | ---- | ---- |
| `harness/state/feedback_signal.py` | 反馈信号数据模型 | `to_dict`, `from_dict`, `to_json_schema` | `FeedbackSignal` |
| `harness/state/feedback_engine.py` | 反馈信号读写、去重与模式检测能力，第一批减负中保留 | `load_signals`, `add_signal`, `save_signals`, `detect_patterns` | `FeedbackEngine` |
| `harness/state/workflow_state.py` | 工作流状态管理、偏差趋势和 loop 决策 | `init`, `record_stage`, `get_deviation_trend`, `should_continue_loop`, `to_feedback_signal` | `WorkflowState` |

## Config And Runtime

| 文件路径 | 模块描述 |
| ---- | ---- |
| `harness/config/project.yaml` | 项目模板变量定义和当前项目元数据 |
| `.codex/agents/*.toml` | Codex custom-agent 角色契约 |
| `.codex/commands/**` | Codex OPSX / PM / workflow 命令镜像 |
| `.agents/skills/**/SKILL.md` | Codex skill entrypoints |
| `harness/workflow/*.md` | canonical workflow 阶段定义 |

## 登记规则

1. 新增模块时必须登记文件路径、用途和主要接口。
2. 修改公开函数签名后更新对应行。
3. 删除模块后从 active 模块表移除，并在 `change-map.md` 记录。
