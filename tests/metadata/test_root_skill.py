"""Standard-installable root SKILL.md checks (Agent Skills compatible frontmatter + routing)."""
from __future__ import annotations

import os
import re
import subprocess
import sys

import yaml

from tests.helpers import (
    ALL_SKILLS,
    ROOT,
    SKILL_PACKS,
    markdown_links,
    parse_frontmatter,
)

ROOT_SKILL = ROOT / "SKILL.md"
STANDARD_KEYS = {
    "name",
    "description",
    "license",
    "compatibility",
    "metadata",
    "allowed-tools",
}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
VALIDATOR = ROOT / "scripts" / "validate_skill.py"
INSTALLER = ROOT / "scripts" / "install.sh"


def test_root_skill_frontmatter_is_standard():
    assert ROOT_SKILL.exists(), "root SKILL.md missing"
    fm, body = parse_frontmatter(ROOT_SKILL)
    assert set(fm.keys()).issubset(STANDARD_KEYS), f"non-standard frontmatter keys: {set(fm) - STANDARD_KEYS}"
    assert {"name", "description"}.issubset(fm.keys())
    assert fm["name"] == ROOT.name == "animation-flow-skills"
    assert NAME_RE.match(fm["name"]) and len(fm["name"]) <= 64
    assert isinstance(fm["description"], str)
    assert fm["description"].strip().lower().startswith("use when")
    assert 1 <= len(fm["description"].strip()) <= 1024
    assert fm["license"] == "MIT"
    assert isinstance(fm.get("metadata"), dict)
    assert all(isinstance(k, str) and isinstance(v, str) for k, v in fm["metadata"].items())
    assert fm["metadata"]["entry_skill"] == "animflow-orchestrator"

    raw_fm = ROOT_SKILL.read_text(encoding="utf-8").split("---", 2)[1]
    assert len(raw_fm.strip()) <= 1024
    assert body.strip()
    assert len(body.splitlines()) <= 500


def test_root_skill_links_resolve_inside_repo():
    _fm, body = parse_frontmatter(ROOT_SKILL)
    links = markdown_links(body)
    assert links
    for raw in links:
        target = raw.strip().split()[0]
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        target = target.split("#", 1)[0]
        path = (ROOT / target).resolve()
        assert path.exists(), f"broken root SKILL.md link: {raw}"
        assert ROOT.resolve() in path.parents or path == ROOT.resolve(), (
            f"root skill link escapes install root: {raw}"
        )


def test_root_skill_routes_to_master_registry_and_all_specialized_skills():
    _fm, body = parse_frontmatter(ROOT_SKILL)
    assert "skills/master/animflow-orchestrator/SKILL.md" in body
    assert "shared/skill-registry.json" in body
    for skill in ALL_SKILLS:
        assert skill in body, f"root skill map missing {skill}"
        expected_link = f"skills/{SKILL_PACKS[skill]}/{skill}/SKILL.md"
        assert expected_link in body, f"root skill link missing {expected_link}"
    assert body.count("## ") >= 4


def test_readme_documents_standard_cli_install():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "npx skills add" in readme
    assert "--skill animation-flow-skills" in readme
    assert "npx skills add . --list" in readme


def test_standard_skill_validator_passes_for_root():
    assert VALIDATOR.exists()
    result = subprocess.run(
        [sys.executable, str(VALIDATOR), str(ROOT)],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    assert "OK: animation-flow-skills" in result.stdout


def test_standard_installer_installs_and_uninstalls_with_temp_home(tmp_path):
    assert INSTALLER.exists()
    env = os.environ.copy()
    env["HOME"] = str(tmp_path)
    dest = tmp_path / ".claude" / "skills" / ROOT.name

    install = subprocess.run(
        ["bash", str(INSTALLER), "--target", "claude"],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    assert install.returncode == 0, install.stderr
    assert dest.exists(), f"install target missing: {dest}\n{install.stdout}"
    assert (dest / "SKILL.md").exists()
    assert (dest / "shared" / "skill-registry.json").exists()

    # Installed skill still passes standard validation.
    validate = subprocess.run(
        [sys.executable, str(VALIDATOR), str(dest)],
        capture_output=True,
        text=True,
    )
    assert validate.returncode == 0, validate.stderr
    assert "OK: animation-flow-skills" in validate.stdout

    uninstall = subprocess.run(
        ["bash", str(INSTALLER), "--target", "claude", "--uninstall"],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    assert uninstall.returncode == 0, uninstall.stderr
    assert not dest.exists() and not dest.is_symlink()


def test_standard_installer_copy_mode(tmp_path):
    env = os.environ.copy()
    env["HOME"] = str(tmp_path)
    dest = tmp_path / ".config" / "opencode" / "skills" / ROOT.name

    install = subprocess.run(
        ["bash", str(INSTALLER), "--target", "opencode", "--copy"],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    assert install.returncode == 0, install.stderr
    assert dest.is_dir() and not dest.is_symlink()
    assert (dest / "SKILL.md").exists()
    assert not (dest / ".git").exists()
    validate = subprocess.run(
        [sys.executable, str(VALIDATOR), str(dest)],
        capture_output=True,
        text=True,
    )
    assert validate.returncode == 0, validate.stderr
