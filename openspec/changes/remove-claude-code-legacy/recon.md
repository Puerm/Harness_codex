## 侦察报告

### 严重程度: 无阻塞

### 计划假设 vs 实际情况

| 文件 | 计划假设 | 实际情况 | 风险 | 阻塞? |
| ---- | ---- | ---- | ---- | ---- |
| `harness/scripts/check_structure.py` | 移除 `.claude` 目录和文件要求，保留 `.codex` 运行面并补齐 `.agents/skills` | 文件存在；`REQUIRED_DIRS` 仍包含 `.claude`, `.claude/agents`, `.claude/commands`, `.claude/skills`；`REQUIRED_FILES` 仍包含 7 个 `.claude/agents/*.md` 和 5 个 `.claude/commands/*`；已有 `.codex/*` 要求，但未要求 `.agents/skills` | 当前仓库没有 `.claude` 目录，结构检查会继续因 legacy 条目失败，正是 IMP-1 目标 | 否 |
| `harness/scripts/init_project.py` | 移除 `.claude` 部署和模板填充，只部署 `.codex` | 文件存在；`init_project()` 仍从 `PROJECT_ROOT/.claude` 复制 `agents`, `commands/pm`, `commands/workflow`，创建 `.claude/skills`，并调用 `_fill_templates(target_claude, ...)`；`scan_tree()` 已跳过隐藏目录，`EXCLUDE_DIRS` 含 `.claude` 和 `.codex` | 因源仓库当前没有 `.claude`，现有 init 逻辑会在复制 legacy 资产处失败；Generator 可直接按计划删除该分支 | 否 |
| `harness/scripts/harness_deploy.py` | 将适配来源从 `.claude` 改为 `.codex`，生成 `AGENTS.md` 替代 `CLAUDE.md`，更新提示文案 | 文件存在；`_collect_adaptable_files()` 当前读取 `.claude/agents/*.md` 和 `.claude/commands/**/*.md`；`_generate_adapted_claude_md(features)` 存在并生成 `# CLAUDE.md`；Phase 说明仍提到 `CLAUDE.md`；`EXCLUDE_DIRS` 仍含 `.claude` | 需要同步函数名、调用点、测试名、diff/adaptation key，避免半迁移后仍写 `CLAUDE.md` | 否 |
| `harness/scripts/diagnose_and_fix.py` | self-upgrade 只走 `.codex/agents/*.toml` 和 `.codex/commands/workflow/*.md` | 文件存在；`_DEFAULT_CONFIG` 仍含 `.claude/agents/*` 和 `.claude/commands/*`；`_extract_file_path_from_rule_ref()` 允许 `.claude/`；`_build_funnel_context()` 同时识别 `.claude/agents` 和 `.codex/agents`；`_find_related_workflow_files()` 搜索 `.claude/commands/workflow` 与 `.codex/commands/workflow`；`_run_verification()` 仍检查 `.claude/agents` YAML frontmatter，同时已额外检查 `.codex/agents` TOML | 迁移要保留现有 Codex TOML 校验和 “无 agents/no tests 不阻塞” 行为，删除 Claude YAML 检查分支即可 | 否 |
| `harness/config/self-upgrade.yaml` | 删除 `.claude/agents/*` 和 `.claude/commands/*` globs | 文件存在；active config 仍包含这两个 legacy glob，同时保留 `.codex/agents/*` | 与 `_DEFAULT_CONFIG` 必须同步，否则测试和运行时默认不一致 | 否 |
| `README.md` | 移除当前-facing Claude Code 兼容语言和 `.claude` 树条目 | 文件存在；仍有 “Claude Code files under `.claude/` are legacy compatibility artifacts”、`CLAUDE.md` 和 `.claude/` 树条目 | 文档清理范围明确；注意不要改历史说明以外的当前入口描述 | 否 |
| `harness/workflow/*.md`, `harness/workflow/README.md` | 移除当前 workflow 对 `.claude` 和 Claude command names 的引用 | 5 个文件均存在；至少 `harness/workflow/full-cycle.md` 仍写有“不读取 `.claude/agents/`” | 负面警告也是 current-facing legacy wording，需按计划改为 Codex 正向入口说明 | 否 |
| `.codex/commands/**/*.md` | command mirrors 不再把 Claude runtime paths 或 slash-command names 当作支持入口 | 9 个计划文件均存在 | 需要全文扫描并区分示例/历史/当前入口；计划中的 rg 命令能覆盖 | 否 |
| `.agents/skills/source-command-*/*.md` | 移除 current-facing `.claude` warnings，正向说明 Codex skill behavior | 9 个计划文件均存在；source-command workflow/pm skills 仍含“不读取 `.claude/agents/*`”；source-command opsx skills 仍含 `/opsx:*` 输入/提示文案 | 计划只列 source-command skills；非 source-command `openspec-*` skills 也含 `/opsx:*`，但不在本计划修改范围，最终 rg 若包含整个 `.agents` 会命中这些非计划文件 | 否 |
| `harness/project-map/directory-map.md` | 删除当前目录图中的 `.claude`，确认 `.agents/skills` | 文件存在；顶部已有 Codex runtime registration；树中仍列 `CLAUDE.md`，未列 `.agents/skills` | 目录图与真实 repo 不完全同步，按 IMP-6 修正文档即可 | 否 |
| `harness/project-map/command-map.md` | 删除 active Claude Code 兼容命令表，保留 Codex command mirror | 文件存在；仍有 “Claude Code 兼容命令” 表，列 `.claude/commands/*` 和 `/opsx:`, `/pm:`, `/workflow:` | 需要保留历史 change-map，不要误删历史记录 | 否 |
| `harness/project-map/data-flow.md` | init/deploy/self-upgrade 数据流从 `.claude`/`CLAUDE.md` 改为 `.codex`/`AGENTS.md` | 文件存在；仍描述 `.claude/agents/*.md` 和 `CLAUDE.md` 生成/展示 | 文档同步工作，无接口阻塞 | 否 |
| `harness/project-map/module-map.md` | 更新脚本职责描述 | 文件存在；登记了 `diagnose_and_fix.py`, `harness_deploy.py`, `init_project.py` 等模块职责 | 仅需同步行为描述；当前文本编码显示异常但可继续编辑 UTF-8 文件 | 否 |
| `harness/project-map/change-map.md` | 实施后追加顶部变更记录；历史条目保留 | 文件存在；包含大量历史 `.claude` 记录，且最新记录已提到 Codex migration health check | Generator 只应追加新顶部记录，不要清理历史 legacy 记录 | 否 |
| `harness/feedback/error-log.md` | 仅在实现遇到具体失败时追加 | 文件存在 | Explorer 未遇到需要记录的实现失败；Generator 如遇验证失败再写 | 否 |
| `tests/test_init_project.py` | 将 `.claude` 初始化断言迁移为 Codex-only | 文件存在；仍有 `test_init_deploys_claude_agents`, `test_init_deploys_claude_commands`, `test_init_creates_empty_claude_skills` 和 `.claude/agents` 模板填充断言 | 需要替换测试意图，不要只删除覆盖 | 否 |
| `tests/test_codex_agents.py` | 保留 Codex TOML 覆盖，增强 active-file legacy 禁止断言 | 文件存在；已导入 `_DEFAULT_CONFIG`, `_run_verification`；已有 `.claude` 禁止断言和 Codex TOML 校验测试 | 可作为迁移后的防回归测试落点 | 否 |
| `tests/test_diagnose_and_fix.py` | 将 self-upgrade fixtures/断言从 `.claude` 迁移到 `.codex` | 文件存在；多处 fixture/assertion 使用 `.claude/agents`, `.claude/settings.json`，并测试 `.claude` YAML frontmatter 验证 | 与 IMP-4 强耦合，需同批修改 | 否 |
| `tests/test_harness_deploy.py` | 将 deploy 测试迁移到 `.codex` adaptation 和 `AGENTS.md` | 文件存在；仍测试 `_generate_adapted_claude_md` 生成 `CLAUDE.md`，并有 `.claude` exclusion wording | 与 IMP-3 强耦合，需同步函数名和期望文件名 | 否 |

