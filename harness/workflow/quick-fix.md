---
name: quick-fix
description: 快速修复 — Explorer → Generator → Tester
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
      topic: "{user_input}"
    outputs:
      - "openspec/changes/{topic}/recon.md"
    pause: false
  - id: generator
    agent: generator
    inputs:
      topic: "{user_input}"
      recon: "openspec/changes/{topic}/recon.md"
    outputs:
      - "openspec/changes/{topic}/change-summary.md"
    pause: false
  - id: tester
    agent: tester
    inputs:
      topic: "{user_input}"
      change_summary: "openspec/changes/{topic}/change-summary.md"
    outputs:
      - "openspec/changes/{topic}/test-report.md"
    pause: false
    on_blocked: generator-fix
  - id: generator-fix
    agent: generator
    inputs:
      topic: "{user_input}"
      test_report: "openspec/changes/{topic}/test-report.md"
    outputs:
      - "openspec/changes/{topic}/change-summary.md"
    condition: tester_blocked
    pause: false
    loop_back: tester
---

# Quick Fix Workflow

快速修复工作流。适用于小范围 bug 修复、文本调整、配置修改。

## 不适用场景

- 新功能开发 → 使用 Codex 命令镜像 `workflow-full-cycle`
- 多文件 (>3) 修改、架构变更 → 使用 Codex 命令镜像 `workflow-full-cycle`

## Orchestrator 执行指令

按 frontmatter `stages` 逐阶段调用 `.codex/agents/*.toml` 中的 Codex custom agent。Quick-fix 不设暂停点，全程自动推进。`{user_input}` 直接传递用户原始问题描述。详细循环逻辑见 `full-cycle.md`。

每个阶段使用 `full-cycle.md` 定义的 Codex handoff packet：不 fork 父线程完整对话，优先 reuse/resume 同角色 agent，阶段 agent 不 spawn child agents，阶段不再可能被回环或复用命中时 close/release。

## 本地上下文边界

- Explorer、Generator、Tester 只读取目标项目本地 `AGENTS.md`、`harness/project-map/`、`harness/rules/` 和本次阶段产物。
- 若本地上下文不足以安全执行，Explorer/Tester 输出阻塞，Generator 不自行猜测。
- 不得用源 harness 仓库的历史信息或默认命令替代目标项目事实。
