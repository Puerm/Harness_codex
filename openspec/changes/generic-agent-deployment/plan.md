# generic-agent-deployment 实现计划

## 1. Change Scope

### 需要新增的文件

- `C:\Users\21093\Desktop\Harness_codex\openspec\changes\generic-agent-deployment\plan.md`
  - 本计划文件，作为 Explorer、Generator、Reviewer、Tester 的交接依据。

### 需要修改的文件

- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\pm.toml`
  - 按 spec 第 3 节“Full-cycle agent 角色定义通用化”“目标项目本地上下文优先”清理项目专属假设，只保留 PM 的跨项目职责、输入输出、安全边界、本地上下文读取规则和不确定项处理规则。
- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\planner.toml`
  - 按 spec 第 3 节移除对当前项目固定路径、固定测试命令或历史流程的依赖；保留读取目标项目本地 `AGENTS.md`、`harness/project-map/`、`harness/rules/` 的计划规则。
- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\explorer.toml`
  - 按 spec 第 3 节强化 Explorer 只基于目标项目本地上下文侦察，缺失上下文时输出阻塞/风险，而不是回读源项目资料。
- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\generator.toml`
  - 按 spec 第 3 节保留 Generator 的实现边界和验证职责，去除当前仓库技术栈、测试命令、目录结构等固定假设。
- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\reviewer.toml`
  - 按 spec 第 3 节保留三类问题分类和审查职责，明确审查依据来自目标项目本地 spec、plan、规则和实际 diff。
- `C:\Users\21093\Desktop\Harness_codex\.codex\agents\tester.toml`
  - 按 spec 第 3 节保留 Tester 写测试和验证职责，测试命令必须来自目标项目配置或本地规则，不能硬编码源项目命令。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\pm\discuss.md`
  - 按 spec 第 3 节“源项目上下文残留检查”更新命令镜像说明，要求 PM 读取目标项目本地上下文，不引用源项目历史。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\full-cycle.md`
  - 按 spec 第 3 节“真实项目 full-cycle 验收”补充编排器传参和本地上下文边界，确保部署后的 full-cycle 不需要源项目文件。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\implement.md`
  - 同步本地上下文优先和禁止源项目回读的工作流入口约束。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\quick-fix.md`
  - 同步本地上下文优先和缺失上下文时标记风险/阻塞的规则。
- `C:\Users\21093\Desktop\Harness_codex\.codex\commands\workflow\review-fix.md`
  - 同步 review-fix 各阶段只读取目标项目本地产物的规则。
- `C:\Users\21093\Desktop\Harness_codex\harness\workflow\full-cycle.md`
  - 按 spec 第 3 节补充 canonical workflow 的输入输出边界和本地上下文约束，供部署后的命令镜像保持一致。
- `C:\Users\21093\Desktop\Harness_codex\harness\workflow\implement.md`
  - 同步 implement 工作流的目标项目上下文边界。
- `C:\Users\21093\Desktop\Harness_codex\harness\workflow\quick-fix.md`
  - 同步 quick-fix 工作流的目标项目上下文边界。
- `C:\Users\21093\Desktop\Harness_codex\harness\workflow\review-fix.md`
  - 同步 review-fix 工作流的目标项目上下文边界。
- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\init_project.py`
  - 按 spec 第 3 节“最小上下文骨架部署”生成目标项目本地 `AGENTS.md`、最小 `harness/project-map/*.md`、`harness/rules/*.md` 中可确定信息和待确认/风险标记；避免把源项目名称、历史、命令写入目标项目。
- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\check_structure.py`
  - 若将 `AGENTS.md` 作为部署后最小上下文入口，则把目标项目应具备的入口文件纳入结构检查；检查规则需兼容当前仓库和初始化后的目标项目。
- `C:\Users\21093\Desktop\Harness_codex\harness\scripts\harness_deploy.py`
  - 检查并调整 deploy 适配建议来源，避免把当前仓库项目定位、历史或专属命令写入部署产物；保留用户确认流程。
- `C:\Users\21093\Desktop\Harness_codex\tests\test_codex_agents.py`
  - 增加 agent/command/workflow 文本扫描回归测试，覆盖六个 full-cycle agent 的通用化、本地上下文优先和源项目残留禁止项。
- `C:\Users\21093\Desktop\Harness_codex\tests\test_init_project.py`
  - 增加初始化后最小上下文骨架测试，覆盖 `AGENTS.md`、project-map、rules、project.yaml、`.codex`、`.agents/skills` 的部署内容和占位符/源项目残留检查。
- `C:\Users\21093\Desktop\Harness_codex\tests\test_harness_deploy.py`
  - 增加或调整 harness deploy 适配建议测试，确保生成的 `AGENTS.md` 和可适配内容使用目标项目信息，不泄漏源项目上下文。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\module-map.md`
  - 如果 `init_project.py`、`check_structure.py` 或 `harness_deploy.py` 职责变化，更新对应模块描述和主要函数说明。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\data-flow.md`
  - 更新 `init_project.py` 和 harness-deploy 数据流，记录最小上下文骨架生成、待确认/风险标记和源项目残留检查。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\directory-map.md`
  - 如果新增固定目录或部署入口文件要求，更新目录职责说明。
