#!/usr/bin/env python3
"""
Marks plan files as done by adding/updating a status badge and moving to appropriate folder.
Folder structure:
  - plans/todo        - Not started plans
  - plans/in-progress - Plans currently being implemented
  - plans/completed   - Fully implemented plans
"""

import os
import sys
import re
import shutil
from datetime import datetime
from pathlib import Path

# Status badges for plan files
STATUS_BADGES = {
    "implemented": "<!-- STATUS: IMPLEMENTED -->",
    "in_progress": "<!-- STATUS: IN_PROGRESS -->",
    "not_started": "<!-- STATUS: NOT_STARTED -->"
}

STATUS_DISPLAY = {
    "implemented": "> **Status:** Implemented",
    "in_progress": "> **Status:** In Progress",
    "not_started": "> **Status:** Not Started"
}

# Folder mapping
PLAN_FOLDERS = {
    "not_started": "plans/todo",
    "in_progress": "plans/in-progress",
    "implemented": "plans/completed"
}


def ensure_plan_folders(project_path: str) -> dict:
    """Create plan status folders if they don't exist."""
    created = []
    for status, folder in PLAN_FOLDERS.items():
        folder_path = os.path.join(project_path, folder)
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)
            created.append(folder)
    return created


def get_current_status(content: str) -> str:
    """Extract current status from file content."""
    for status, badge in STATUS_BADGES.items():
        if badge in content:
            return status
    return None


def update_plan_status(file_path: str, new_status: str, details: list = None) -> bool:
    """Update the status badge in a plan file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        current_status = get_current_status(content)

        # Remove existing status badges and display
        for badge in STATUS_BADGES.values():
            content = content.replace(badge + "\n", "")
            content = content.replace(badge, "")

        for display in STATUS_DISPLAY.values():
            content = re.sub(r'> \*\*Status:\*\* .*\n?', '', content)

        # Remove existing implementation details block
        content = re.sub(
            r'<!-- IMPLEMENTATION_DETAILS_START -->.*?<!-- IMPLEMENTATION_DETAILS_END -->\n?',
            '',
            content,
            flags=re.DOTALL
        )

        # Remove existing completion date
        content = re.sub(r'> \*\*Completed:\*\* .*\n?', '', content)

        # Clean up multiple newlines at start
        content = content.lstrip('\n')

        # Build new header
        new_header = STATUS_BADGES[new_status] + "\n"
        new_header += STATUS_DISPLAY[new_status] + "\n"

        if details and new_status == "implemented":
            new_header += f"> **Completed:** {datetime.now().strftime('%Y-%m-%d')}\n"
            new_header += "\n<!-- IMPLEMENTATION_DETAILS_START -->\n"
            new_header += "**Implementation Details:**\n"
            for detail in details:
                new_header += f"- {detail}\n"
            new_header += "<!-- IMPLEMENTATION_DETAILS_END -->\n"

        new_header += "\n"

        # Add new header
        new_content = new_header + content

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(new_content)

        return True

    except Exception as e:
        print(f"Error updating {file_path}: {e}")
        return False


def move_plan_file(file_path: str, project_path: str, target_status: str) -> dict:
    """Move a plan file to the appropriate status folder."""
    target_folder = os.path.join(project_path, PLAN_FOLDERS[target_status])
    filename = os.path.basename(file_path)
    target_path = os.path.join(target_folder, filename)

    # Don't move if already in correct location
    if os.path.normpath(file_path) == os.path.normpath(target_path):
        return {"moved": False, "reason": "Already in correct folder"}

    # Check if target already exists
    if os.path.exists(target_path):
        return {"moved": False, "reason": f"File already exists in {target_folder}"}

    try:
        shutil.move(file_path, target_path)
        return {
            "moved": True,
            "from": file_path,
            "to": target_path
        }
    except Exception as e:
        return {"moved": False, "reason": str(e)}


def organize_plans(project_path: str, validation_results: dict, dry_run: bool = False) -> dict:
    """Organize plan files into status folders based on validation results."""
    results = {
        "folders_created": [],
        "files_moved": [],
        "files_updated": [],
        "skipped": [],
        "errors": []
    }

    # Ensure folders exist
    if not dry_run:
        results["folders_created"] = ensure_plan_folders(project_path)

    for plan in validation_results.get("plans", []):
        file_path = plan.get("file_path")
        if not file_path or not os.path.exists(file_path):
            results["errors"].append(f"File not found: {plan.get('plan', 'unknown')}")
            continue

        new_status = plan["status"]
        needs_move = plan.get("needs_move", False)
        target_folder = plan.get("target_folder")

        # Update status badge in file
        if not dry_run:
            if update_plan_status(file_path, new_status, plan.get("details", [])):
                results["files_updated"].append({
                    "file": plan["plan"],
                    "status": new_status
                })

        # Move file if needed
        if needs_move and target_folder:
            if dry_run:
                results["files_moved"].append({
                    "file": plan["plan"],
                    "from": os.path.dirname(file_path),
                    "to": target_folder,
                    "dry_run": True
                })
            else:
                move_result = move_plan_file(file_path, project_path, new_status)
                if move_result.get("moved"):
                    results["files_moved"].append({
                        "file": plan["plan"],
                        "from": move_result["from"],
                        "to": move_result["to"]
                    })
                else:
                    results["skipped"].append({
                        "file": plan["plan"],
                        "reason": move_result.get("reason", "Unknown")
                    })
        else:
            results["skipped"].append({
                "file": plan["plan"],
                "reason": "Already in correct folder"
            })

    return results


def main():
    if len(sys.argv) < 2:
        print("Usage: mark_plans_done.py <project_path> [--dry-run]")
        sys.exit(1)

    project_path = sys.argv[1]
    dry_run = "--dry-run" in sys.argv

    # Import and run validation
    from validate_plans import validate_all_plans
    validation = validate_all_plans(project_path)

    if "error" in validation:
        print(f"Error: {validation['error']}")
        sys.exit(1)

    print(f"\n{'='*60}")
    print(f"ORGANIZING PLAN FILES")
    print(f"{'='*60}")

    if dry_run:
        print("\n[DRY RUN - No changes will be made]\n")

    # Organize plans
    results = organize_plans(project_path, validation, dry_run)

    # Print results
    if results["folders_created"]:
        print("\nFolders created:")
        for folder in results["folders_created"]:
            print(f"  + {folder}")

    print(f"\n{'-'*60}")
    print("FILE MOVEMENTS:")

    if results["files_moved"]:
        for move in results["files_moved"]:
            dry_label = " [DRY RUN]" if move.get("dry_run") else ""
            print(f"  MOVE{dry_label}: {move['file']}")
            print(f"        → {move['to']}")
    else:
        print("  No files need to be moved")

    if results["files_updated"]:
        print(f"\n{'-'*60}")
        print("STATUS UPDATES:")
        for update in results["files_updated"]:
            status_icon = {
                "implemented": "[DONE]",
                "in_progress": "[WIP]",
                "not_started": "[TODO]"
            }.get(update['status'], "[?]")
            print(f"  {status_icon} {update['file']}")

    print(f"\n{'='*60}")
    print(f"Summary:")
    print(f"  Files moved: {len(results['files_moved'])}")
    print(f"  Files updated: {len(results['files_updated'])}")
    print(f"  Skipped: {len(results['skipped'])}")
    if results["errors"]:
        print(f"  Errors: {len(results['errors'])}")
        for error in results["errors"]:
            print(f"    - {error}")


if __name__ == "__main__":
    main()
