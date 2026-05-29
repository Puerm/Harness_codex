# Spec: generic-agent-deployment

## 1. Problem

当前 full-cycle agent 角色定义和部署产物可能混入当前项目特色，导致通过 `init_project.py` 部署到其他项目后，agent 仍依赖源项目上下文，或无法在目标项目中跑通完整 full-cycle 流程。

用户希望所有 full-cycle agent 都具有通用性：这套机制既能在本项目成功运行，也能使用 `init_project.py` 部署到其他项目之后继续顺利运行。这里的“通用性”不是只检查文件存在，而是要求部署后的目标项目能够基于本地上下文实际完成一次完整 full-cycle。

## 2. Version Goal

让 `pm`、`planner`、`explorer`、`generator`、`reviewer`、`tester` 六个 full-cycle agent 具备跨项目通用性。

agent 角色定义只保留跨项目职责、流程规则、输入输出、安全边界、上下文发现规则和不确定项处理规则。项目名称、业务领域、技术栈、测试命令、目录结构、编码规则细节、具体文件路径、当前仓库历史等项目特色内容，必须放在目标项目本地的 `AGENTS.md`、`harness/project-map/`、`harness/rules/` 或配置文件中。

部署到一个具备真实技术栈和测试命令的示例项目后，应能使用小而真实的任务跑通一次完整 full-cycle，并让每个阶段产生有效产物。

## 3. Feature List

### In Scope

| Feature | MVP Description | Acceptance Criteria |
| ---- | ---- | ---- |
| Full-cycle agent 角色定义通用化 | 清理 `pm`、`planner`、`explorer`、`generator`、`reviewer`、`tester` 的角色定义，只保留跨项目职责、流程规则、输入输出、安全边界、上下文发现规则和不确定项处理规则。 | 六个 agent 的角色定义中不包含项目名称、业务领域、技术栈、测试命令、目录结构、编码规则细节、具体文件路径、当前仓库历史等项目特色内容。 |
| 项目特色内容外置 | 项目特色内容不能写入 agent 角色定义，应由目标项目本地 `AGENTS.md`、`harness/project-map/`、`harness/rules/` 或配置文件承载。 | 部署后的目标项目中，项目名称、业务领域、技术栈、测试命令、目录结构和编码规则细节可在目标项目本地上下文中表达；agent 通过读取这些本地上下文获得项目特色信息。 |
| 目标项目本地上下文优先 | 部署后的 agent 必须只以目标项目本地上下文为准，不能依赖源项目上下文。目标项目本地上下文缺失或信息不足时，应提问或标记风险。 | agent 定义和 workflow 说明要求读取目标项目本地上下文；部署后的执行过程不要求回读源项目 `AGENTS.md`、project-map、rules、OpenSpec 历史或反馈日志。 |
| 最小上下文骨架部署 | `init_project.py` 部署时必须生成目标项目本地最小上下文骨架，并填入可确定信息；无法可靠判断的信息标记为待确认或风险。 | 初始化后的目标项目包含供 agent 使用的最小上下文入口，例如 `AGENTS.md`、`harness/project-map/overview.md`、`harness/rules/*.md` 或等效配置；不确定内容不会被伪装成已确认事实。 |
| 初始化范围控制 | 本次只要求初始化阶段生成最小上下文骨架，不要求自动完整改写所有 `project-map` 和 `rules` 内容。 | 初始化产物可以包含待确认项、风险提示或最小占位内容；验收不要求 `init_project.py` 自动准确生成完整业务规则、完整目录职责或完整编码规则细节。 |
| 源项目上下文残留检查 | 部署后的 agent 定义和 workflow 文件需要检查源项目上下文残留。 | 部署产物中的 agent 定义和 workflow 文件不出现当前仓库绝对路径、`AI Project Notebook` 名称、当前项目历史说明或当前项目专属命令。 |
| 真实项目 full-cycle 验收 | 使用一个具备真实技术栈和测试命令的示例项目验证部署后完整 full-cycle 能跑通；技术栈不在 PM 需求中固定。 | 示例项目经 `init_project.py` 部署后，可以使用小而真实的任务完成一次 full-cycle；必须产生 PM spec、Planner plan、Explorer notes、Generator 修改、Reviewer review、Tester 验证结果。 |

### Out of Scope

- 不处理 `harness_maintainer` 的通用性。
- 不清理历史归档文件。
- 不要求支持多个 runtime 策略。
- 不规定示例项目具体技术栈。
- 不要求初始化阶段准确识别或完整生成所有业务规则、目录职责和编码规则细节。
- 不在本 PM spec 中定义具体实现方案、文件改动计划或测试实现细节。

## 4. Risks and Open Questions

| Risk / Open Question | Notes |
| ---- | ---- |
| 最小上下文骨架的具体文件清单 | 已确认需要最小上下文骨架，但具体包含哪些文件、哪些字段和哪些待确认标记，需要实现阶段细化。 |
| 目标项目识别不准 | 目标项目技术栈、测试命令或业务领域识别不准时，可能误导后续 agent；MVP 要求用待确认项或风险提示避免把不确定内容当事实。 |
| full-cycle 验收方式 | 已确认必须让每个阶段产生有效产物，但自动验收方式、示例任务选择和产物检查口径需要实现阶段细化。 |
| 项目特色与通用流程的边界 | 已确认项目特色不能进入 agent 角色定义；实现阶段需要逐项判断现有文本属于跨项目流程规则，还是属于当前项目特色。 |
