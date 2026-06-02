import os
import shutil
import subprocess
import sys
import tempfile

import yaml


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


def test_init_project_creates_agents_md_local_context_entry():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        agents_path = os.path.join(tmpdir, "AGENTS.md")
        assert os.path.isfile(agents_path)
        with open(agents_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "harness/project-map/overview.md" in content
        assert "harness/rules/" in content
        assert "待确认" in content
        assert "风险" in content
        assert "AI Project Notebook" not in content
        assert "Harness_codex" not in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_project_preserves_existing_agents_md_and_appends_harness_entry():
    tmpdir = tempfile.mkdtemp()
    try:
        agents_path = os.path.join(tmpdir, "AGENTS.md")
        with open(agents_path, "w", encoding="utf-8") as f:
            f.write("# Existing Agent Rules\n\nKeep this project-local rule.\n")

        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        with open(agents_path, "r", encoding="utf-8") as f:
            content = f.read()
        assert "Keep this project-local rule." in content
        assert "harness/project-map/overview.md" in content
        assert "不继承部署来源项目历史" in content
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_python_project_writes_local_context_status_fields():
    tmpdir = tempfile.mkdtemp()
    try:
        with open(os.path.join(tmpdir, "main.py"), "w", encoding="utf-8") as f:
            f.write("def main():\n    return 'ok'\n")
        os.makedirs(os.path.join(tmpdir, "tests"))
        with open(os.path.join(tmpdir, "tests", "test_main.py"), "w", encoding="utf-8") as f:
            f.write("def test_main():\n    assert True\n")

        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        yaml_path = os.path.join(tmpdir, "harness", "config", "project.yaml")
        with open(yaml_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        assert data["project_name"] == os.path.basename(tmpdir)
        assert "python" in data["languages"]
        assert data["test_command"]
        assert data["test_command_status"]
        assert "待确认" in data["test_command_status"]
        assert data["domain"] == "待确认"
        assert data["description"] == "待确认"
        assert data["detection_notes"]
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_node_project_writes_local_context_status_fields():
    tmpdir = tempfile.mkdtemp()
    try:
        with open(os.path.join(tmpdir, "package.json"), "w", encoding="utf-8") as f:
            f.write('{"name":"demo-node","scripts":{"test":"node index.js"}}')
        with open(os.path.join(tmpdir, "index.js"), "w", encoding="utf-8") as f:
            f.write("console.log('ok')\n")

        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        yaml_path = os.path.join(tmpdir, "harness", "config", "project.yaml")
        with open(yaml_path, "r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        assert "javascript" in data["languages"]
        assert data["package_manager"] == "npm"
        assert data["test_command_status"]
        assert ("待确认" in data["test_command_status"]) or ("风险" in data["test_command_status"])
        assert not os.path.exists(os.path.join(tmpdir, ".claude"))
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)


def test_init_deployed_artifacts_do_not_leak_source_project_context():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        checked_roots = [
            os.path.join(tmpdir, "AGENTS.md"),
            os.path.join(tmpdir, "harness", "config", "project.yaml"),
            os.path.join(tmpdir, "harness", "project-map"),
            os.path.join(tmpdir, "harness", "rules"),
        ]
        texts = []
        for root in checked_roots:
            if os.path.isfile(root):
                with open(root, "r", encoding="utf-8") as f:
                    texts.append(f.read())
            else:
                for dirpath, _dirnames, filenames in os.walk(root):
                    for filename in filenames:
                        if filename.endswith((".md", ".yaml", ".txt")):
                            with open(os.path.join(dirpath, filename), "r", encoding="utf-8") as f:
                                texts.append(f.read())
        combined = "\n".join(texts)
        assert "AI Project Notebook" not in combined
        assert "Harness_codex" not in combined
        assert PROJECT_ROOT not in combined
        assert "{{" not in combined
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


def test_init_deploys_workflow_rules_with_codex_orchestration_guardrails():
    tmpdir = tempfile.mkdtemp()
    try:
        result = run_init(tmpdir)
        assert result.returncode == 0, result.stderr

        rules_dir = os.path.join(tmpdir, "harness", "rules")
        expected_rules = [
            "coding-rules.md",
            "data-safety-rules.md",
            "workflow-rules.md",
        ]
        for filename in expected_rules:
            assert os.path.isfile(os.path.join(rules_dir, filename))

        workflow_rules = os.path.join(rules_dir, "workflow-rules.md")
        with open(workflow_rules, "r", encoding="utf-8") as f:
            content = f.read()
        assert "Codex custom-agent 工作流编排" in content
        assert "PM -> Planner -> Explorer -> Generator -> Reviewer -> Tester" in content
        assert ".codex/agents/*.toml" in content
        assert "Codex handoff packet" in content
        assert "父线程完整对话上下文" in content
        assert "不得 spawn child agents" in content
        assert "关闭或释放" in content
        assert "pause = true" in content
        assert "agent thread limit reached" in content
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
