# generic-agent-deployment 变更摘要

## 结论

Generator 已完成 plan 中 `IMP-1` 至 `IMP-5` 的实现任务；未修改 `tests/` 下任何文件。工作区中已有的中文输出策略、模型配置、PM 门禁和测试文件改动均被保留，没有回退。

## Review-fix 第一类问题确认

Reviewer 记录的两个第一类待确认问题已确认归属：

- `.codex/agents/harness_maintainer.toml`：该文件在本轮 `generic-agent-deployment` Generator 实现开始前已处于未提交修改状态，改动内容为既有的 `Language policy`，不属于本轮 `IMP-1` 六个 full-cycle agent 通用化范围。本轮未修改或回退该文件。
- `tests/test_codex_agents.py`：该文件在本轮 `generic-agent-deployment` Generator 实现开始前已处于未提交修改状态，改动内容为既有中文输出策略和 PM 门禁测试，不属于本轮 Generator 实现范围。本轮遵守“不修改 `tests/`”约束，未修改或回退该文件。

因此本次 review-fix 只补充交接说明，不做代码或测试文件修正。

## 已完成任务

### IMP-1：通用化六个 full-cycle agent 契约

- 更新 `.codex/agents/pm.toml`、`.codex/agents/planner.toml`、`.codex/agents/explorer.toml`、`.codex/agents/generator.toml`、`.codex/agents/reviewer.toml`、`.codex/agents/tester.toml`。
- 保留现有 `model`、`reasoning_effort`、中文输出策略、PM 讨论门禁和 workflow routing markers。
- 新增目标项目本地上下文优先规则：优先读取目标项目 `AGENTS.md`、`harness/project-map/`、`harness/rules/`；不得用来源 harness 仓库历史、来源 project-map、来源规则、历史 OpenSpec 或反馈日志补全目标事实。
- 明确缺失上下文处理：PM/Planner 标记待确认或风险，Explorer/Tester 输出阻塞，Generator/Reviewer 不自行猜测。

### IMP-2：同步 Codex 命令镜像和 canonical workflow 边界

- 更新 `.codex/commands/pm/discuss.md` 与 `.codex/commands/workflow/{full-cycle,implement,quick-fix,review-fix}.md`。
- 更新 `harness/workflow/{full-cycle,implement,quick-fix,review-fix}.md`。
- 明确编排器只传目标项目路径、topic、输入产物、输出产物和阶段摘要；子 agent 自行读取目标本地上下文。
- 统一缺失上下文处理为提问、待确认、风险或阻塞，禁止回读来源项目历史来填补目标项目事实。

### IMP-3：增强 `init_project.py` 最小上下文骨架部署

- `harness/scripts/init_project.py` 现在会在目标项目根生成或保留 `AGENTS.md`。
- 若目标已有 `AGENTS.md`，不会覆盖；仅在缺少 harness 指引时追加最小入口说明。
- `project.yaml` 新增 `test_command_status`、`domain`、`description`、`entry_point`、`detection_notes`，将静态推断结果标为待确认或风险。
- 初始化 project-map 模板改为只写目标项目可确认信息和待确认项，避免来源项目历史或专属命令进入目标项目。

### IMP-4：调整结构检查和 deploy 适配边界

- `harness/scripts/check_structure.py` 将根 `AGENTS.md` 纳入必需文件，当前仓库和初始化后的目标项目均可通过结构检查。
- `harness/scripts/harness_deploy.py` 将静态检测测试命令标为待确认，输出 `detection_notes`，并在 `project.yaml` 与 `AGENTS.md` 中区分已检测事实和待确认/风险。
- LLM 适配 prompt 增加边界：只能使用目标项目检测结果和用户确认信息，不得补入部署来源项目事实。

### IMP-5：同步项目地图和变更记录

- 更新 `harness/project-map/module-map.md`、`harness/project-map/data-flow.md`、`harness/project-map/directory-map.md`。
- 更新 `harness/project-map/change-map.md` 记录本次 Generator 实现范围和验证结果。
- 因一次初始化测试回归失败已按规则记录到 `harness/feedback/error-log.md`，并已修复。

## 验证

- `python -m py_compile harness/scripts/init_project.py harness/scripts/check_structure.py harness/scripts/harness_deploy.py`：通过。
- `python harness/scripts/check_structure.py`：通过（62/62）。
- `python -m pytest tests/test_codex_agents.py tests/test_init_project.py tests/test_harness_deploy.py -q`：通过（40 passed）。
- 临时 Python 目标项目运行 `python harness/scripts/init_project.py <target>` 后，再运行目标项目本地 `python harness/scripts/check_structure.py`：通过（62/62）。

## 未执行事项

- 未修改 `tests/` 下任何文件；`TST-` 任务仍由 Tester 负责。
- 未执行真实示例项目 full-cycle 验收；该项属于 `TST-5`。
