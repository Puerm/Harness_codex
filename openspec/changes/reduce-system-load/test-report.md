## 测试报告

### 结论: 通过

Generator-fix 后已重新执行 TST-3。此前阻塞用例 `tests/test_init_project.py::test_init_deployed_artifacts_do_not_leak_source_project_context` 已通过，保留能力聚焦套件通过，全量 pytest 通过。第一批减负后的测试迁移、结构检查、help/init/deploy/Codex workflow/state 回归均满足计划要求。

### 测试概况

- 新增用例: 0
- 删除废弃测试文件: 8
- 改写保留测试文件: 3
- 通过: 162
- 失败: 0
- 跳过: 0
- 警告: 1

### TST-1 删除范围

| 测试文件 | 原因 | 状态 |
| ---- | ---- | ---- |
| `tests/test_analyze_project.py` | 旧项目分析 CLI 已删除 | 已删除 |
| `tests/test_guiding_files.py` | 旧 analyzer guiding files 已删除 | 已删除 |
| `tests/test_domain_analyzer.py` | 旧 analyzer domain 模块已删除 | 已删除 |
| `tests/test_dimension_analyzer.py` | 旧 analyzer dimension 模块已删除 | 已删除 |
| `tests/test_digest_collector.py` | 旧 digest 分析链路已删除 | 已删除 |
| `tests/test_codegraph.py` | 旧 `--codegraph` 分析绑定已删除，外部 CodeGraph MCP 保留 | 已删除 |
| `tests/test_diagnose_and_fix.py` | 自我诊断脚本已删除 | 已删除 |
| `tests/test_generate_rule_evolution.py` | 规则演化脚本已删除 | 已删除 |

### TST-2 改写范围

| 文件 | 调整 |
| ---- | ---- |
| `tests/test_codex_agents.py` | 移除对 `harness.scripts.diagnose_and_fix` 的导入和旧 `_run_verification` / `_DEFAULT_CONFIG` 断言；保留 Codex agent、command、skill、handoff 边界测试，并覆盖 finish 不引用旧脚本。 |
| `tests/test_help.py` | help 断言更新为只期待保留 CLI，并明确排除 `generate_rule_evolution.py` / `diagnose_and_fix.py`。 |
| `tests/test_harness_deploy.py` | LLM 异常测试的 patch 目标从已删除的 `app.analyzer.llm_assistant` 改为 `harness.scripts.harness_deploy` 内联 helper。 |

### Generator-fix 复测

| 原阻塞用例 | 复测结果 | 说明 |
| ---- | ---- | ---- |
| `tests/test_init_project.py::test_init_deployed_artifacts_do_not_leak_source_project_context` | 通过 | `init_project.py` 已用目标项目模板覆盖复制来的 `harness/project-map/project-overview.md`，目标本地上下文不再泄漏 `AI Project Notebook` 来源事实。 |

### 失败详情

| 测试用例 | 失败类型 | 失败原因 | 期望 | 实际 |
| ---- | ---- | ---- | ---- | ---- |
| - | - | 无失败 | - | - |

### 失败分类

| 类别 | 数量 | 处理方式 |
| ---- | ---- | ---- |
| 测试自身问题 | 0 | 无需处理 |
| 代码 bug | 0 | 无需路由 |

### 覆盖情况

| 函数/模块 | 正常路径 | 边界测试 | 状态 |
| ---- | ---- | ---- | ---- |
| `harness/scripts/check_structure.py` | 结构检查通过 | 已删除文件不再被要求 | 通过 |
| `harness/scripts/help.py` | help 可运行并列出保留 CLI | 排除旧 analyzer / 自我诊断 / 规则演化命令 | 通过 |
| `harness/scripts/init_project.py` | 初始化、Codex agents/commands/skills、状态字段、结构检查 | 来源项目上下文泄漏检测 | 通过 |
| `harness/scripts/harness_deploy.py` | help、静态检测、适配生成、LLM 异常降级 | patch 目标迁移到内联 helper | 通过 |
| `.codex/agents` / `.codex/commands` / `.agents/skills` | Codex handoff 与生命周期约束 | 排除旧 finish 脚本链路 | 通过 |
| `harness/state/workflow_state.py` | 状态初始化、阶段记录、loop 判断 | feedback signal 转换 | 通过 |
| `harness/state/feedback_signal.py` | 序列化、反序列化、schema | 缺省字段和时间字段 | 通过 |
| `harness/state/feedback_engine.py` | 信号读写、去重、模式检测 | 空文件/重复记录 | 通过 |

### 回归检查

| 命令 | 结果 |
| ---- | ---- |
| `python harness/scripts/check_structure.py` | 通过，58/58 ok |
| `python -m pytest tests/test_init_project.py::test_init_deployed_artifacts_do_not_leak_source_project_context -q` | 通过，1 passed |
| `python -m pytest tests/test_help.py tests/test_init_project.py tests/test_harness_deploy.py tests/test_codex_agents.py tests/test_workflow_state.py tests/test_feedback_signal.py tests/test_feedback_engine.py -q` | 通过，129 passed |
| `python -m pytest tests/ -q` | 通过，162 passed / 1 warning |

### 剩余说明

全量测试存在 1 个既有 warning：`tests/test_search_notes.py::test_search_missing_argument_exits_one` 的子进程 reader thread 在 Windows/Python 3.14 下出现 `UnicodeDecodeError` 警告，但测试结果通过，且不属于本次 reduce-system-load 的阻塞失败。
