## 侦察报告

严重程度: 无阻塞。本计划列出的实现文件、测试文件、项目地图、OpenSpec spec、workflow/command/agent 契约文件均存在；核心函数和脚本入口也存在。当前差异主要是计划要清理或增强的既有行为，不构成 Generator 开工阻塞。

### 计划假设 vs 实际情况

| 文件 | 计划假设 | 实际情况 | 风险 | 阻塞? |
| ---- | ---- | ---- | ---- | ---- |
| `openspec/changes/generic-agent-deployment/plan.md` | 作为本轮交接计划文件存在 | 文件已存在且为本次输入；计划中把它列为“新增文件”，实际不应由 Generator 再创建 | 仅是范围表述不准；不影响实现 | 否 |
| `openspec/specs/generic-agent-deployment.md` | 计划引用 spec 第 2/3 节 | spec 文件存在，包含通用化目标、最小上下文骨架、源项目残留检查、真实 full-cycle 验收等验收标准 | 无 | 否 |
| `.codex/agents/pm.toml` | 需保留 PM 职责、输入输出、安全边界，移除项目专属假设 | 文件存在且 TOML 可解析；当前契约已要求中文输出、确认门禁、只记录已确认信息，未发现 `AI Project Notebook`、`Harness_codex`、固定 pytest 命令 | 可作为通用化基线，后续只需补强目标项目本地上下文优先规则 | 否 |
| `.codex/agents/planner.toml` | 需读取目标项目本地 project-map/rules，不依赖固定路径/命令/历史 | 文件存在；已读取 `overview.md`、`module-map.md`、`coding-rules.md`、`workflow-rules.md`；未见源项目名称或固定 pytest 命令 | 可按计划强化“缺本地上下文时标风险/待确认” | 否 |
| `.codex/agents/explorer.toml` | Explorer 只基于目标项目本地上下文侦察，缺上下文输出阻塞风险 | 文件存在；已要求读取 `directory-map.md` 和 `module-map.md`；输出格式含 `严重程度: 阻塞 / 无阻塞`；本次使用该契约执行 | 无 | 否 |
| `.codex/agents/generator.toml` | 保留实现边界和验证职责，移除当前仓库技术栈/测试命令/目录假设 | 文件存在；已要求读规则、按计划验证、更新 project-map；明确不改 `tests/` 除非任务重新分配 | 与计划的 IMP/TST 分工一致 | 否 |
| `.codex/agents/reviewer.toml` | 保留三类问题分类，审查依据来自目标项目 spec/plan/rules/diff | 文件存在；含 Reviewer 结论格式和三类问题约束；未发现当前项目名称硬编码 | 后续需确保审查依据文字强调目标项目本地上下文 | 否 |
| `.codex/agents/tester.toml` | 测试命令来自目标项目配置或本地规则，不硬编码源项目命令 | 文件存在；已要求非 Python 项目跟随 `harness/config/project.yaml`；输出标记含 `结论: 通过 / 阻塞` | 输出模板在当前终端有编码错显风险，但文件中实际中文 marker 可被测试扫描 | 否 |
| `.codex/commands/pm/discuss.md` | PM 命令镜像读取目标项目本地上下文，不引用源项目历史 | 文件存在；当前已读 `harness/project-map/overview.md` 和 `openspec/specs/` | 需按计划补清“只读目标项目本地上下文、不回读源项目历史”的措辞 | 否 |
| `.codex/commands/workflow/full-cycle.md` | 编排器只传目标路径、topic、输入输出产物和阶段摘要 | 文件存在；已使用 `.codex/agents/*.toml`，并说明子 agent 只接收文件路径；loop marker 存在 | 当前文件仍以本仓库 workflow 为镜像入口，需补本地上下文边界和部署后验收说明 | 否 |
| `.codex/commands/workflow/implement.md` | 同步本地上下文优先和源项目回读禁令 | 文件存在；引用 `.codex/agents/*.toml`，使用文件路径边界和 loop marker | 可直接按计划补强 wording | 否 |
| `.codex/commands/workflow/quick-fix.md` | 缺上下文时标风险/阻塞 | 文件存在；quick-fix 无 Planner，Explorer 阻塞时已要求停下报告用户 | 与计划一致，后续补足本地上下文优先即可 | 否 |
| `.codex/commands/workflow/review-fix.md` | 各阶段只读目标项目本地产物 | 文件存在；路由依据 review summary 和 class counts，调用 `.codex/agents/*.toml` | 可补充“不得读取源项目历史/反馈日志” | 否 |
| `harness/workflow/full-cycle.md` | canonical workflow 需同步输入输出边界和本地上下文约束 | 文件存在；frontmatter stages 完整，包含 planner/explorer/planner-replan/generator/reviewer/tester/generator-fix；Explorer/Tester loop marker 存在 | 正文有编码错显但逻辑可读；需同步 command mirror 的边界说明 | 否 |
| `harness/workflow/implement.md` | 同步 implement workflow 边界 | 文件存在；引用 full-cycle 回环逻辑 | 无缺失，按计划改文档即可 | 否 |
| `harness/workflow/quick-fix.md` | 同步 quick-fix 本地上下文边界 | 文件存在 | 无缺失，按计划改文档即可 | 否 |
| `harness/workflow/review-fix.md` | 同步 review-fix 本地上下文边界 | 文件存在 | 无缺失，按计划改文档即可 | 否 |
| `harness/scripts/init_project.py` | 生成/保留目标项目 `AGENTS.md`、最小 project-map/rules、`project.yaml`、`.codex`、`.agents/skills`，不把源项目残留写入目标项目 | 文件和 `init_project(target_path)` 存在；当前会复制 harness、部署 `.codex/agents`、`.codex/commands`、`.codex/config.toml`、`.agents/skills`，生成 `project.yaml` 和 project-map 模板；当前未生成目标根 `AGENTS.md` | 这是 IMP-3 的核心改动点；函数入口和依赖都存在 | 否 |
| `harness/scripts/init_project.py` | 测试命令不能硬编码源项目命令 | 当前 `TEST_PATTERNS` 和 `DEFAULT_TEST_COMMANDS` 对 Python 使用 `python -m pytest tests/ -v`；计划明确要求移除固定源项目命令作为 agent 默认要求 | 需要区分“检测到 pytest 后的建议命令”和“源项目默认事实”；实现时低置信内容应标为待确认/风险 | 否 |
| `harness/scripts/check_structure.py` | 若 `AGENTS.md` 成为最小上下文入口，则纳入结构检查，并兼容当前仓库和初始化目标项目 | 文件存在；`check_structure()`、`REQUIRED_DIRS`、`REQUIRED_FILES` 存在；当前未要求根 `AGENTS.md`，但当前仓库根目录已有 `AGENTS.md` | 修改后要验证当前仓库和临时初始化项目双场景 | 否 |
| `harness/scripts/harness_deploy.py` | deploy 适配建议只来自目标项目检测结果、引导文件和用户确认；生成 `AGENTS.md`，区分检测事实与待确认/风险 | 文件存在；`_detect_project_features()`、`_generate_adapted_agents_md()`、`_collect_adaptable_files()`、`generate_adaptations()` 存在；当前 `_generate_adapted_agents_md()` 会生成固定工作原则和 project-map/rules 入口 | 当前仍有 Python pytest 默认命令和静态框架名推断；需按计划降级为待确认/风险，而不是事实 | 否 |
| `tests/test_codex_agents.py` | 增加 agent/command/workflow 文本扫描回归测试 | 文件存在；已有 TOML 注册、runtime model、中文输出、routing marker、Codex command mirror、legacy runtime token 扫描等测试 | 可扩展当前测试；注意现有断言包含中文 marker，保持编码正确 | 否 |
| `tests/test_init_project.py` | 增加初始化后最小上下文骨架测试，覆盖 `AGENTS.md`、project-map、rules、project.yaml、`.codex`、`.agents/skills` | 文件存在；已有 init 基础、directory-map、Codex agents/commands/skills、project.yaml、目标 check_structure、无 `.claude`、模板填充测试；当前未覆盖根 `AGENTS.md` | 可直接补测；若实现保留已有 `AGENTS.md`，需新增“不破坏原内容”场景 | 否 |
| `tests/test_harness_deploy.py` | 增加 deploy 源项目残留和待确认标记测试 | 文件存在；已有 help、检测字段、`AGENTS.md` 生成、Codex adaptation source、LLM 异常降级测试 | 可扩展当前测试；现有 fixture 中出现 `.claude` 是为了验证不收集 legacy source，不是 active runtime 要求 | 否 |
| `openspec/changes/generic-agent-deployment/test-report.md` | TST-5 输出真实示例项目 full-cycle 验收记录 | 目标输出文件当前不存在，目标目录存在 | 需由 Tester 创建；真实 custom-agent runtime 是否可 spawn 可能受当前 Codex 会话能力限制 | 否 |
| `harness/project-map/module-map.md` | 若脚本职责变化则更新模块说明和主要函数 | 文件存在；已登记 `check_structure.py`、`init_project.py`、`harness_deploy.py`，但当前说明未包含本轮“最小上下文骨架/源项目残留检查”的新职责 | IMP-5 文档同步即可 | 否 |
| `harness/project-map/data-flow.md` | 更新 init/deploy 数据流 | 文件存在；已含 harness-deploy v1.0 数据流、`AGENTS.md`、`{{test_command}}` 替换流程 | 需要把低置信检测、待确认/风险标记和 init 最小上下文骨架补入 | 否 |
| `harness/project-map/directory-map.md` | 如新增固定入口文件要求则更新目录职责 | 文件存在；当前目录图已列根 `AGENTS.md`，顶部有 Codex runtime registration | 若 `AGENTS.md` 纳入结构检查，应同步说明为最小上下文入口 | 否 |
| `harness/project-map/change-map.md` | Generator/Tester 完成后记录实际变更和验证结果 | 文件存在；顶部已有 2026-05-29 多条 Codex agent/legacy 清理记录，历史 `.claude` 条目仍保留 | 本轮只应追加新变更，不应清理历史记录 | 否 |