- `C:\Users\21093\Desktop\Harness_codex\harness\project-map\change-map.md`
  - Generator/Tester 完成各自阶段后记录实际变更摘要和验证结果。

## 2. Task List

### IMP-1：通用化六个 full-cycle agent 契约

- 涉及文件：`.codex/agents/pm.toml`、`.codex/agents/planner.toml`、`.codex/agents/explorer.toml`、`.codex/agents/generator.toml`、`.codex/agents/reviewer.toml`、`.codex/agents/tester.toml`
- 依据：spec 第 2 节版本目标；spec 第 3 节“Full-cycle agent 角色定义通用化”“项目特色内容外置”“目标项目本地上下文优先”。
- 实施要点：
  - 保留每个 agent 的跨项目职责、流程角色、输入输出格式、语言策略、路由标记、安全边界。
  - 明确 agent 启动时读取目标项目本地 `AGENTS.md`、`harness/project-map/`、`harness/rules/` 或等效配置。
  - 删除或改写项目名称、业务领域、技术栈、测试命令、目录结构、编码细则、当前仓库历史等源项目专属内容。
  - 缺失本地上下文时，PM/Planner 标为未决或风险，Explorer/Tester 输出阻塞，Generator/Reviewer 不自行猜测。
- 完成标准：六个 agent TOML 可解析；保留既有 routing markers；扫描不到 `AI Project Notebook`、`Harness_codex`、当前仓库绝对路径、`.claude/`、固定 `python -m pytest tests/ -v` 作为 agent 默认要求。
- 验证命令：`python -m pytest tests/test_codex_agents.py -q`

### IMP-2：同步 Codex 命令镜像和 canonical workflow 的上下文边界

- 涉及文件：`.codex/commands/pm/discuss.md`、`.codex/commands/workflow/full-cycle.md`、`.codex/commands/workflow/implement.md`、`.codex/commands/workflow/quick-fix.md`、`.codex/commands/workflow/review-fix.md`、`harness/workflow/full-cycle.md`、`harness/workflow/implement.md`、`harness/workflow/quick-fix.md`、`harness/workflow/review-fix.md`
- 依据：spec 第 3 节“目标项目本地上下文优先”“源项目上下文残留检查”“真实项目 full-cycle 验收”。
- 实施要点：
  - 命令和 workflow 只负责传递目标项目路径、topic、输入产物、输出产物和阶段摘要。
  - 明确编排器不得要求子 agent 回读源项目 `AGENTS.md`、源项目 `project-map`、源项目规则、历史 OpenSpec 或反馈日志。
  - 对上下文缺失的场景补充统一处理：提问、待确认、风险或阻塞，而不是填入源项目假设。
- 完成标准：命令镜像和 workflow 文档中 `.codex/agents/` 引用仍有效；无源项目名称/绝对路径/历史说明残留；full-cycle 阶段仍能产出 PM spec、Planner plan、Explorer notes、Generator 修改、Reviewer review、Tester report。
- 验证命令：`python -m pytest tests/test_codex_agents.py -q`

### IMP-3：增强 `init_project.py` 的最小上下文骨架部署

- 涉及文件：`harness/scripts/init_project.py`
- 依据：spec 第 3 节“最小上下文骨架部署”“初始化范围控制”。
- 实施要点：
  - 初始化目标项目时生成或保留目标项目本地 `AGENTS.md` 入口；若目标已有 `AGENTS.md`，不得无提示覆盖，可追加最小 harness 指引或写入待确认说明。
  - 继续生成 `harness/config/project.yaml`，并把静态检测可确定的 `project_name`、语言、包管理器、测试框架、测试命令写入；不确定字段标记为待确认或风险。
  - 生成最小 `harness/project-map/overview.md`、`directory-map.md`、`module-map.md`、`command-map.md`、`data-flow.md`、`change-map.md`，内容只表达目标项目可确定信息和待确认项。
  - 生成或模板填充 `harness/rules/coding-rules.md`、`workflow-rules.md`、`data-safety-rules.md`，避免硬编码源项目测试命令或当前仓库细则。
  - 部署 `.codex/agents`、`.codex/commands`、`.codex/config.toml`、`.agents/skills` 后执行模板填充，并扫描残留 `{{...}}` 占位符和源项目残留。
