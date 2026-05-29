## 测试报告

### 结论: 通过

### 测试概况

- 新增/迁移用例: 50
- 通过: 393
- 失败: 0
- 跳过: 0

### 失败详情

| 测试用例 | 失败类型 | 失败原因 | 期望 | 实际 |
| ---- | ---- | ---- | ---- | ---- |
| 无 | - | - | - | - |

### 失败分类

| 类别 | 数量 | 处理方式 |
| ---- | ---- | ---- |
| 测试自身问题 | 0 | Tester 已迁移旧 `.claude` 断言并修复编码损坏测试文件 |
| 代码 bug | 0 | 无需路由 Generator |

### 覆盖情况

| 函数/模块 | 正常路径 | 边界测试 | 状态 |
| ---- | ---- | ---- | ---- |
| `harness/scripts/init_project.py` | 验证部署 `.codex/agents`、`.codex/commands`、`.codex/config.toml`、`.agents/skills` | 验证不创建 `.claude`，初始化目标自身 `check_structure.py` 通过 | 通过 |
| `.codex` agents / commands / `.agents/skills` | 验证 TOML、命令镜像、技能入口为 Codex-native | 验证活动技能不包含旧 slash command runtime 指令 | 通过 |
| `harness/scripts/diagnose_and_fix.py` | 验证 Codex auto-level、路径提取、funnel context、TOML agent verification | 验证无 tests/无 agents 非阻塞、无效 TOML/缺字段失败 | 通过 |
| `harness/scripts/harness_deploy.py` | 验证 Codex adaptation 收集、`AGENTS.md` 生成、CLI help | 验证 `.claude` adaptation source 不被收集 | 通过 |

### 回归检查

- `python harness/scripts/check_structure.py` -> PASS, 61/61 ok.
- `python -m pytest tests/test_init_project.py tests/test_codex_agents.py tests/test_diagnose_and_fix.py tests/test_harness_deploy.py -q` -> 50 passed, 1 pytest cache warning.
- `python -m pytest tests/ -q` -> 393 passed, 2 warnings in 288.16s.
- Scoped legacy scan command from the plan no longer reports active runtime/docs/tests hits. Remaining matches are historical records under `harness/feedback/bug-report.md`, `harness/feedback/error-log.md`, and `harness/feedback/improvement-log.md`; these describe old failures/fixes and are treated as provenance, not current supported entrypoints.

### 备注

- The first full-suite attempt used a 120s timeout and expired while still progressing; rerun with a 300s timeout passed.
- Warnings observed: pytest cache path warning on Windows, and an existing `tests/test_search_notes.py` subprocess reader `UnicodeDecodeError` warning. Neither warning failed the suite.
