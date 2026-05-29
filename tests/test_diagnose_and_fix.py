import json
import os
import shutil
import tempfile
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from harness.scripts.diagnose_and_fix import (
    _DEFAULT_CONFIG,
    _build_funnel_context,
    _check_dedup,
    _extract_file_path_from_rule_ref,
    _load_config,
    _load_upgrade_history,
    _match_auto_level,
    _parse_minimal_yaml,
    _run_verification,
    _write_upgrade_history,
)


def test_parse_full_yaml_returns_codex_agent_glob():
    raw = """
auto_levels:
  - glob: "harness/rules/*"
    level: auto
  - glob: ".codex/agents/*"
    level: semi-auto
safety_boundary:
  add_max_lines: 30
  replace_max_lines: 10
  delete: require_confirmation
dedup:
  window_hours: 12
"""
    result = _parse_minimal_yaml(raw)
    assert result["auto_levels"][0] == {"glob": "harness/rules/*", "level": "auto"}
    assert result["auto_levels"][1] == {"glob": ".codex/agents/*", "level": "semi-auto"}
    assert result["safety_boundary"]["add_max_lines"] == 30
    assert result["safety_boundary"]["replace_max_lines"] == 10
    assert result["dedup"]["window_hours"] == 12


def test_parse_empty_yaml_returns_defaults():
    result = _parse_minimal_yaml("")
    assert result["auto_levels"] == _DEFAULT_CONFIG["auto_levels"]
    assert result["safety_boundary"] == _DEFAULT_CONFIG["safety_boundary"]
    assert result["dedup"] == _DEFAULT_CONFIG["dedup"]


def test_load_config_file_not_exists_returns_defaults():
    tmp = tempfile.mkdtemp()
    try:
        with patch("harness.scripts.diagnose_and_fix._project_path", side_effect=lambda rel: os.path.join(tmp, rel)):
            config = _load_config()
        assert config["auto_levels"] == _DEFAULT_CONFIG["auto_levels"]
        assert config["safety_boundary"] == _DEFAULT_CONFIG["safety_boundary"]
        assert config["dedup"] == _DEFAULT_CONFIG["dedup"]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_match_auto_level_codex_agent_glob():
    auto_levels = [
        {"glob": "harness/rules/*", "level": "auto"},
        {"glob": ".codex/agents/*", "level": "semi-auto"},
    ]
    assert _match_auto_level(".codex/agents/planner.toml", auto_levels) == "semi-auto"
    assert _match_auto_level("misc/settings.json", auto_levels) == "semi-auto"


def test_default_config_covers_codex_runtime_only():
    globs = [item["glob"] for item in _DEFAULT_CONFIG["auto_levels"]]
    assert ".codex/agents/*" in globs
    assert ".codex/commands/*" in globs
    assert "." + "claude/agents/*" not in globs
    assert "." + "claude/commands/*" not in globs


def test_extract_file_path_accepts_codex_runtime_path():
    assert _extract_file_path_from_rule_ref(".codex/agents/tester.toml#role") == ".codex/agents/tester.toml"
    assert _extract_file_path_from_rule_ref("coding-rules.md#4") == "harness/rules/coding-rules.md"


def test_build_funnel_context_uses_codex_workflow_commands():
    tmp = tempfile.mkdtemp()
    try:
        workflow_dir = os.path.join(tmp, ".codex", "commands", "workflow")
        os.makedirs(workflow_dir, exist_ok=True)
        workflow_path = os.path.join(workflow_dir, "full-cycle.md")
        with open(workflow_path, "w", encoding="utf-8") as f:
            f.write("Run the tester custom agent after review.\n")

        with patch("harness.scripts.diagnose_and_fix._project_path", side_effect=lambda rel: os.path.join(tmp, rel)):
            result = _build_funnel_context(os.path.join(tmp, ".codex", "agents", "tester.toml"))

        assert "full-cycle.md" in result
        assert "tester custom agent" in result
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_run_verification_accepts_valid_codex_agent_toml_without_tests():
    tmp = tempfile.mkdtemp()
    try:
        agents_dir = os.path.join(tmp, ".codex", "agents")
        os.makedirs(agents_dir, exist_ok=True)
        with open(os.path.join(agents_dir, "planner.toml"), "w", encoding="utf-8") as f:
            f.write(
                'name = "planner"\n'
                'description = "test planner"\n'
                'developer_instructions = "Plan carefully."\n'
            )

        passed, failures = _run_verification(tmp)
        assert passed, failures
        assert failures == []
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_run_verification_rejects_invalid_codex_agent_toml():
    tmp = tempfile.mkdtemp()
    try:
        agents_dir = os.path.join(tmp, ".codex", "agents")
        os.makedirs(agents_dir, exist_ok=True)
        with open(os.path.join(agents_dir, "bad.toml"), "w", encoding="utf-8") as f:
            f.write('name = "bad"\ndescription = ')

        passed, failures = _run_verification(tmp)
        assert not passed
        assert any("toml" in failure.lower() or "parse" in failure.lower() for failure in failures)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_run_verification_rejects_codex_agent_missing_required_field():
    tmp = tempfile.mkdtemp()
    try:
        agents_dir = os.path.join(tmp, ".codex", "agents")
        os.makedirs(agents_dir, exist_ok=True)
        with open(os.path.join(agents_dir, "planner.toml"), "w", encoding="utf-8") as f:
            f.write('description = "test planner"\ndeveloper_instructions = "Plan carefully."\n')

        passed, failures = _run_verification(tmp)
        assert not passed
        assert any("missing name" in failure.lower() for failure in failures)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_run_verification_no_agents_no_tests_still_passes():
    tmp = tempfile.mkdtemp()
    try:
        passed, failures = _run_verification(tmp)
        assert passed, failures
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_upgrade_history_round_trips_and_dedup_checks_recent_success():
    tmp = tempfile.mkdtemp()
    try:
        with patch("harness.scripts.diagnose_and_fix._project_path", side_effect=lambda rel: os.path.join(tmp, rel)):
            _write_upgrade_history("rule.md#1", "fixed", ["rule.md"], "passed")
            history = _load_upgrade_history()
            assert len(history) == 1
            assert history[0]["signal_id"] == "rule.md#1"
            assert _check_dedup("rule.md#1", 24)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_check_dedup_ignores_old_success():
    tmp = tempfile.mkdtemp()
    try:
        state_dir = os.path.join(tmp, "harness", "state")
        os.makedirs(state_dir, exist_ok=True)
        old = (datetime.now(timezone.utc) - timedelta(hours=25)).isoformat()
        with open(os.path.join(state_dir, "upgrade-history.json"), "w", encoding="utf-8") as f:
            json.dump(
                [{
                    "timestamp": old,
                    "signal_id": "rule.md#1",
                    "diagnosis_summary": "fixed",
                    "affected_files": ["rule.md"],
                    "verification_result": "passed",
                }],
                f,
            )
        with patch("harness.scripts.diagnose_and_fix._project_path", side_effect=lambda rel: os.path.join(tmp, rel)):
            assert not _check_dedup("rule.md#1", 24)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
