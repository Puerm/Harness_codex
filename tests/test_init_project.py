import os
import shutil
import subprocess
import sys
import tempfile


PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(PROJECT_ROOT, "harness", "scripts", "init_project.py")

EXPECTED_AGENTS = [
    "harness_maintainer.toml",
    "pm.toml",
    "planner.toml",
    "explorer.toml",
    "generator.toml",
    "reviewer.toml",
    "tester.toml",
]

EXPECTED_WORKFLOW_COMMANDS = [
    "full-cycle.md",
    "implement.md",
    "quick-fix.md",
    "review-fix.md",
]


def run_init(tmpdir):
    return subprocess.run(
        [sys.executable, SCRIPT, tmpdir],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )


def test_init_project_creates_harness_dir():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        harness_dir = os.path.join(tmpdir, "harness")
        assert os.path.isdir(harness_dir)
        assert os.path.isdir(os.path.join(harness_dir, "rules"))
        assert os.path.isdir(os.path.join(harness_dir, "scripts"))
        assert os.path.isdir(os.path.join(harness_dir, "project-map"))
        assert os.path.isdir(os.path.join(harness_dir, "feedback"))
        assert os.path.isfile(os.path.join(harness_dir, "project-map", "directory-map.md"))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_project_generates_directory_map_with_tree():
    tmpdir = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(tmpdir, "src", "utils"))
        with open(os.path.join(tmpdir, "README.md"), "w", encoding="utf-8") as f:
            f.write("# test")

        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        dir_map_path = os.path.join(tmpdir, "harness", "project-map", "directory-map.md")
        with open(dir_map_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "README.md" in content
        assert "src/" in content
        assert "utils/" in content
        assert ".claude" not in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_project_refuses_existing_harness():
    tmpdir = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(tmpdir, "harness"))
        result = run_init(tmpdir)
        assert result.returncode == 1
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_project_refuses_nonexistent_path():
    result = subprocess.run(
        [sys.executable, SCRIPT, "/nonexistent/path/xyz"],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 1


def test_init_project_missing_argument_exits_one():
    result = subprocess.run(
        [sys.executable, SCRIPT],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
    )
    assert result.returncode == 1


def test_init_project_scans_three_levels_deep():
    tmpdir = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(tmpdir, "a", "b", "c"))
        with open(os.path.join(tmpdir, "a", "b", "deep.txt"), "w", encoding="utf-8") as f:
            f.write("deep")

        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        dir_map_path = os.path.join(tmpdir, "harness", "project-map", "directory-map.md")
        with open(dir_map_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "a/" in content
        assert "b/" in content
        assert "c/" in content
        assert "deep.txt" in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_project_does_not_deploy_itself():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        init_py_path = os.path.join(tmpdir, "harness", "scripts", "init_project.py")
        assert not os.path.exists(init_py_path)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deploys_codex_agents():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        agents_dir = os.path.join(tmpdir, ".codex", "agents")
        assert os.path.isdir(agents_dir)
        for agent in EXPECTED_AGENTS:
            assert os.path.isfile(os.path.join(agents_dir, agent))
        assert not os.path.exists(os.path.join(tmpdir, ".claude"))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deploys_codex_commands():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        commands_dir = os.path.join(tmpdir, ".codex", "commands")
        assert os.path.isdir(commands_dir)
        assert os.path.isfile(os.path.join(commands_dir, "pm", "discuss.md"))
        for cmd_file in EXPECTED_WORKFLOW_COMMANDS:
            assert os.path.isfile(os.path.join(commands_dir, "workflow", cmd_file))
        assert os.path.isfile(os.path.join(commands_dir, "opsx", "apply.md"))
        assert os.path.isfile(os.path.join(commands_dir, "opsx", "propose.md"))
        assert os.path.isfile(os.path.join(tmpdir, ".codex", "config.toml"))
        assert not os.path.exists(os.path.join(tmpdir, ".claude"))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_project_deploys_codex_skills():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        skills_dir = os.path.join(tmpdir, ".agents", "skills")
        assert os.path.isdir(skills_dir)
        assert os.path.isfile(os.path.join(skills_dir, "openspec-apply-change", "SKILL.md"))
        assert os.path.isfile(os.path.join(skills_dir, "source-command-workflow-full-cycle", "SKILL.md"))
        assert not os.path.exists(os.path.join(tmpdir, ".claude"))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deployed_project_passes_check_structure():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        check_script = os.path.join(tmpdir, "harness", "scripts", "check_structure.py")
        assert os.path.isfile(check_script)
        result = subprocess.run(
            [sys.executable, check_script],
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            cwd=tmpdir,
        )
        assert result.returncode == 0, f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deployed_project_has_project_yaml():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        yaml_path = os.path.join(tmpdir, "harness", "config", "project.yaml")
        assert os.path.isfile(yaml_path)
        with open(yaml_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "project_name:" in content
        assert "version:" in content
        assert "languages:" in content
        assert "test_command:" in content
        assert "package_manager:" in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deployed_harness_rules_templates_filled():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        path = os.path.join(tmpdir, "harness", "rules", "coding-rules.md")
        assert os.path.isfile(path)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "{{test_command}}" not in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deployed_codex_agents_templates_filled():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        for agent in ("tester.toml", "generator.toml"):
            path = os.path.join(tmpdir, ".codex", "agents", agent)
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            assert "{{test_command}}" not in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deployed_no_app_analyzer_dir():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        assert not os.path.exists(os.path.join(tmpdir, "app"))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_command_map_no_check_structure():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        path = os.path.join(tmpdir, "harness", "project-map", "command-map.md")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "check_structure.py" not in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_command_map_no_analyze_project():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr
        path = os.path.join(tmpdir, "harness", "project-map", "command-map.md")
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "analyze_project.py" not in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
