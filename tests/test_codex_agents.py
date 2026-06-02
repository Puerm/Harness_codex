import os
import shutil
import subprocess
import sys
import tempfile
import tomllib


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INIT_SCRIPT = os.path.join(PROJECT_ROOT, "harness", "scripts", "init_project.py")

EXPECTED_CODEX_AGENTS = [
    "harness_maintainer",
    "pm",
    "planner",
    "explorer",
    "generator",
    "reviewer",
    "tester",
]

EXPECTED_AGENT_RUNTIME = {
    "pm": {"model": "gpt-5.4-mini", "reasoning_effort": "low"},
    "explorer": {"model": "gpt-5.4-mini", "reasoning_effort": "medium"},
    "tester": {"model": "gpt-5.4-mini", "reasoning_effort": "medium"},
    "planner": {"model": "gpt-5.4", "reasoning_effort": "medium"},
    "reviewer": {"model": "gpt-5.4", "reasoning_effort": "medium"},
    "generator": {"model": "gpt-5.3-codex", "reasoning_effort": "medium"},
    "harness_maintainer": {"model": "gpt-5.4", "reasoning_effort": "medium"},
}

FULL_CYCLE_AGENTS = [
    "pm",
    "planner",
    "explorer",
    "generator",
    "reviewer",
    "tester",
]


def _load_agent(name):
    path = os.path.join(PROJECT_ROOT, ".codex", "agents", f"{name}.toml")
    with open(path, "rb") as f:
        return tomllib.load(f)


def test_codex_project_agents_are_registered_as_toml():
    for name in EXPECTED_CODEX_AGENTS:
        data = _load_agent(name)
        assert data["name"] == name
        assert data["description"]
        assert data["developer_instructions"]


def test_codex_project_agents_pin_cost_aware_runtime_models():
    for name, expected in EXPECTED_AGENT_RUNTIME.items():
        data = _load_agent(name)
        assert data["model"] == expected["model"]
        assert data["reasoning_effort"] == expected["reasoning_effort"]

    all_models = {runtime["model"] for runtime in EXPECTED_AGENT_RUNTIME.values()}
    assert "gpt-5.5" not in all_models


def test_codex_project_agents_default_to_chinese_outputs():
    for name in EXPECTED_CODEX_AGENTS:
        instructions = _load_agent(name)["developer_instructions"]
        assert "Language policy:" in instructions
        assert "Use Simplified Chinese for all user-facing replies" in instructions
        assert "Markdown artifacts" in instructions
        assert "required workflow markers unchanged" in instructions


def test_codex_stage_agents_define_native_handoff_boundaries():
    required_tokens = [
        "Codex stage-agent boundary:",
        "Do not spawn child agents",
        "Codex handoff packet",
        "Do not rely on the full parent conversation context",
        "Return only a concise summary after writing the output artifact",
    ]
    for name in EXPECTED_CODEX_AGENTS:
        instructions = _load_agent(name)["developer_instructions"]
        for token in required_tokens:
            assert token in instructions, f"{name} missing Codex boundary token {token}"


def test_pm_agent_requires_discussion_before_writing_spec():
    instructions = _load_agent("pm")["developer_instructions"]
    assert "Do not write or overwrite a spec on the first turn" in instructions
    assert "Write the spec only after the user confirms" in instructions
    assert "If an output path is provided but scope is not confirmed, do not write the file yet" in instructions
    assert "Never skip the discussion/confirmation gate" in instructions


def test_codex_project_agents_do_not_reference_claude_runtime():
    for name in EXPECTED_CODEX_AGENTS:
        data = _load_agent(name)
        combined = "\n".join(str(value) for value in data.values())
        assert ".claude/" not in combined
        assert ".agents/agents/" not in combined


def test_full_cycle_agents_require_target_local_context():
    required_tokens = [
        "target project's local",
        "AGENTS.md",
        "harness/project-map",
        "harness/rules",
    ]
    for name in FULL_CYCLE_AGENTS:
        instructions = _load_agent(name)["developer_instructions"]
        for token in required_tokens:
            assert token in instructions, f"{name} missing local-context token {token}"


