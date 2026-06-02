---
name: implement
description: 执行已有计划 — Explorer → Generator → Reviewer → Tester
handoff_contract:
  target_project_path: required
  bounded_task: required
  return_contract: summary_and_output_paths_only
  lifecycle: reuse_or_resume_same_role_then_close_when_unreachable
  context_policy: no_full_parent_context_fork
  loop_marker_source: first_output_section_only
stages:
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

# Implement Workflow

执行已有计划。适用于 spec 和计划已就绪的场景。

## 前置条件

- `openspec/specs/{topic}.md` 已存在
- `openspec/changes/{topic}/plan.md` 已存在

若不满足，提示用户先运行 Codex 命令镜像 `workflow-full-cycle <topic>`。

## Orchestrator 执行指令

与 full-cycle 相同：按 frontmatter `handoff_contract` 和 `stages` 逐阶段 invoke/resume 子 Agent，并遵循回环逻辑（Explorer 阻塞 → planner-replan → explorer；Tester 阻塞 → generator-fix → tester）。详细循环逻辑见 `full-cycle.md`。

每个阶段使用 `full-cycle.md` 定义的 Codex handoff packet：不 fork 父线程完整对话，优先 reuse/resume 同角色 agent，阶段 agent 不 spawn child agents，阶段不再可能被回环或复用命中时 close/release。

## 本地上下文边界

- 子 Agent 只读取目标项目本地 `AGENTS.md`、`harness/project-map/`、`harness/rules/` 和显式输入产物。
- 不得要求子 Agent 使用源 harness 仓库历史、源项目地图、源规则、历史 OpenSpec 或反馈日志补全目标事实。
- 目标本地上下文缺失时，按提问、待确认、风险或阻塞处理。
