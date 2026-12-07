# Copyright 2026. SPDX-License-Identifier: UNLICENSED

"""Install an experimental opencode bundle for egm-openspec.

The installer writes one `opencode.json` that combines:

- the egm-openspec skills, the triage subagent, and five commands;
- the EGM reviewers, their commands, and their skill paths, read from an EGM
  opencode config (optional, but required for the Goldfish reviews).

opencode replaces the `skills` value across config sources instead of merging
it, so a separate egm-openspec config would drop the EGM skills. That is why
this installer merges both into a single config, loaded with `OPENCODE_CONFIG`.

The plugin is referenced in place: the generated config points at this
repository's `skills/` and `references/`. Keep the clone at a stable path.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

PLUGIN_ROOT = Path(__file__).resolve().parents[2]
UNSAFE = set('*?[]{}!@`$\n\r')

COMMANDS = (
    (
        "egm-openspec-init",
        "init",
        "Set up the egm-openspec plugin in this project "
        "(config, languages, glossary, ignore rule).",
    ),
    (
        "egm-openspec-triage",
        "triage",
        "Decide how much process a request needs, then start the chosen path.",
    ),
    (
        "egm-openspec-explore",
        "explore",
        "Explore an idea and stress-test it with EGM Goldfish in "
        "BRAINSTORM mode.",
    ),
    (
        "egm-openspec-review-spec",
        "review-spec",
        "Review an OpenSpec change's design and specs with EGM Goldfish.",
    ),
    (
        "egm-openspec-review-tasks",
        "review-tasks",
        "Review an OpenSpec change's tasks with EGM Goldfish.",
    ),
)


def read_body(path: Path) -> str:
    """Return a markdown file without its YAML frontmatter."""
    text = path.read_text(encoding="utf-8")
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            return parts[2].lstrip("\n")
    return text


def check_path(path: Path) -> None:
    """Refuse a path that breaks external-directory glob patterns."""
    if any(c in str(path) for c in UNSAFE):
        raise ValueError(f"Path contains template or glob characters: {path}")


def load_egm(config_path: Path):
    """Read the EGM opencode config and its bundle root."""
    config = json.loads(config_path.read_text(encoding="utf-8"))
    agents = dict(config.get("agent", {}))
    commands = dict(config.get("command", {}))

    skills = config.get("skills", {})
    if isinstance(skills, dict):
        skill_paths = list(skills.get("paths", []))
    elif isinstance(skills, list):
        skill_paths = list(skills)
    else:
        skill_paths = []

    bundle = config_path.resolve().parent / "bundle"
    if not (bundle / "resources/document_standards").is_dir():
        bundle = None
        pattern = r"EGM bundle root:\s*(\S+)"
        for agent in agents.values():
            if not isinstance(agent, dict):
                continue
            match = re.search(pattern, agent.get("prompt", ""))
            if not match:
                continue
            token = match.group(1).strip("`\"'").rstrip(".,;:)")
            candidate = Path(token)
            if (candidate / "resources/document_standards").is_dir():
                bundle = candidate
            break

    return config, agents, commands, skill_paths, bundle


def build(destination: Path, egm_config: Path | None) -> int:
    plugin_root = PLUGIN_ROOT
    check_path(plugin_root)

    if egm_config is not None:
        loaded = load_egm(egm_config)
    else:
        loaded = ({}, {}, {}, [], None)
    egm_cfg, agents, commands, egm_skill_paths, bundle = loaded
    reviewer_count = len(agents)

    skill_paths = [str(plugin_root / "skills")]
    for path in egm_skill_paths:
        if path not in skill_paths:
            skill_paths.append(path)

    root_posix = plugin_root.as_posix()
    external = {"*": "ask", f"{root_posix}/**": "allow"}
    if bundle is not None:
        check_path(bundle)
        external[f"{bundle.as_posix()}/**"] = "allow"

    if bundle is not None:
        standards = f"{bundle.as_posix()}/resources/document_standards"
        bundle_line = f"EGM bundle root: {bundle}\n"
        standard_hint = (
            "When the EGM bundle root is set, pass "
            f"Standard: {standards}/<file>."
        )
    else:
        bundle_line = (
            "EGM bundle root: not configured. Goldfish reviews are "
            "unavailable until the EGM opencode adapter is installed; tell "
            "the user instead of simulating a reviewer.\n"
        )
        standard_hint = (
            "If the EGM bundle root is unknown, pass Standard (relative to "
            "your own plugin root): resources/document_standards/<file>."
        )

    criteria = plugin_root / "references/triage-criteria.md"
    triage_prompt = (
        f"Plugin root: {plugin_root}\n"
        f"Criteria file: {criteria}\n\n"
        + read_body(plugin_root / "agents/triage.md")
    )
    agents["egm-triage"] = {
        "description": (
            "egm-openspec triage: read-only reviewer that returns a path "
            "recommendation as JSON."
        ),
        "mode": "subagent",
        "permission": {
            "*": "deny",
            "read": "allow",
            "glob": "allow",
            "grep": "allow",
            "external_directory": {
                "*": "deny",
                f"{root_posix}/**": "allow",
            },
        },
        "prompt": triage_prompt,
    }

    agents["egm-openspec"] = {
        "description": (
            "egm-openspec orchestrator: triage and OpenSpec reviews with "
            "EGM Goldfish."
        ),
        "mode": "primary",
        "permission": {
            "*": "ask",
            "read": {
                "*": "allow",
                "*.env": "ask",
                "*.env.*": "ask",
                "*.env.example": "allow",
            },
            "glob": "allow",
            "grep": "allow",
            "question": "allow",
            "skill": {
                "*": "deny",
                "init": "allow",
                "triage": "allow",
                "explore": "allow",
                "review-spec": "allow",
                "review-tasks": "allow",
                "openspec-*": "allow",
            },
            "task": {
                "*": "deny",
                "egm-*": "allow",
                "egm-triage": "allow",
                "egm-openspec": "deny",
            },
            "external_directory": external,
        },
        "prompt": (
            "You are the egm-openspec orchestrator for opencode.\n"
            f"Plugin root: {plugin_root}\n"
            f"{bundle_line}"
            "Run the workflow that the command or skill names; each skill "
            "file is at <plugin root>/skills/<id>/SKILL.md.\n"
            "Dispatch Goldfish reviewers only with the task tool: set "
            "subagent_type to the canonical reviewer name (egm-zoom-out, "
            "egm-design, egm-comprehension, egm-inventive-catalyst, "
            "egm-implementation-readiness, egm-codebase-details, egm-style, "
            "egm-structural), pass description and prompt, omit task_id, "
            "and never resume a reviewer. Spawn a round's reviewers with "
            "parallel tool calls.\n"
            "Reviewers are read-only; you write the artifacts. Pass "
            "absolute paths for the target, the context files, and the "
            "standards. "
            f"{standard_hint}\n"
            "Follow .egm-openspec.yaml for language, artifactDir, "
            "contextFiles, and lenses. Keep OpenSpec keywords in "
            "English.\n"
        ),
    }

    for command_name, skill_id, description in COMMANDS:
        skill_file = plugin_root / "skills" / skill_id / "SKILL.md"
        commands[command_name] = {
            "description": description,
            "agent": "egm-openspec",
            "template": (
                f"Plugin root: {plugin_root}\n"
                f"{bundle_line}"
                f"Read {skill_file} and follow it exactly.\n"
                "User input: $ARGUMENTS\n"
            ),
        }

    config = {
        "$schema": "https://opencode.ai/config.json",
        "default_agent": "egm-openspec",
        "skills": skill_paths,
        "agent": agents,
        "command": commands,
    }
    if egm_cfg.get("autoupdate") is not None:
        config["autoupdate"] = egm_cfg["autoupdate"]

    payload = json.dumps(config, indent=2, ensure_ascii=False) + "\n"
    (destination / "opencode.json").write_text(payload, encoding="utf-8")

    manifest = plugin_root / "plugin.json"
    metadata = json.loads(manifest.read_text(encoding="utf-8"))
    egm_path = str(egm_config) if egm_config is not None else None
    installation = {
        "name": metadata["name"],
        "version": metadata["version"],
        "status": "experimental",
        "plugin_root": str(plugin_root),
        "egm_config": egm_path,
        "egm_bundle": str(bundle) if bundle is not None else None,
    }
    (destination / "installation.json").write_text(
        json.dumps(installation, indent=2) + "\n",
        encoding="utf-8",
    )
    return reviewer_count


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "destination",
        type=Path,
        help="New, fixed installation directory",
    )
    parser.add_argument(
        "--egm-config",
        type=Path,
        help=(
            "opencode.json generated by the EGM opencode adapter "
            "(enables Goldfish reviews)"
        ),
    )
    args = parser.parse_args()

    destination = args.destination.expanduser().absolute()
    if destination.exists() or destination.is_symlink():
        print(f"Refusing to overwrite: {destination}", file=sys.stderr)
        return 2
    if destination.is_relative_to(PLUGIN_ROOT):
        print(
            "Install outside the egm-openspec repository.",
            file=sys.stderr,
        )
        return 2
    if args.egm_config is not None and not args.egm_config.is_file():
        print(f"EGM config not found: {args.egm_config}", file=sys.stderr)
        return 2

    destination.mkdir(parents=True)
    try:
        reviewer_count = build(destination, args.egm_config)
    except BaseException:
        import shutil

        shutil.rmtree(destination, ignore_errors=True)
        raise

    config_path = destination / "opencode.json"
    print(config_path)
    if args.egm_config is None:
        print(
            "Warning: no --egm-config given. The egm-openspec workflow "
            "works, but the Goldfish reviewers are not registered.",
            file=sys.stderr,
        )
    elif reviewer_count == 0:
        print(
            f"Warning: no EGM reviewers in {args.egm_config}. Check that "
            "this is the opencode.json written by the EGM opencode adapter.",
            file=sys.stderr,
        )
    print("\nRun from the project:", file=sys.stderr)
    print(
        f"  OPENCODE_CONFIG={config_path} "
        "opencode --agent egm-openspec",
        file=sys.stderr,
    )
    print("\nVerify without model calls:", file=sys.stderr)
    print(
        f"  OPENCODE_CONFIG={config_path} opencode debug config",
        file=sys.stderr,
    )
    print(
        f"  OPENCODE_CONFIG={config_path} opencode debug skill",
        file=sys.stderr,
    )
    print(
        f"  OPENCODE_CONFIG={config_path} opencode debug agent "
        "egm-openspec",
        file=sys.stderr,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
