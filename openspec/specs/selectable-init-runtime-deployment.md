# Spec: selectable-init-runtime-deployment

## 1. 要解决什么问题

`init_project.py` 当前会同时部署 Claude Code 和 Codex 两套 harness runtime 文件。用户在目标项目中可能只需要其中一套，尤其是在 Codex 项目中不希望额外生成 `.claude/`，在 Claude Code 项目中也不一定需要 `.codex/`。

这会造成目标项目目录噪声、结构检查期望不准确，以及不同运行时职责边界不清晰。

## 2. 版本目标

更新 `harness/scripts/init_project.py`，通过命令行参数选择部署 Claude Code、Codex 或两者的 harness runtime。默认行为保持兼容：未指定参数时仍部署两者。

## 3. 功能清单

### 本版本实现

| 功能 | MVP 描述 | 验收标准 |
| ---- | -------- | -------- |
| runtime 选择参数 | 为 `init_project.py` 增加命令行参数，支持选择 `claude`、`codex`、`both` | `python harness/scripts/init_project.py <目标路径> --runtime codex` 只部署 Codex runtime；`--runtime claude` 只部署 Claude Code runtime；`--runtime both` 部署两者 |
| 默认兼容行为 | 不传 `--runtime` 时沿用当前行为 | `python harness/scripts/init_project.py <目标路径>` 仍同时部署 `.claude/` 和 `.codex/` |
| Claude Code runtime 完整部署 | 选择 `claude` 时部署完整 Claude Code harness 能力 | 目标项目包含 `.claude/agents/`、`.claude/commands/pm/`、`.claude/commands/workflow/`、`.claude/commands/opsx/`、`.claude/skills/openspec-*` |
| Codex runtime 完整部署 | 选择 `codex` 时部署 Codex harness 能力 | 目标项目包含 `.codex/agents/`、`.codex/commands/`、`.codex/config.toml` |
| 结构检查按 runtime 适配 | 目标项目的 `check_structure.py` 只检查已选择 runtime 的必需文件 | `--runtime codex` 部署后运行目标项目 `python harness/scripts/check_structure.py` 不要求 `.claude/`；`--runtime claude` 不要求 `.codex/`；`both` 两者都检查 |
| 模板填充覆盖所选 runtime | 只对已部署 runtime 文件执行模板占位符填充 | 所选 runtime 的 agent/command/skill 文件中不残留 `{{test_command}}` 等模板占位符 |
| runtime 解耦验证 | 证明 Codex-only 和 Claude-only 部署产物没有跨 runtime 依赖 | `--runtime codex` 部署产物中不存在 `.claude/`，且 `.codex/`、`.agents/skills/`、`harness/` 的运行相关文件不引用 `.claude/agents`；`--runtime claude` 部署产物中不存在 `.codex/`，且 `.claude/`、`harness/` 的运行相关文件不引用 `.codex`；两种部署都能通过目标项目结构检查 |
| 文档与命令索引同步 | README 和 project-map 记录新的初始化参数和 runtime 行为 | `README.md`、`harness/project-map/command-map.md`、`harness/project-map/directory-map.md`、`harness/project-map/change-map.md` 与实现一致 |

### 暂不实现

| 功能 | 说明 |
| ---- | ---- |
| 交互式 runtime 选择 | 本版本只做命令行参数，不做运行时询问 |
| 自动检测用户使用 Claude Code 还是 Codex | 本版本由用户显式传参选择 |
| 删除仓库自身 `.claude/` 兼容文件 | 本版本只影响 `init_project.py` 部署结果，不移除当前仓库兼容层 |
| harness_deploy.py 的同类 runtime 选择 | 本版本聚焦 `init_project.py` |

## 4. 风险与未决问题

| 风险/问题 | 处理策略 |
| --------- | -------- |
| 部署后的 `check_structure.py` 如何知道所选 runtime | 实现阶段应采用明确、可测试的机制写入或配置 runtime 期望 |
| 现有测试默认假设同时部署 `.claude/` 和 `.codex/` | 保留默认 both 测试，并新增 claude-only / codex-only 测试 |
| Claude Code 完整部署范围比当前默认更多 | 明确将 `opsx` commands 和 `openspec-*` skills 纳入 Claude Code runtime 完整部署 |
| 单 runtime 目标项目可能缺少另一套 runtime 的文档说明 | 目标项目文档应说明当前部署 runtime，避免结构检查与目录说明不一致 |
| 共享 harness workflow 文档仍可能提到具体 runtime 路径 | Planner/Explorer 阶段必须区分文档历史说明与实际运行依赖；实现阶段应消除会影响单 runtime 部署的跨 runtime 引用，或将其改为 runtime 中立描述 |
