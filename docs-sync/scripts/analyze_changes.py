#!/usr/bin/env python3
"""
Analyzes git changes to identify updates needed for CLAUDE.md.
Detects new files, structural changes, and tech stack updates.
"""

import os
import sys
import json
import subprocess
from datetime import datetime
from pathlib import Path
from collections import defaultdict


def run_git_command(cmd: list, cwd: str) -> str:
    """Run a git command and return output."""
    try:
        result = subprocess.run(
            cmd, cwd=cwd, capture_output=True, text=True, check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        return ""


def get_changed_files(project_path: str, base_branch: str = "main") -> dict:
    """Get files changed compared to base branch."""
    # Get current branch
    current_branch = run_git_command(["git", "branch", "--show-current"], project_path)

    # Get changed files
    diff_output = run_git_command(
        ["git", "diff", "--name-status", f"{base_branch}...HEAD"],
        project_path
    )

    changes = {
        "added": [],
        "modified": [],
        "deleted": [],
        "renamed": []
    }

    for line in diff_output.split('\n'):
        if not line:
            continue
        parts = line.split('\t')
        if len(parts) >= 2:
            status, file_path = parts[0], parts[-1]
            if status.startswith('A'):
                changes["added"].append(file_path)
            elif status.startswith('M'):
                changes["modified"].append(file_path)
            elif status.startswith('D'):
                changes["deleted"].append(file_path)
            elif status.startswith('R'):
                changes["renamed"].append(file_path)

    return changes


def categorize_changes(changes: dict) -> dict:
    """Categorize changes by type for CLAUDE.md updates."""
    categories = {
        "new_pages": [],
        "new_components": [],
        "new_hooks": [],
        "new_types": [],
        "new_utils": [],
        "structure_changes": [],
        "config_changes": [],
        "style_changes": [],
        "api_changes": []
    }

    all_files = changes["added"] + changes["modified"]

    for file_path in all_files:
        # New pages
        if "src/app/" in file_path and file_path.endswith("page.tsx"):
            categories["new_pages"].append(file_path)

        # New components
        elif "src/components/" in file_path and file_path.endswith((".tsx", ".ts")):
            categories["new_components"].append(file_path)

        # New hooks
        elif "src/hooks/" in file_path:
            categories["new_hooks"].append(file_path)

        # New types
        elif "src/lib/types/" in file_path or file_path.endswith(".types.ts"):
            categories["new_types"].append(file_path)

        # Utils and constants
        elif "src/lib/" in file_path:
            categories["new_utils"].append(file_path)

        # Config changes
        elif file_path in ["package.json", "tsconfig.json", "next.config.js", "tailwind.config.ts"]:
            categories["config_changes"].append(file_path)

        # Style changes
        elif file_path.endswith((".css", ".scss")) or "theme" in file_path.lower():
            categories["style_changes"].append(file_path)

    # Structure changes (new directories)
    for file_path in changes["added"]:
        if "src/app/(" in file_path:
            # Extract route group
            parts = file_path.split("/")
            for i, part in enumerate(parts):
                if part.startswith("(") and part.endswith(")"):
                    route_group = part
                    if route_group not in [c.split("/")[0] for c in categories["structure_changes"]]:
                        categories["structure_changes"].append(f"{route_group} route group")

    return categories


def analyze_package_json_changes(project_path: str, base_branch: str = "main") -> list:
    """Detect new dependencies added."""
    try:
        # Get current package.json
        with open(os.path.join(project_path, "package.json"), 'r') as f:
            current = json.load(f)

        # Get base package.json
        base_content = run_git_command(
            ["git", "show", f"{base_branch}:package.json"],
            project_path
        )
        if not base_content:
            return []

        base = json.loads(base_content)

        new_deps = []
        for dep_type in ["dependencies", "devDependencies"]:
            current_deps = set(current.get(dep_type, {}).keys())
            base_deps = set(base.get(dep_type, {}).keys())
            for dep in current_deps - base_deps:
                new_deps.append(f"{dep} ({dep_type})")

        return new_deps
    except Exception:
        return []


def generate_claude_md_updates(project_path: str, base_branch: str = "main") -> dict:
    """Generate suggested updates for CLAUDE.md."""
    changes = get_changed_files(project_path, base_branch)
    categories = categorize_changes(changes)
    new_deps = analyze_package_json_changes(project_path, base_branch)

    suggestions = {
        "timestamp": datetime.now().isoformat(),
        "base_branch": base_branch,
        "updates_needed": [],
        "details": {}
    }

    # New pages
    if categories["new_pages"]:
        suggestions["updates_needed"].append("App Directory Structure")
        suggestions["details"]["new_pages"] = {
            "section": "App Directory Structure",
            "action": "Add new route groups and pages",
            "items": categories["new_pages"]
        }

    # New components
    if categories["new_components"]:
        suggestions["updates_needed"].append("Components Directory Structure")
        suggestions["details"]["new_components"] = {
            "section": "Components Directory Structure",
            "action": "Document new components",
            "items": categories["new_components"][:10]  # Limit to 10
        }

    # New hooks
    if categories["new_hooks"]:
        suggestions["updates_needed"].append("Custom Hooks")
        suggestions["details"]["new_hooks"] = {
            "section": "Other Directories",
            "action": "Document new hooks in /src/hooks/",
            "items": categories["new_hooks"]
        }

    # New types
    if categories["new_types"]:
        suggestions["updates_needed"].append("Type Definitions")
        suggestions["details"]["new_types"] = {
            "section": "Type definitions",
            "action": "Document new types",
            "items": categories["new_types"]
        }

    # Structure changes
    if categories["structure_changes"]:
        suggestions["updates_needed"].append("Project Structure")
        suggestions["details"]["structure_changes"] = {
            "section": "App Directory Structure",
            "action": "Update route group documentation",
            "items": categories["structure_changes"]
        }

    # New dependencies
    if new_deps:
        suggestions["updates_needed"].append("Key Libraries")
        suggestions["details"]["new_dependencies"] = {
            "section": "Key Libraries",
            "action": "Add new dependencies to documentation",
            "items": new_deps
        }

    return suggestions


def main():
    if len(sys.argv) < 2:
        print("Usage: analyze_changes.py <project_path> [--base-branch <branch>] [--json]")
        sys.exit(1)

    project_path = sys.argv[1]
    base_branch = "main"
    output_json = "--json" in sys.argv

    # Parse base branch
    if "--base-branch" in sys.argv:
        idx = sys.argv.index("--base-branch")
        if idx + 1 < len(sys.argv):
            base_branch = sys.argv[idx + 1]

    suggestions = generate_claude_md_updates(project_path, base_branch)

    if output_json:
        print(json.dumps(suggestions, indent=2))
    else:
        print(f"\n{'='*60}")
        print(f"CLAUDE.MD UPDATE ANALYSIS")
        print(f"{'='*60}")
        print(f"Timestamp: {suggestions['timestamp']}")
        print(f"Compared against: {suggestions['base_branch']}")

        if not suggestions["updates_needed"]:
            print("\nNo significant changes requiring CLAUDE.md updates.")
        else:
            print(f"\nSections needing updates: {len(suggestions['updates_needed'])}")
            for section in suggestions["updates_needed"]:
                print(f"  - {section}")

            print(f"\n{'-'*60}")
            print("DETAILED CHANGES:")

            for key, detail in suggestions["details"].items():
                print(f"\n[{detail['section']}]")
                print(f"  Action: {detail['action']}")
                print(f"  Items:")
                for item in detail["items"][:5]:  # Show max 5
                    print(f"    - {item}")
                if len(detail["items"]) > 5:
                    print(f"    ... and {len(detail['items']) - 5} more")


if __name__ == "__main__":
    main()