### 阻塞问题（需 Planner 修正）

无。没有发现缺失文件、缺失核心函数、缺失测试位置、缺失依赖或无效前提会阻止 Generator 按计划开工。

### 执行前提（给 Generator）

- 计划中的所有待修改路径均存在；`init_project(target_path)`、`check_structure()`、`harness_deploy.main()` 相关脚本入口存在。
- `check_structure.py` 当前要求 `.codex/`、`.agents/skills/`、harness workflow/rules/project-map，但尚未要求根 `AGENTS.md`。
- `init_project.py` 当前会部署 `.codex` 与 `.agents/skills`，但不会生成目标根 `AGENTS.md`；这是 IMP-3 必改点。
- `init_project.py` 与 `harness_deploy.py` 当前仍把 Python 默认测试命令设为 `python -m pytest tests/ -v`；实现时要避免把它作为源项目事实写入 agent/workflow 默认契约。
- deploy 侧已有 `_generate_adapted_agents_md()` 和 `generate_adaptations()`，可在现有函数上区分“已检测事实”和“待确认/风险”。
- 测试位置真实存在：`tests/test_codex_agents.py`、`tests/test_init_project.py`、`tests/test_harness_deploy.py`。

### 可以立即开始的任务

- IMP-1、IMP-2 可直接从 agent/command/workflow 文本通用化开始。
- IMP-3 可直接修改 `init_project.py`，新增/保留目标根 `AGENTS.md` 和最小上下文骨架内容策略。
- IMP-4 可在 IMP-3 确认 `AGENTS.md` 为入口后同步 `check_structure.py` 和 `harness_deploy.py`。
- TST-1、TST-2、TST-3 可基于现有测试文件扩展，不需要新建测试目录。
- IMP-5 应在实现收尾时同步项目地图和 `change-map.md`。

### 注意事项（给 Generator）

- 不要删除 `harness/project-map/change-map.md` 中历史 `.claude` 记录；它们是历史变更记录，不是当前 runtime contract。
- `tests/test_harness_deploy.py` 中临时创建 `.claude` 的场景用于验证 legacy source 不被收集，不等价于要求部署 `.claude`。
- 修改 agent TOML 时保持 `model`、`reasoning_effort`、中文输出策略、routing markers 和 Reviewer 三类问题 marker。
- 如果新增 `AGENTS.md` 结构要求，必须验证当前仓库和 `init_project.py` 生成的临时目标项目都能通过其 `harness/scripts/check_structure.py`。
- TST-5 的“真实示例项目 full-cycle 验收”依赖当前 Codex custom-agent runtime 是否能实际 spawn 子智能体；若环境不支持，Tester 应在 `test-report.md` 标记环境阻塞并列出替代验证，不能伪造 full-cycle 通过。