def test_full_cycle_agents_do_not_embed_source_project_specifics():
    forbidden = [
        "AI Project Notebook",
        "Harness_codex",
        PROJECT_ROOT,
        "." + "claude/",
        "python -m pytest tests/ -v",
    ]
    for name in FULL_CYCLE_AGENTS:
        data = _load_agent(name)
        combined = "\n".join(str(value) for value in data.values())
        for token in forbidden:
            assert token not in combined, f"{name} contains source-specific token {token}"


def test_codex_agent_contracts_preserve_workflow_routing_markers():
    explorer = _load_agent("explorer")["developer_instructions"]
    tester = _load_agent("tester")["developer_instructions"]
    reviewer = _load_agent("reviewer")["developer_instructions"]
    planner = _load_agent("planner")["developer_instructions"]
    generator = _load_agent("generator")["developer_instructions"]

    assert "严重程度: 阻塞" in explorer
    assert "严重程度: 无阻塞" in explorer
    assert "结论: 阻塞" in tester
    assert "结论: 通过" in tester
    assert "第一类：小修问题" in reviewer
    assert "第二类：实现偏差" in reviewer
    assert "第三类：需求/spec 问题" in reviewer
    assert "IMP-" in planner
    assert "TST-" in planner
    assert "Do not modify files under `tests/`" in generator


def test_codex_agent_runtime_config_exists():
    path = os.path.join(PROJECT_ROOT, ".codex", "config.toml")
    with open(path, "rb") as f:
        data = tomllib.load(f)
    assert data["agents"]["max_threads"] >= 1
    assert data["agents"]["max_depth"] >= 1


def test_codex_workflow_rules_define_native_lifecycle():
    path = os.path.join(PROJECT_ROOT, "harness", "rules", "workflow-rules.md")
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    required_tokens = [
        "Codex handoff packet",
        "父线程完整对话上下文",
        "复用或恢复",
        "不得 spawn child agents",
        "关闭或释放",
        "不得因为项目 custom-agent 类型未热加载就由主线程扮演非 PM 阶段",
        "Planner、Explorer、Generator、Reviewer、Tester 阶段必须先通过子 agent 执行",
        "agent thread limit reached",
    ]
    for token in required_tokens:
        assert token in text


def test_full_cycle_skill_requires_child_agent_before_main_thread_fallback():
    path = os.path.join(
        PROJECT_ROOT,
        ".agents",
        "skills",
        "source-command-workflow-full-cycle",
        "SKILL.md",
    )
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()

    required_tokens = [
        "Planner, Explorer, Generator, Reviewer, and Tester must run in child agents whenever an agent tool is available",
        "pass that role contract to an available child agent",
        "Use main-thread fallback for Planner/Explorer/Generator/Reviewer/Tester only when",
        "agent thread limit reached",
    ]
    for token in required_tokens:
        assert token in text
    assert "keep the stage in the main thread" not in text
    assert "state that it is a fallback" not in text


def test_codex_workflow_skills_reference_codex_agent_registry():
    skill_paths = [
        ".agents/skills/source-command-pm-discuss/SKILL.md",
        ".agents/skills/source-command-workflow-full-cycle/SKILL.md",
        ".agents/skills/source-command-workflow-implement/SKILL.md",
        ".agents/skills/source-command-workflow-quick-fix/SKILL.md",
        ".agents/skills/source-command-workflow-review-fix/SKILL.md",
    ]
    for rel_path in skill_paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        assert ".codex/agents/" in text
        assert ".Codex/agents/" not in text


