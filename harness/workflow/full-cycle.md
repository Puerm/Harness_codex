---
name: full-cycle
description: 完整开发周期 — PM(主会话) → Planner → Explorer → Generator → Reviewer → Tester
handoff_contract:
  target_project_path: required
  bounded_task: required
  return_contract: summary_and_output_paths_only
  lifecycle: reuse_or_resume_same_role_then_close_when_unreachable
  context_policy: no_full_parent_context_fork
  loop_marker_source: first_output_section_only
stages:
  - id: planner
    agent: planner
    inputs:
      - "openspec/specs/{topic}.md"
    outputs:
      - "openspec/changes/{topic}/plan.md"
    pause: true
  - id: explorer
    agent: explorer
    inputs:
      - "openspec/changes/{topic}/plan.md"
    outputs:
      - "openspec/changes/{topic}/recon.md"
    pause: false
    on_blocked: planner-replan
  - id: planner-replan
    agent: planner
    inputs:
      - "openspec/specs/{topic}.md"
      - "openspec/changes/{topic}/recon.md"
      - "openspec/changes/{topic}/plan.md"
    outputs:
      - "openspec/changes/{topic}/plan.md"
    condition: explorer_blocked
    pause: true
    loop_back: explorer
  - id: generator
    agent: generator
    inputs:
      - "openspec/changes/{topic}/plan.md"
      - "openspec/changes/{topic}/recon.md"
    outputs:
      - "openspec/changes/{topic}/change-summary.md"
    pause: false
  - id: reviewer
    agent: reviewer
    inputs:
      - "openspec/changes/{topic}/plan.md"
      - "openspec/changes/{topic}/change-summary.md"
    outputs:
      - "openspec/changes/{topic}/review.md"
    pause: true
  - id: tester
    agent: tester
    inputs:
      - "openspec/specs/{topic}.md"
      - "openspec/changes/{topic}/plan.md"
      - "openspec/changes/{topic}/change-summary.md"
      - "openspec/changes/{topic}/review.md"
    outputs:
      - "openspec/changes/{topic}/test-report.md"
    pause: false
    on_blocked: generator-fix
  - id: generator-fix
    agent: generator
    inputs:
      - "openspec/changes/{topic}/test-report.md"
      - "openspec/changes/{topic}/plan.md"
    outputs:
      - "openspec/changes/{topic}/change-summary.md"
    condition: tester_blocked
    pause: false
    loop_back: tester
---

# Full Cycle Workflow

完整开发周期。PM 讨论在主会话完成或由 Codex `pm` custom agent 执行，后续阶段使用 `.codex/agents/*.toml` 中注册的 Codex custom agents。

## 阶段 0: PM 讨论（主会话执行，不 spawn）

使用 `.codex/agents/pm.toml` 作为 PM 角色契约，与用户逐项讨论需求，产出 spec 到 `openspec/specs/{topic}.md`。用户确认后，PM 上下文可以释放，进入编排模式。

## 阶段 1-5: 编排模式

你是轻量编排器。按 frontmatter `handoff_contract` 和 `stages` 逐阶段调用对应 Codex custom agent：

1. 将 inputs/outputs 中的 `{topic}` 替换为用户确认的主题名
2. 调用 `.codex/agents/{stage.agent}.toml` 对应的 custom agent，并传入 `stage.id`、目标项目路径、输入路径、输出路径和一个有界任务说明
3. 收到返回后只保留摘要
4. 若 stage.pause = true，向用户展示摘要并等待确认
5. **检查是否需要回环**（见下方"回环逻辑"）
6. 进入下一阶段

### Codex handoff packet

每个阶段都由主会话构造一个小型 handoff packet，而不是 fork 父线程完整对话。packet 只包含：

- `stage.id`
- `agent`
- 目标项目路径
- 输入路径
- 输出路径
- 一个具体、有边界的任务
- 必要的阻塞标记和回环规则

Codex 编排器优先 reuse/resume 同角色 agent；只有无法复用、用户要求隔离或工具限制时才创建新 agent。阶段 agent 不 spawn child agents，不路由兄弟阶段。阶段结束后只返回摘要和产物路径；若后续 `pause`、`loop_back` 或同角色复用都不会再命中该 agent，编排器应 close/release 它。

### 回环逻辑

Explorer 和 Tester 阶段完成后，编排器必须检查产出物中的阻塞标记：

**Explorer 阻塞回环** (explorer → planner-replan → explorer)：
- 读取 `recon.md`，若 `严重程度: 阻塞` 且存在 `planner-replan` 阶段：
  - invoke/resume planner-replan 修正计划
  - invoke/resume explorer 验证修正后的计划
  - 阻塞消除后才进入 generator
- 回环最多 2 次，2 次后仍阻塞则暂停并请用户决策

**Tester 阻塞回环** (tester → generator-fix → tester)：
- 读取 `test-report.md`，若 `结论: 阻塞` 且存在 `generator-fix` 阶段：
  - invoke/resume generator-fix 修复代码 bug
  - invoke/resume tester 验证修复
  - 全部通过后才结束工作流
- 回环最多 2 次，2 次后仍阻塞则暂停并请用户决策

**硬约束：**
- 编排模式下只使用 `.codex/agents/*.toml` 中注册的 Codex custom agents
- 不读取 `openspec/` 下的任何文件（那是子 Agent 的工作）
- 子 Agent 的 prompt 只含文件路径，不含文件内容
- **检查回环条件时**：编排器只读产出文件的第一段（严重程度/结论），不读全文
- 子 Agent 只能把目标项目本地 `AGENTS.md`、`harness/project-map/`、`harness/rules/` 和显式传入产物作为项目事实来源
- 目标本地上下文缺失时，编排器应提问、记录待确认/风险或接受阻塞标记，不得要求子 Agent 回读源 harness 仓库历史、源项目地图、源规则、历史 OpenSpec 或反馈日志

全部完成后用表格汇总所有阶段输出。
