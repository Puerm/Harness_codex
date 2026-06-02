# Data Flow

当前 active 数据流只覆盖保留能力：init/deploy、Codex handoff、workflow state、project.yaml 模板填充和手工反馈记录。

## init_project 数据流

```text
target_path/
  -> scan_tree(max_depth=3)
  -> detect project features from filenames and config files
  -> ensure AGENTS.md exists or append minimal harness entry
  -> copy harness skeleton
  -> deploy .codex/agents, .codex/commands, .codex/config.toml
  -> deploy .agents/skills
  -> generate target harness/config/project.yaml
  -> fill template variables in target harness docs/rules/workflows
```

## harness_deploy 数据流

```text
target_path/
  -> read existing target harness/config/project.yaml as baseline
  -> scan target directory and guiding files
  -> optionally call local LLM helper in harness_deploy.py
  -> produce detected features and user confirmation summary
  -> generate adaptations for:
       .codex/agents/*.toml
       .codex/commands/**
       harness/workflow/*.md
       harness/rules/*.md
       harness/config/project.yaml
       AGENTS.md
  -> show per-file diff
  -> user chooses y / n / e
  -> write confirmed files atomically
  -> consistency check for unresolved template variables and ADAPTABLE_ZONE markers
```

### deploy LLM helper

`harness_deploy.py` owns the minimal deploy helper directly:

```text
.env / environment
  -> _load_dotenv()
  -> _get_llm_config()
  -> check_api_key_available()
  -> _call_llm()
  -> _llm_detect_project(), _adapt_agent_content(), _adapt_rule_content()
```

The helper is optional. Without an API Key, deploy falls back to static detection and template replacement.

## project.yaml 模板填充

```text
features dict
  -> project_name / version / languages / framework / domain / description
  -> test_framework / test_command / package_manager / validation_command
  -> generate target harness/config/project.yaml
  -> replace named template variables in target harness text files
```

`project.yaml` remains the single source for deployment template variables.

## Codex Handoff 数据流

```text
main thread orchestrator
  -> reads workflow frontmatter
  -> builds bounded Codex handoff packet
  -> stage agent reads target-local AGENTS.md, project-map, rules, and explicit input artifacts
  -> stage agent writes one stage artifact under openspec/changes/{topic}/
  -> stage agent returns concise summary
  -> orchestrator keeps summary, artifact path, and loop marker only
```

Stage agents must not spawn child agents, route sibling stages, or continue the workflow.

## Workflow State 与 Feedback Signal

### FeedbackSignal

```json
{
  "signal_type": "rule_violation | error | improvement | loop_deviation",
  "severity": "blocking | non_blocking | info",
  "rule_ref": "string",
  "occurrences": 1,
  "first_seen": "ISO timestamp",
  "last_seen": "ISO timestamp",
  "source": "string"
}
```

### WorkflowState

```json
{
  "topic": "string",
  "started_at": "ISO timestamp",
  "stages": {
    "explorer": {
      "iterations": 0,
      "history": [
        {
          "deviation_count": 0,
          "status": "ok",
          "timestamp": "..."
        }
      ]
    }
  }
}
```

Workflow mirror commands may initialize and inspect this state to decide loop continuation. Feedback logs are maintained manually in `harness/feedback/`.

## 变更规则

- 增加新的数据结构或文件格式后必须更新本文档。
- 修改 deploy、handoff 或 workflow state 流程后必须同步本文档。