def test_codex_workflow_skills_use_native_handoff_packets():
    skill_paths = [
        ".agents/skills/source-command-pm-discuss/SKILL.md",
        ".agents/skills/source-command-workflow-full-cycle/SKILL.md",
        ".agents/skills/source-command-workflow-implement/SKILL.md",
        ".agents/skills/source-command-workflow-quick-fix/SKILL.md",
        ".agents/skills/source-command-workflow-review-fix/SKILL.md",
    ]
    required_tokens = [
        "Codex handoff packet",
        "Do not fork the full parent conversation context",
        "must not spawn child agents",
    ]
    for rel_path in skill_paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        for token in required_tokens:
            assert token in text, f"{rel_path} missing {token}"
        assert "Close" in text or "Close completed stage agents" in text


def test_codex_command_mirrors_are_codex_native():
    command_paths = [
        ".codex/commands/opsx/apply.md",
        ".codex/commands/opsx/archive.md",
        ".codex/commands/opsx/explore.md",
        ".codex/commands/opsx/propose.md",
        ".codex/commands/pm/discuss.md",
        ".codex/commands/workflow/full-cycle.md",
        ".codex/commands/workflow/implement.md",
        ".codex/commands/workflow/quick-fix.md",
        ".codex/commands/workflow/review-fix.md",
    ]
    for rel_path in command_paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        assert "." + "claude/agents/" not in text
        if "/workflow/" in rel_path or "/pm/" in rel_path:
            assert ".codex/agents/" in text


def test_codex_workflow_commands_use_native_handoff_packets():
    command_paths = [
        ".codex/commands/pm/discuss.md",
        ".codex/commands/workflow/full-cycle.md",
        ".codex/commands/workflow/implement.md",
        ".codex/commands/workflow/quick-fix.md",
        ".codex/commands/workflow/review-fix.md",
    ]
    required_tokens = [
        "Codex handoff packet",
        "Do not fork the full parent conversation context",
        "must not spawn child agents",
    ]
    for rel_path in command_paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        for token in required_tokens:
            assert token in text, f"{rel_path} missing {token}"
        assert "Close" in text or "Close completed stage agents" in text


def test_canonical_workflows_use_codex_handoff_lifecycle():
    workflow_paths = [
        "harness/workflow/README.md",
        "harness/workflow/full-cycle.md",
        "harness/workflow/implement.md",
        "harness/workflow/quick-fix.md",
        "harness/workflow/review-fix.md",
    ]
    required_tokens = [
        "handoff_contract",
        "Codex handoff packet",
        "fork 父线程完整对话",
        "spawn child agents",
        "close/release",
    ]
    for rel_path in workflow_paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        for token in required_tokens:
            assert token in text, f"{rel_path} missing {token}"


def test_opsx_commands_preserve_codex_boundaries():
    expectations = {
        ".codex/commands/opsx/apply.md": [
            "Codex handoff packet",
            "Do not fork the full parent conversation context",
            "Stage agents must not spawn child agents",
        ],
        ".codex/commands/opsx/propose.md": [
            "main-thread artifact quick path",
            "Do not spawn stage agents during propose",
            "Do not implement application code",
        ],
        ".codex/commands/opsx/explore.md": [
            "Do not assume full parent-thread or source-project context",
            "Do not fork full parent conversation context",
            "Do not spawn child agents",
        ],
        ".codex/commands/opsx/archive.md": [
            "Codex handoff packet",
            "harness_maintainer",
            "Do not spawn generic child agents",
        ],
    }
    for rel_path, tokens in expectations.items():
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        for token in tokens:
            assert token in text, f"{rel_path} missing {token}"


def test_workflow_finish_is_orchestrator_owned_maintenance():
    paths = [
        ".codex/commands/workflow/full-cycle.md",
        ".codex/commands/workflow/implement.md",
        ".codex/commands/workflow/quick-fix.md",
        ".codex/commands/workflow/review-fix.md",
        ".agents/skills/source-command-workflow-full-cycle/SKILL.md",
        ".agents/skills/source-command-workflow-implement/SKILL.md",
        ".agents/skills/source-command-workflow-quick-fix/SKILL.md",
        ".agents/skills/source-command-workflow-review-fix/SKILL.md",
    ]
    for rel_path in paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        assert "python harness/scripts/check_structure.py" in text, rel_path
        assert "focused validation" in text or "聚焦验证" in text, rel_path
        assert "harness/feedback/error-log.md" in text, rel_path
        assert "harness/feedback/improvement-log.md" in text, rel_path
        assert "harness_maintainer" in text, rel_path
        assert "Codex handoff packet" in text, rel_path
        assert "diagnose_and_fix" not in text, rel_path
        assert "generate_rule_evolution" not in text, rel_path
        assert "self-upgrade" not in text, rel_path


