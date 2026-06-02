# Error Log

### 2026-06-02 - full-cycle Planner 阶段误用主线程 fallback

- **错误现象**: 在 `workflow-full-cycle reduce-system-load` 中，PM 阶段完成后，Planner 阶段没有先通过子 agent 执行，而是由主线程按 `.codex/agents/planner.toml` 直接 fallback 扮演 Planner 并写入 `openspec/changes/reduce-system-load/plan.md`。
- **触发条件**: 当前 Codex 工具面没有暴露项目自定义 `planner` agent 类型，编排器将“项目 custom-agent 不可直接调用”误判为“可以主线程扮演 Planner”。
- **根因**: workflow 规则只要求 custom-agent 不可用时 fallback，但没有明确区分“项目自定义 agent 类型不可用”和“所有子 agent 工具不可用”。结果跳过了可用的通用 `worker` 子 agent + Planner TOML bounded handoff。
- **解决方案**: 已重新以子 agent 执行 Planner 阶段，并补强 `harness/rules/workflow-rules.md`、`source-command-workflow-full-cycle` skill 和回归测试：PM 之外的阶段只要有 agent 工具可用，就必须先委派给子 agent；只有 agent 工具不可用、子 agent 创建失败或用户明确要求主线程执行时，才能主线程 fallback，并记录限制。
- **关联规则**: `harness/rules/workflow-rules.md` Codex custom-agent 工作流编排第 4、5、7、13 条。

### 2026-05-29: generic-agent-deployment Generator 复用受 agent thread limit 阻塞

- **错误现象**: 尝试恢复上一轮 Generator 子智能体 `019e71e5-e42e-7ff2-9368-741a2cc87038` 时，工具返回 `agent thread limit reached`。
- **触发条件**: Tester 阶段返回阻塞后，按用户要求复用上一轮同职能 Generator 执行修复回路。
- **根因**: 当前 Codex 多智能体工具面的线程数量限制阻止恢复更多 agent。
- **解决方案**: 不新建同职能智能体；在主线程按 Generator 修复阶段完成阻塞修复，并在测试报告中记录该工具限制。后续如需严格 agent 执行，应先关闭不再需要的 agent 或在新的可用会话中恢复。

### 2026-05-29 - generic-agent-deployment Tester 阶段阻塞

- **Phenomenon**: `python -m pytest tests/test_codex_agents.py tests/test_init_project.py tests/test_harness_deploy.py -q` 失败 3 项；`python -m pytest tests/ -q` 失败 4 项。
- **Trigger**: Tester 阶段执行 TST-1 至 TST-4 回归验证与全量测试。
- **Root Cause**: `.codex/agents/explorer.toml` 和 `.codex/commands/pm/discuss.md` 缺少 `harness/rules` 本地上下文边界提示；`init_project.py` 生成的 `harness/config/project.yaml` 注释仍包含 `{{...}}` 占位符文本；全量测试中 `tests/test_project_yaml.py` 仍断言旧的固定 `test_command` 行为。
- **Resolution**: 已在 `openspec/changes/generic-agent-deployment/test-report.md` 标记为阻塞并保留失败测试证据；Tester 未修改 app/source 实现。
- **Related Rules**: `harness/rules/workflow-rules.md` 第 7、8、10、14 条；`harness/rules/coding-rules.md` 第 11 条。

### 2026-05-29 - generic-agent-deployment 初始化模板回归

- **Phenomenon**: `python -m pytest tests/test_init_project.py -q` 中 `test_init_command_map_no_check_structure` 失败，初始化后的 `command-map.md` 包含 `check_structure.py`。
- **Trigger**: 实现 IMP-3 时为最小上下文骨架补充 Harness 命令说明后运行初始化测试。
- **Root Cause**: 既有回归测试要求目标项目初始化后的 command map 不把结构检查脚本登记为目标项目命令。
- **Resolution**: 已从 `make_template_command_map()` 的初始化命令表移除 `check_structure.py` 条目，保留目标项目命令待确认策略。
- **关联规则**: `harness/rules/workflow-rules.md` 第 10 条。

### 2026-05-29 - 全量 pytest 暴露 help.py 版本测试断言过期

- **Phenomenon**: `python -m pytest tests/ -q` 运行 507 个测试通过后，`tests/test_help.py::test_help_reads_version_from_project_yaml` 失败，断言仍要求输出包含旧版本 `0.9`。
- **Trigger**: Codex 迁移体检时执行全量测试。
- **Root Cause**: 项目版本已在 `harness/config/project.yaml` 更新为 `1.0`，测试注释和断言仍保留 v0.9 通用化阶段的固定字符串。
- **Resolution**: 将测试改为读取 `project.yaml` 中的实际版本值，避免后续版本升级再次造成断言失真。
- **关联规则**: `harness/rules/coding-rules.md` 第 11 条，`harness/rules/workflow-rules.md` 第 10 条。

### 2026-05-28 - Codex custom agents not hot-loaded in active session