### 阻塞问题（需 Planner 修正）

无。计划中列出的修改目标、测试目标、配置目标和文档目标均存在；命名函数/配置点也存在。当前仓库没有 `.claude` 目录，而现有代码仍引用它，这是本计划要移除的 legacy premise，不需要 Planner replan。

### 执行前提（给 Generator）

- `.codex/agents` 目录存在且当前有 7 个 TOML agent 文件。
- `.codex/commands/{opsx,pm,workflow}` 目录和计划中的 9 个 command mirror 文件均存在。
- `.agents/skills/source-command-*` 计划中的 9 个技能目录和 `SKILL.md` 均存在。
- `diagnose_and_fix._run_verification()` 已有 Codex TOML 解析分支，可在删除 Claude YAML 分支后复用。
- `init_project.scan_tree()` 已跳过所有点号隐藏目录，因此生成 target `directory-map.md` 默认不会列 `.claude` 或 `.codex`。

### 可以立即开始的任务

- IMP-1, IMP-2, IMP-3, IMP-4 均可立即开始；它们修改的是存在的脚本和明确的 legacy 引用。
- TST-1 至 TST-4 可跟随对应 IMP 同批迁移，当前测试文件都存在且仍编码 legacy 行为。
- IMP-5 和 IMP-6 可在脚本行为确定后执行，避免文档术语和最终函数/文件名不一致。

### 注意事项（给 Generator）

- 最终计划中的 rg 验证如果扫描整个 `.agents`，会命中非 source-command 的 `openspec-*` 技能里的 `/opsx:*` 示例；这些文件不在计划修改列表中。若这些命中代表 current-facing entrypoint，需补充处理或调整验证排除范围。
- `harness/project-map/change-map.md` 包含大量历史 `.claude` 条目，计划明确要求保留历史记录；只追加新的顶部记录。
- `harness/scripts/check_structure.py` 当前未要求 `.agents` 和 `.agents/skills`，但计划把它们视为支持的 Codex skill surface；迁移后应补齐这两个 required dirs。
- `harness/scripts/harness_deploy.py` 从 `CLAUDE.md` 改为 `AGENTS.md` 时，要同步函数名、adaptation key、print/help text 和测试导入，避免留下不存在函数的测试。