def test_command_mirrors_and_workflows_use_target_local_boundaries():
    paths = [
        ".codex/commands/pm/discuss.md",
        ".codex/commands/workflow/full-cycle.md",
        ".codex/commands/workflow/implement.md",
        ".codex/commands/workflow/quick-fix.md",
        ".codex/commands/workflow/review-fix.md",
        "harness/workflow/full-cycle.md",
        "harness/workflow/implement.md",
        "harness/workflow/quick-fix.md",
        "harness/workflow/review-fix.md",
    ]
    for rel_path in paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        assert "AGENTS.md" in text, rel_path
        assert "harness/project-map" in text, rel_path
        assert "harness/rules" in text, rel_path
        assert "AI Project Notebook" not in text, rel_path
        assert "Harness_codex" not in text, rel_path


def test_active_codex_skill_surface_has_no_legacy_slash_commands():
    skill_paths = [
        ".agents/skills/source-command-pm-discuss/SKILL.md",
        ".agents/skills/source-command-workflow-full-cycle/SKILL.md",
        ".agents/skills/source-command-workflow-implement/SKILL.md",
        ".agents/skills/source-command-workflow-quick-fix/SKILL.md",
        ".agents/skills/source-command-workflow-review-fix/SKILL.md",
        ".agents/skills/source-command-opsx-apply/SKILL.md",
        ".agents/skills/source-command-opsx-archive/SKILL.md",
        ".agents/skills/source-command-opsx-explore/SKILL.md",
        ".agents/skills/source-command-opsx-propose/SKILL.md",
        ".agents/skills/openspec-archive-change/SKILL.md",
        ".agents/skills/openspec-apply-change/SKILL.md",
        ".agents/skills/openspec-explore/SKILL.md",
        ".agents/skills/openspec-propose/SKILL.md",
    ]
    forbidden = [
        "." + "claude/agents",
        "." + "claude/commands",
        "/" + "workflow:",
        "/" + "pm:",
        "/" + "opsx:",
        "subagent_type",
        "general-purpose",
        "You have full context",
        "prefer making reasonable decisions",
    ]
    for rel_path in skill_paths:
        with open(os.path.join(PROJECT_ROOT, rel_path), "r", encoding="utf-8") as f:
            text = f.read()
        for token in forbidden:
            assert token not in text, f"{rel_path} contains legacy runtime token {token}"


def test_init_project_deploys_codex_custom_agents():
    tmpdir = tempfile.mkdtemp()
    try:
        result = subprocess.run(
            [sys.executable, INIT_SCRIPT, tmpdir],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
        assert result.returncode == 0, result.stderr

        agents_dir = os.path.join(tmpdir, ".codex", "agents")
        assert os.path.isdir(agents_dir)
        for name in EXPECTED_CODEX_AGENTS:
            assert os.path.isfile(os.path.join(agents_dir, f"{name}.toml"))

        config_path = os.path.join(tmpdir, ".codex", "config.toml")
        assert os.path.isfile(config_path)

        commands_dir = os.path.join(tmpdir, ".codex", "commands")
        assert os.path.isfile(os.path.join(commands_dir, "opsx", "apply.md"))
        assert os.path.isfile(os.path.join(commands_dir, "opsx", "propose.md"))
        assert os.path.isfile(os.path.join(commands_dir, "pm", "discuss.md"))
        assert os.path.isfile(os.path.join(commands_dir, "workflow", "full-cycle.md"))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
