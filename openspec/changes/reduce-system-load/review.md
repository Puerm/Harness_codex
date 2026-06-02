## 审查报告

### 通过项

- `IMP-1` 已完成：`harness/scripts/harness_deploy.py` 内联 `_load_dotenv`、`_get_llm_config`、`_call_llm`、`check_api_key_available`，不再导入 `app.analyzer.*`，帮助文本不再提示 `python app/analyze_project.py`。
- `IMP-2` / `IMP-3` 删除范围符合计划：`app/analyze_project.py`、`app/analyzer/`、`harness/scripts/diagnose_and_fix.py`、`harness/scripts/generate_rule_evolution.py`、`harness/config/self-upgrade.yaml`、`harness/prompts/diagnosis.txt` 均不存在；`harness/state/workflow_state.py`、`feedback_signal.py`、`feedback_engine.py` 均保留。
- active surface 清理符合 revised plan：README、help、check_structure、Codex workflow command mirror、workflow skills、planner/harness_maintainer 契约、rules、project-map 和 `harness/config/project.yaml` 已收敛到 init/deploy、Codex workflow、OpenSpec、外部 CodeGraph MCP、workflow state 和手工反馈记录。
- literal 扫描未发现非测试 active surface 继续引用旧 analyzer、`app/analyze_project.py`、旧 `--digest` / `--codegraph` CLI、自我诊断/规则演化脚本、`self-upgrade.yaml` 或 `diagnosis.txt`；剩余测试命中属于 `TST-1` / `TST-2` 交接范围，`harness/state/upgrade-history.json` 旧文本已在 change-summary 中标为历史状态残留。
- Tester handoff 充分：`change-summary.md` 明确列出废弃测试删除、保留能力断言改写、旧 patch/import 目标迁移和未运行 pytest 的原因。
- 只读复核已运行：`python -B harness/scripts/check_structure.py` 通过（58/58）；`python -B harness/scripts/help.py` 正常输出；`git diff --check` 仅输出既有 LF/CRLF 提示，无空白错误。

### 第一类：小修问题 → Generator

| # | 文件 | 问题描述 | 违反规则 |
| -- | ---- | ---- | ---- |
| - | - | 未发现第一类问题。 | - |

### 第二类：实现偏差 → Planner

| # | 文件 | 问题描述 | 计划偏差 | 违反规则 |
| -- | ---- | ---- | ---- | ---- |
| - | - | 未发现第二类问题。 | - | - |

### 第三类：需求/spec 问题 → PM

| # | 涉及 Spec | 问题描述 | 影响 |
| -- | ---- | ---- | ---- |
| - | - | 未发现第三类问题。 | - |

### 总结

- 第一类 (小修): 0 项
- 第二类 (实现偏差): 0 项
- 第三类 (需求问题): 0 项
- 结论: 通过