- **Phenomenon**: `spawn_agent` with `agent_type="planner"` returned `unknown agent_type 'planner'` after `.codex/agents/planner.toml` was created.
- **Trigger**: Smoke testing project-level Codex custom agents in the same already-open Codex session where the files were added.
- **Root Cause**: The active tool surface still exposed only the built-in agent roles (`default`, `explorer`, `worker`), so project custom agents were not hot-loaded into the current session.
- **Resolution**: Registered project custom agents under `.codex/agents/*.toml`, added tests and deployment support, and documented that an already-open Codex session should be restarted or refreshed before using newly added project custom agents.
- **Status**: Framework files verified; runtime invocation needs a refreshed Codex session.

记录开发和使用过程中遇到的错误，供后续分析和规则改进。

## 格式

```

### 2026-05-29 - full-cycle PM 阶段越界先写 spec

- **Phenomenon**: 在用户要求使用 `full-cycle` 工作流实现“项目个性化分析和个性化部署”后，未先完成 PM 讨论与用户确认，直接创建了 `openspec/specs/personalized-analysis-deployment.md`。
- **Trigger**: 将“进入 full-cycle”误执行为“先产出 spec”，没有严格遵守 PM 阶段需要先讨论再落文档的规则。
- **Root Cause**: 编排时把 workflow skill 的执行步骤放在了 PM 确认之前，错误地把“spec 路径已知”当成了“可以直接写 spec”。
- **Resolution**: 已删除未确认的 spec 文件，回退到需求讨论阶段；后续只有在用户明确确认后才写入 spec。
- **Related Rules**: `harness/rules/workflow-rules.md` 第 7、8 条
### YYYY-MM-DD HH:MM — 错误简述

- **现象**: 发生了什么
- **触发**: 执行了什么操作
- **根因**: 为什么会发生（如果已知）
- **解决**: 如何修复的
- **关联规则**: 涉及 `harness/rules/` 下哪条规则
```

## 记录

### 2026-05-22 — v0.1.5 digest BioTec 实测：全量文件导致 LLM 架构分析严重失焦

- **现象**: digest 全量文件收集后，`architecture.md` 只分析了 `back/python/paper_agent/` 一个 CLI 脚本的 argparse 参数，完全忽略了 NestJS 后端（`back/src/` 十几模块）、React 前端（`front/`）、Worker 集群（AlphaFold/AutoDock/PyRosetta 等 10+ 个计算 worker）。而 v0.4 引导文件模式产出的 `project-overview.md` 正确识别了 10 个业务板块、技术栈、板块间关系。
- **触发**: `python harness/scripts/analyze_project.py "C:\Users\21093\Desktop\BioTec" --digest --quiet`
- **根因**: 
  1. 全量代码 dump 给 LLM 后，`paper_agent/main.py` 的巨大 argparse（20+ 参数）吸引了 LLM 全部注意力，被误判为"主入口"
  2. Architecture Prompt 没有"先全局扫描再深入"的两阶段设计——LLM 应该先列出所有顶级目录和模块角色，再选择关键模块深入
  3. digest 的全量文件淹没了 README.md、docker-compose.yml、package.json 等天然承载高层视角的引导文件——这些文件在 v0.4 中正是正确识别业务板块的关键信号
  4. `node_modules` 虽然被 digest 默认忽略，但 `back/dist/` 编译产物仍然混入，增加了噪声
- **解决**: 待修复。改进方向：(a) Architecture Prompt 增加"阶段一：全局组件识别"；(b) 两轮 LLM 调用——第一轮识别所有模块，第二轮深入分析；(c) digest 输出中保留引导文件的优先位置（放在 prompt 最前面）
- **关联规则**: `harness/rules/coding-rules.md` — LLM Prompt 设计缺少"全局→局部"的渐进式分析约束
- **严重程度**: **重大** — digest 集成核心价值（"帮助用户全面了解新项目"）未达成，全量数据反而比引导文件摘要效果更差

### 2026-05-21 — v0.3.2 BioTec --llm 实测：data-flow LLM 超时 + 多源码根串扰 + 模块粒度过粗

- **现象**: 
  1. data-flow 的 LLM 调用超时（Read operation timed out），降级为入口函数列表而非 LLM 推断的调用链
  2. `front` 源码根下面出现了 `back` 模块，`back` 源码根下面有 `front` 模块——多源码根模块划分互相串扰
  3. `back/python` 整个被当做一个模块，`paper_agent/` 下面的 8 个子模块（adapters/orchestrator/models...）没拆出来
  4. directory-map 仍有 Notebook 部署的 `app/analyzer/` 残留