- 完成标准：对空目录、Python 示例项目、Node 示例项目运行初始化均能得到本地上下文入口；不会创建 `.claude`；部署产物不包含源项目名称、当前仓库绝对路径或当前项目历史说明。
- 验证命令：`python -m pytest tests/test_init_project.py -q`

### IMP-4：调整结构检查和 deploy 适配边界

- 涉及文件：`harness/scripts/check_structure.py`、`harness/scripts/harness_deploy.py`
- 依据：spec 第 3 节“项目特色内容外置”“源项目上下文残留检查”。
- 实施要点：
  - 若 `AGENTS.md` 被定义为最小上下文入口，则结构检查覆盖该文件，同时保持当前仓库和初始化目标项目都能通过。
  - `harness_deploy.py` 的适配建议只能读取目标项目检测结果、目标项目引导文件和用户确认信息；禁止把源项目 `overview.md`、历史 change-map 或专属命令作为默认事实写入目标项目。
  - deploy 生成的 `AGENTS.md`、rules、workflow、agent 可适配内容必须明确区分“已检测事实”和“待确认/风险”。
- 完成标准：初始化目标项目后运行其 `harness/scripts/check_structure.py` 通过；deploy 相关测试证明源项目残留不会进入目标项目建议内容。
- 验证命令：`python -m pytest tests/test_init_project.py tests/test_harness_deploy.py -q`

### IMP-5：同步项目地图和变更记录

- 涉及文件：`harness/project-map/module-map.md`、`harness/project-map/data-flow.md`、`harness/project-map/directory-map.md`、`harness/project-map/change-map.md`
- 依据：`harness/rules/coding-rules.md` 第 1、2、6、7 条；`harness/rules/workflow-rules.md` 第 6、14 条。
- 实施要点：
  - 更新 `init_project.py`、`check_structure.py`、`harness_deploy.py` 的职责描述和数据流。
  - 如果新增或重定义部署入口文件，更新 directory-map。
  - 在 change-map 中记录 Generator 实际完成的文件范围和验证结果。
- 完成标准：项目地图与实际实现一致；无新增模块漏登记；变更摘要包含验证命令。
- 验证命令：`python harness/scripts/check_structure.py`

### TST-1：增加 agent/command/workflow 通用化回归测试

- 涉及文件：`tests/test_codex_agents.py`
- 依据：spec 第 3 节“Full-cycle agent 角色定义通用化”“源项目上下文残留检查”。
- 测试要点：
  - 六个 full-cycle agent TOML 均包含本地上下文优先规则。
  - 六个 agent 均不包含项目名称、当前仓库绝对路径、当前项目历史说明、`.claude/` 或固定源项目测试命令。
  - routing markers、中文输出策略、模型配置、Generator 不改 `tests/` 等既有约束不回退。
  - 命令镜像和 canonical workflow 不含源项目回读要求。
- 完成标准：新增断言失败时能定位具体文件和残留 token；既有测试仍通过。
- 验证命令：`python -m pytest tests/test_codex_agents.py -q`

### TST-2：增加 `init_project.py` 最小上下文骨架测试

- 涉及文件：`tests/test_init_project.py`
- 依据：spec 第 3 节“最小上下文骨架部署”“初始化范围控制”“目标项目本地上下文优先”。
- 测试要点：
  - 使用临时 Python 示例项目和 Node 示例项目运行初始化，确认 `AGENTS.md`、`harness/project-map/`、`harness/rules/`、`harness/config/project.yaml`、`.codex/`、`.agents/skills/` 均存在。
  - 检查可确定信息被写入目标项目本地文件；无法确认的信息出现“待确认”或“风险”标记。
  - 检查部署文件没有 `AI Project Notebook`、`Harness_codex`、当前仓库绝对路径、`.claude`、未填充 `{{...}}`。
  - 若目标已有 `AGENTS.md`，验证初始化不会破坏原内容。
- 完成标准：初始化后的目标项目可独立通过结构检查；测试覆盖空项目和真实技术栈项目两类输入。
- 验证命令：`python -m pytest tests/test_init_project.py -q`

### TST-3：增加 deploy 源项目残留和待确认标记测试

- 涉及文件：`tests/test_harness_deploy.py`
- 依据：spec 第 3 节“项目特色内容外置”“源项目上下文残留检查”。
- 测试要点：
  - 模拟目标项目检测结果不完整时，deploy 建议应输出待确认/风险，而不是编造技术栈或测试命令。
  - 生成的 `AGENTS.md` 和可适配内容不包含源项目名称、当前仓库绝对路径、当前项目历史说明。
  - 已确认的目标项目字段能进入目标本地配置和规则。
