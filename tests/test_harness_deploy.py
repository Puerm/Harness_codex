import os
import shutil
import subprocess
import sys
import tempfile
from unittest.mock import patch

import yaml


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(PROJECT_ROOT, "harness", "scripts", "harness_deploy.py")


def test_help_returns_zero_and_mentions_codex_surface():
    result = subprocess.run(
        [sys.executable, SCRIPT, "--help"],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 0
    assert "Phase 1" in result.stdout
    assert "Phase 2" in result.stdout
    assert "Phase 3" in result.stdout
    assert "Codex agents / commands" in result.stdout
    assert "AGENTS.md" in result.stdout
    assert "CLAUDE.md" not in result.stdout


def test_nonexistent_path_exits_nonzero():
    result = subprocess.run(
        [sys.executable, SCRIPT, "/nonexistent/path/to/nowhere_12345"],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode != 0


def test_existing_dir_without_harness_warns():
    tmp = tempfile.mkdtemp()
    try:
        result = subprocess.run(
            [sys.executable, SCRIPT, tmp],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
        )
        assert result.returncode != 0
        assert result.stderr.strip()
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_detect_project_features_excludes_hidden_runtime_dirs():
    from harness.scripts.harness_deploy import _detect_project_features

    tmp = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(tmp, ".codex", "agents"), exist_ok=True)
        os.makedirs(os.path.join(tmp, "harness"), exist_ok=True)
        with open(os.path.join(tmp, ".codex", "agents", "fake.py"), "w", encoding="utf-8") as f:
            f.write("# excluded")
        with open(os.path.join(tmp, "harness", "fake.py"), "w", encoding="utf-8") as f:
            f.write("# excluded")
        with open(os.path.join(tmp, "main.go"), "w", encoding="utf-8") as f:
            f.write("package main")

        features = _detect_project_features(tmp)
        assert "go" in features["languages"]
        assert "python" not in features["languages"]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_detect_project_features_returns_required_fields():
    from harness.scripts.harness_deploy import _detect_project_features

    tmp = tempfile.mkdtemp()
    try:
        with open(os.path.join(tmp, "main.py"), "w", encoding="utf-8") as f:
            f.write("print('hello')")

        features = _detect_project_features(tmp)
        for key in [
            "languages",
            "framework",
            "domain",
            "description",
            "entry_point",
            "test_framework",
            "test_command",
            "package_manager",
            "source",
        ]:
            assert key in features
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_generate_adapted_project_yaml_is_valid_yaml():
    from harness.scripts.harness_deploy import _generate_adapted_project_yaml

    features = {
        "project_name": "Test",
        "languages": ["javascript", "typescript"],
        "test_framework": "jest",
        "test_command": "npm test",
        "package_manager": "npm",
        "validation_command": "npm test",
        "domain": "frontend",
        "description": "React SPA",
        "entry_point": "src/index.tsx",
    }
    content = _generate_adapted_project_yaml(features)
    parsed = yaml.safe_load(content)
    assert parsed["project_name"] == "Test"
    assert parsed["domain"] == "frontend"
    assert parsed["description"] == "React SPA"
    assert parsed["entry_point"] == "src/index.tsx"
    assert parsed["languages"] == ["javascript", "typescript"]


def test_detect_project_features_marks_static_test_command_as_unconfirmed():
    from harness.scripts.harness_deploy import _detect_project_features

    tmp = tempfile.mkdtemp()
    try:
        with open(os.path.join(tmp, "main.py"), "w", encoding="utf-8") as f:
            f.write("print('hello')\n")

        features = _detect_project_features(tmp)
        assert features["test_command"]
        assert "test_command_status" in features
        assert "待确认" in features["test_command_status"]
        assert features["detection_notes"]
        assert any("确认" in note for note in features["detection_notes"])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_generate_adapted_project_yaml_preserves_unconfirmed_status_and_notes():
    from harness.scripts.harness_deploy import _generate_adapted_project_yaml

    features = {
        "project_name": "StaticDemo",
        "languages": ["python"],
        "test_framework": "pytest",
        "test_command": "python -m pytest tests/ -v",
        "test_command_status": "待确认（静态推断）",
        "package_manager": "pip",
        "validation_command": "python harness/scripts/check_structure.py",
        "domain": "待确认",
        "description": "（请用户提供项目描述）",
        "entry_point": "",
        "detection_notes": ["测试命令来自语言默认模式，需要维护者确认。"],
    }
    content = _generate_adapted_project_yaml(features)
    parsed = yaml.safe_load(content)
    assert parsed["test_command_status"] == "待确认（静态推断）"
    assert parsed["domain"] == "待确认"
    assert parsed["detection_notes"]


def test_generate_adapted_agents_md_contains_project_guidance():
    from harness.scripts.harness_deploy import _generate_adapted_agents_md

    content = _generate_adapted_agents_md(
        {
            "project_name": "MyGoProject",
            "description": "Go service",
        }
    )
    assert "# AGENTS.md" in content
    assert "MyGoProject" in content
    assert "Go service" in content
    assert "overview.md" in content
    assert "CLAUDE.md" not in content


def test_generate_adapted_agents_md_marks_detected_data_as_candidate_context():
    from harness.scripts.harness_deploy import _generate_adapted_agents_md

    content = _generate_adapted_agents_md(
        {
            "project_name": "StaticDemo",
            "description": "待确认",
            "languages": ["python"],
            "package_manager": "pip",
            "test_framework": "pytest",
            "test_command": "python -m pytest tests/ -v",
            "test_command_status": "待确认（静态推断）",
            "source": "static",
        }
    )
    assert "待确认与风险" in content
    assert "静态检测结果只能作为候选事实" in content
    assert "待确认（静态推断）" in content
    assert "AI Project Notebook" not in content
    assert "Harness_codex" not in content


def test_collect_adaptable_files_uses_codex_agents_and_commands():
    from harness.scripts.harness_deploy import _collect_adaptable_files

    tmp = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(tmp, ".codex", "agents"), exist_ok=True)
        os.makedirs(os.path.join(tmp, ".codex", "commands", "workflow"), exist_ok=True)
        os.makedirs(os.path.join(tmp, ".claude", "agents"), exist_ok=True)
        with open(os.path.join(tmp, ".codex", "agents", "tester.toml"), "w", encoding="utf-8") as f:
            f.write('name = "tester"\n')
        with open(os.path.join(tmp, ".codex", "commands", "workflow", "full-cycle.md"), "w", encoding="utf-8") as f:
            f.write("# full cycle\n")
        with open(os.path.join(tmp, ".claude", "agents", "legacy.md"), "w", encoding="utf-8") as f:
            f.write("# legacy\n")

        files = _collect_adaptable_files(tmp)
        rel_files = {(kind, os.path.relpath(path, tmp).replace("\\", "/")) for kind, path in files}
        assert ("agent", ".codex/agents/tester.toml") in rel_files
        assert ("command", ".codex/commands/workflow/full-cycle.md") in rel_files
        assert ("agent", "." + "claude/agents/legacy.md") not in rel_files
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_generate_adaptations_writes_agents_md_not_claude_md():
    from harness.scripts.harness_deploy import generate_adaptations

    tmp = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(tmp, "harness", "rules"), exist_ok=True)
        os.makedirs(os.path.join(tmp, "harness", "workflow"), exist_ok=True)
        os.makedirs(os.path.join(tmp, ".codex", "agents"), exist_ok=True)
        os.makedirs(os.path.join(tmp, ".codex", "commands"), exist_ok=True)

        features = {
            "project_name": "Demo",
            "languages": ["python"],
            "test_framework": "pytest",
            "test_command": "python -m pytest tests/ -q",
            "package_manager": "pip",
            "validation_command": "python harness/scripts/check_structure.py",
            "domain": "CLI",
            "description": "Demo project",
            "entry_point": "main.py",
        }
        adaptations = generate_adaptations(tmp, features, has_llm=False)
        assert "AGENTS.md" in adaptations
        assert "CLAUDE.md" not in adaptations
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def test_llm_detect_project_api_exception_prints_to_stderr(capsys):
    import harness.scripts.harness_deploy as deploy_mod
    from harness.scripts.harness_deploy import _llm_detect_project

    tmp = tempfile.mkdtemp()
    try:
        with patch.object(deploy_mod, "_get_llm_config", return_value={"api_key": "fake_key", "provider": "openai"}):
            with patch.object(deploy_mod, "_call_llm", side_effect=ConnectionError("connection refused")):
                result = _llm_detect_project(tmp)

        captured = capsys.readouterr()
        assert result is None
        assert "connection refused" in captured.err
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