- **触发**: `python harness/scripts/analyze_project.py "C:\Users\21093\Desktop\BioTec" --llm --depth 3`
- **根因**: 
  1. `_call_llm()` 硬编码 10 秒超时，data-flow 的 prompt 包含完整模块依赖 JSON + 12 个入口函数，DeepSeek 处理超时
  2. `detect_source_roots()` 将 `back/` 和 `front/` 都识别为源码根，但 `back/` 下也有 `front/` 子目录、`front/` 下也有 `back/` 子目录，模块分组时交叉污染
  3. 源码根检测只找到顶层 `back/`，没有进一步发现 `back/python/paper_agent/` 是更精准的 Python 源码根
  4. EXCLUDE_DIRS 缺少 `app/`，init_project 部署的 harness 被扫入
- **解决**: 已临时修复 data-flow 超时（分批 + 30 秒超时）；多源码根串扰、模块粒度过粗、目录残留待系统性修复
- **关联规则**: `harness/rules/coding-rules.md` — LLM 调用未考虑超时差异化；Spec 未定义多源码根去重/父子过滤逻辑

### 2026-05-21 — v0.3.1 --llm 实测：LLM 只增强了 overview 一句话，模块描述和数据流完全未走 LLM

### 2026-05-21 — v0.3.1 --llm 实测：LLM 只增强了 overview 一句话，模块描述和数据流完全未走 LLM

- **现象**: 对 BioTec 运行 `analyze_project.py --llm --depth 3`，module-map 中两个模块描述为"包含 576 个文件的 back 模块"（模板）、data-flow 显示"LLM 未启用"、技术栈仍为"通用"
- **触发**: `python harness/scripts/analyze_project.py "C:\Users\21093\Desktop\BioTec" --llm --depth 3`
- **根因**: 三个独立问题：
  1. `analyze_project.py` 第 163-184 行 LLM 调用只增强 `overview_result["description"]`（一句话概述），从未调用 LLM 增强模块描述或数据流
  2. `_infer_module_description()` 是 map_writer 的纯模板函数，不调用 LLM
  3. `generate_data_flow()` 在无 LLM 数据流参数时输出"LLM 未启用"模板，但 analyze_project.py 从未生成 LLM 数据流
  4. `detect_source_root()` 返回了项目根目录而非 `back/python/paper_agent/`，模块只有 back/front 两个
  5. `analyze_overview()` 的技术栈检测只搜根目录，没搜到深层目录里的 pyproject.toml 和 tsconfig.json
- **解决**: v0.3.2 已修复 — analyze_project.py 重构编排流程，新增 enhance_module_descriptions_batch()、enhance_data_flow_llm()、enhance_tech_stack_llm() 三个 LLM 增强函数
- **关联规则**: Spec 明确要求 LLM 增强模块描述和数据流，Generator 只实现了一部分
- **状态**: 已修复

### 2026-05-21 — v0.3 BioTec 输出：directory-map 在深度折叠下仍然包含自身 harness 目录

- **现象**: directory-map 在深度折叠后仍包含 `app/analyzer/` 等 harness 自身目录
- **触发**: init_project.py 部署后 directory-map 扫描到 harness 自身
- **根因**: EXCLUDE_DIRS 缺少 `harness`
- **解决**: 已修复 — v0.3 审查反馈修复中 scanner.py EXCLUDE_DIRS 增加 `harness`
- **关联规则**: `harness/rules/coding-rules.md`
- **状态**: 已修复

### 2026-05-20 16:22 — check_structure.py 用 Notebook 自身结构标准检查目标项目

- **现象**: 对 BioTec（NestJS+React 项目）运行 `check_structure.py`，报告 13 项缺失（`app/`、`data/`、`tests/`、`openspec/`、`.claude/agents/`、`CLAUDE.md` 等），必然 FAIL
- **触发**: `python harness/scripts/check_structure.py` 在目标项目 BioTec 下执行
- **根因**: `check_structure.py` 的检查清单硬编码了 AI_Project_Notebook 自身结构。它检查的是"运行它的项目有没有长成 Notebook 的样子"，而不是检查 harness 骨架自身是否完整
- **解决**: 已修复 — `check_structure.py` 的 REQUIRED_DIRS 移除了 `.claude/`、`.claude/agents/`、`.claude/commands/`、`.claude/skills/`，只检查 harness 骨架完整性
- **关联规则**: `harness/rules/workflow-rules.md` 第 7 条
- **状态**: 已修复

---

> 每当遇到错误，在此文件顶部（标题下方）添加一条记录。

---

### 2026-05-25T07:25:58.407383+00:00 — [sandbox_verify_failed] worktree 验证失败 (1 项)

```json
{
  "failures": [
    "pytest 异常: Command '['C:\\\\Python314\\\\python.exe', '-m', 'pytest', 'tests/', '-v']' timed out after 120 seconds"
  ]
}
```

---

### 2026-05-25T07:28:42.157415+00:00 — [sandbox_verify_failed] worktree 验证失败 (1 项)

```json
{
  "failures": [
    "pytest 异常: Command '['C:\\\\Python314\\\\python.exe', '-m', 'pytest', 'tests/', '-v']' timed out after 120 seconds"
  ]
}
```