- 完成标准：覆盖静态降级路径和 LLM 不可用路径；失败信息能说明泄漏来源。
- 验证命令：`python -m pytest tests/test_harness_deploy.py -q`

### TST-4：执行结构和相关测试套件验证

- 涉及文件：无新增测试文件；执行现有验证。
- 依据：`harness/rules/coding-rules.md` 第 8、11 条；`harness/rules/workflow-rules.md` 第 7、8、9 条。
- 测试要点：
  - 运行结构检查确认新增入口和部署骨架没有破坏必需文件。
  - 运行相关测试套件确认 agent、init、deploy 变更互相兼容。
- 完成标准：结构检查通过；相关测试全部通过。
- 验证命令：`python harness/scripts/check_structure.py; python -m pytest tests/test_codex_agents.py tests/test_init_project.py tests/test_harness_deploy.py -q`

### TST-5：真实示例项目 full-cycle 验收记录

- 涉及文件：`openspec/changes/generic-agent-deployment/test-report.md`
- 依据：spec 第 3 节“真实项目 full-cycle 验收”。
- 测试要点：
  - Tester 准备一个小而真实的临时示例项目，例如带真实测试命令的 Python CLI 或 Node CLI 项目；技术栈不写死在 PM 需求中。
  - 对示例项目运行 `init_project.py`，确认部署产物可作为目标项目本地上下文。
  - 以一个小任务走完整 full-cycle，并在报告中记录 PM spec、Planner plan、Explorer notes、Generator 修改、Reviewer review、Tester 验证结果的产物路径。
  - 如果当前环境无法实际 spawn Codex custom agents，报告中必须标记阻塞原因和已完成的替代验证，不得伪造 full-cycle 通过。
- 完成标准：`test-report.md` 清楚列出每个阶段产物；通过时说明实际验证命令，阻塞时说明阻塞点和下一步。
- 验证命令：`python harness/scripts/check_structure.py`

## 3. Dependencies

- `IMP-1` 可先执行，是后续命令和工作流文本的基础。
- `IMP-2` 依赖 `IMP-1` 的术语和边界稳定后再同步，避免 agent 和 workflow 说法不一致。
- `IMP-3` 可与 `IMP-1` 并行启动，但最终模板填充和残留扫描需要以 `IMP-1`、`IMP-2` 的文本为准。
- `IMP-4` 依赖 `IMP-3` 确认最小上下文骨架文件清单后执行。
- `IMP-5` 应在实现收尾时执行，记录最终实际变更，不提前写死。
- `TST-1` 可与 `IMP-1` 并行设计，最终在 `IMP-1`、`IMP-2` 完成后跑通。
- `TST-2` 依赖 `IMP-3`。
- `TST-3` 依赖 `IMP-4` 中 harness-deploy 的边界调整。
- `TST-4` 依赖所有 IMP 和 TST-1~TST-3 完成。
- `TST-5` 依赖 `IMP-1`~`IMP-4` 和基础测试通过后执行。

## 4. Risks

- agent 通用化过度可能删掉必要 workflow routing markers，导致编排器无法识别 `严重程度: 阻塞`、`结论: 阻塞`、三类 Reviewer 问题等关键标记。验证命令：`python -m pytest tests/test_codex_agents.py -q`
- `init_project.py` 生成 `AGENTS.md` 时若直接覆盖目标已有文件，会破坏目标项目本地规则。实现必须保留原文件或采用可审计的追加策略。验证命令：`python -m pytest tests/test_init_project.py -q`
- 最小上下文骨架如果把不确定内容写成事实，会误导后续 agent。实现中所有低置信度检测结果必须标记“待确认”或“风险”。验证命令：`python -m pytest tests/test_init_project.py tests/test_harness_deploy.py -q`
- `check_structure.py` 增加 `AGENTS.md` 要求时，可能影响当前仓库和初始化后的目标项目双场景。验证命令：`python harness/scripts/check_structure.py`，以及在临时初始化目标项目内运行 `python harness/scripts/check_structure.py`
- 真实 full-cycle 验收依赖当前 Codex custom-agent runtime 是否能在测试环境 spawn 子智能体。若运行环境不支持，Tester 必须在 `test-report.md` 记录为环境阻塞，不能用静态文件存在检查替代 full-cycle 通过。
- `harness/feedback/rule-evolution-proposal.md` 中存在待确认建议，尤其是 Planner 计划需引用 spec 章节、工作流规则编号、`{{test_command}}` 占位符等重复反馈。实现和测试阶段应把这些作为风险预防点，但本计划不直接修改规则演化建议文件。
- 不允许新增第三方依赖；所有扫描、模板和测试应使用标准库或项目已有工具。验证命令：`python -m pytest tests/test_codex_agents.py tests/test_init_project.py tests/test_harness_deploy.py -q`
