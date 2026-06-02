# test_help.py — 测试帮助脚本 (TST-1: 验证 IMP-2 通用化)

import os
import sys
import subprocess

SCRIPT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "harness", "scripts", "help.py",
)


def test_help_runs_and_returns_zero():
    result = subprocess.run(
        [sys.executable, SCRIPT], capture_output=True, encoding="utf-8"
    )
    assert result.returncode == 0


def test_help_lists_all_expected_commands():
    """验证 help 只列当前保留 CLI。"""
    result = subprocess.run(
        [sys.executable, SCRIPT], capture_output=True, encoding="utf-8"
    )
    assert "help.py" in result.stdout
    assert "init_project.py" in result.stdout
    assert "search_notes.py" in result.stdout
    assert "export_report.py" in result.stdout
    assert "harness_deploy.py" in result.stdout
    assert "generate_rule_evolution.py" not in result.stdout
    assert "diagnose_and_fix.py" not in result.stdout


def test_help_no_check_structure():
    """IMP-2: verify help output does NOT list check_structure.py."""
    result = subprocess.run(
        [sys.executable, SCRIPT], capture_output=True, encoding="utf-8"
    )
    assert "check_structure.py" not in result.stdout, (
        f"help.py should not list check_structure.py, but output was:\n{result.stdout}"
    )


def test_help_no_analyze_project():
    """IMP-2: verify help output does NOT list analyze_project.py."""
    result = subprocess.run(
        [sys.executable, SCRIPT], capture_output=True, encoding="utf-8"
    )
    assert "analyze_project.py" not in result.stdout, (
        f"help.py should not list analyze_project.py, but output was:\n{result.stdout}"
    )


def test_help_no_ai_project_notebook_hardcoded_in_source():
    """IMP-2/IMP-8: verify help.py SOURCE does not hardcode 'AI Project Notebook'.
    The name must come from project.yaml, not be a string literal in help.py."""
    with open(SCRIPT, "r", encoding="utf-8") as f:
        source = f.read()
    assert "AI Project Notebook" not in source, (
        "help.py should not contain hardcoded 'AI Project Notebook' string literal"
    )


def test_help_reads_version_from_project_yaml():
    """IMP-2: verify help.py reads version from project.yaml.
    The configured project.yaml version should appear in output."""
    result = subprocess.run(
        [sys.executable, SCRIPT], capture_output=True, encoding="utf-8"
    )
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.join(project_root, "harness", "config", "project.yaml")
    with open(config_path, "rb") as f:
        raw = f.read().decode("utf-8")
    expected_version = None
    for line in raw.splitlines():
        if line.strip().startswith("version:"):
            expected_version = line.split(":", 1)[1].strip().strip('"').strip("'")
            break
    assert expected_version
    assert expected_version in result.stdout, (
        f"help.py should display version '{expected_version}' from project.yaml, but output was:\n{result.stdout}"
    )
