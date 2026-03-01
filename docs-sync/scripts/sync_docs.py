#!/usr/bin/env python3
"""
Main documentation sync script.
Orchestrates plan validation and CLAUDE.md analysis.
Can be triggered by git hooks or manually.
"""

import os
import sys
import json
import argparse
from datetime import datetime
from pathlib import Path

# Add script directory to path for imports
SCRIPT_DIR = Path(__file__).parent
sys.path.insert(0, str(SCRIPT_DIR))

from validate_plans import validate_all_plans
from mark_plans_done import organize_plans
from analyze_changes import generate_claude_md_updates


def create_sync_report(project_path: str, base_branch: str = "main") -> dict:
    """Create a comprehensive sync report."""
    report = {
        "timestamp": datetime.now().isoformat(),
        "project_path": project_path,
        "plan_status": None,
        "claude_md_updates": None,
        "actions_taken": [],
        "actions_needed": []
    }

    # Validate plans
    print("Validating plans...")
    plan_validation = validate_all_plans(project_path)
    report["plan_status"] = plan_validation

    # Analyze CLAUDE.md updates needed
    print("Analyzing changes for CLAUDE.md...")
    claude_updates = generate_claude_md_updates(project_path, base_branch)
    report["claude_md_updates"] = claude_updates

    return report


def run_sync(project_path: str, base_branch: str = "main",
             auto_mark: bool = False, dry_run: bool = False) -> dict:
    """Run the full documentation sync."""
    report = create_sync_report(project_path, base_branch)

    # Organize plans if auto_mark is enabled
    if auto_mark:
        print("Organizing plan files..." + (" [DRY RUN]" if dry_run else ""))
        organize_result = organize_plans(project_path, report["plan_status"], dry_run)
        report["actions_taken"].append({
            "action": "organize_plans",
            "result": organize_result
        })

        # Add file movements to report
        if organize_result["files_moved"]:
            report["files_moved"] = organize_result["files_moved"]

    # Collect actions needed
    plan_summary = report["plan_status"]["summary"]
    if plan_summary["implemented"] > 0:
        report["actions_needed"].append({
            "type": "review",
            "description": f"{plan_summary['implemented']} plans marked as implemented - review and archive if needed"
        })

    if report["claude_md_updates"]["updates_needed"]:
        report["actions_needed"].append({
            "type": "update_claude_md",
            "description": f"Update CLAUDE.md sections: {', '.join(report['claude_md_updates']['updates_needed'])}"
        })

    return report


def print_report(report: dict):
    """Print a formatted report."""
    print(f"\n{'='*70}")
    print(f"DOCUMENTATION SYNC REPORT")
    print(f"{'='*70}")
    print(f"Timestamp: {report['timestamp']}")
    print(f"Project: {report['project_path']}")

    # Plan status
    print(f"\n{'-'*70}")
    print("PLAN IMPLEMENTATION STATUS")
    print(f"{'-'*70}")
    summary = report["plan_status"]["summary"]
    print(f"  Total:       {summary['total']}")
    print(f"  Implemented: {summary['implemented']} (DONE)")
    print(f"  In Progress: {summary['in_progress']} (WIP)")
    print(f"  Not Started: {summary['not_started']} (TODO)")

    # List implemented plans
    implemented = [p for p in report["plan_status"]["plans"] if p["status"] == "implemented"]
    if implemented:
        print("\n  Implemented Plans:")
        for plan in implemented:
            print(f"    [DONE] {plan['plan']}")

    # Show file movements if any
    if report.get("files_moved"):
        print(f"\n{'-'*70}")
        print("FILE MOVEMENTS:")
        print(f"{'-'*70}")
        for move in report["files_moved"]:
            dry_label = " [DRY RUN]" if move.get("dry_run") else ""
            print(f"  MOVE{dry_label}: {move['file']}")
            print(f"        → {move['to']}")

    # CLAUDE.md updates
    print(f"\n{'-'*70}")
    print("CLAUDE.MD UPDATES NEEDED")
    print(f"{'-'*70}")
    updates = report["claude_md_updates"]
    if updates["updates_needed"]:
        for section in updates["updates_needed"]:
            print(f"  - {section}")

        print("\n  Details:")
        for key, detail in updates["details"].items():
            print(f"\n  [{detail['section']}]")
            print(f"    {detail['action']}:")
            for item in detail["items"][:3]:
                print(f"      - {item}")
            if len(detail["items"]) > 3:
                print(f"      ... and {len(detail['items']) - 3} more")
    else:
        print("  No updates needed")

    # Actions
    print(f"\n{'-'*70}")
    print("RECOMMENDED ACTIONS")
    print(f"{'-'*70}")
    if report["actions_needed"]:
        for i, action in enumerate(report["actions_needed"], 1):
            print(f"  {i}. [{action['type'].upper()}] {action['description']}")
    else:
        print("  No actions needed")

    print(f"\n{'='*70}\n")


def main():
    parser = argparse.ArgumentParser(description="Sync documentation with codebase")
    parser.add_argument("project_path", help="Path to project root")
    parser.add_argument("--base-branch", default="main", help="Base branch for comparison")
    parser.add_argument("--auto-mark", action="store_true", help="Automatically mark plans")
    parser.add_argument("--dry-run", action="store_true", help="Don't make any changes")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--trigger", choices=["pr", "push", "merge", "manual"],
                       default="manual", help="What triggered this sync")

    args = parser.parse_args()

    print(f"Running docs-sync (trigger: {args.trigger})...")

    report = run_sync(
        args.project_path,
        args.base_branch,
        args.auto_mark,
        args.dry_run
    )

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print_report(report)

    # Exit with error code if there are actions needed
    if report["actions_needed"]:
        sys.exit(1)
    sys.exit(0)


if __name__ == "__main__":
    main()
