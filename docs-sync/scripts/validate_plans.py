#!/usr/bin/env python3
"""
Validates plan implementation status by checking if corresponding pages/components exist.
Outputs a JSON report of plan status.
"""

import os
import sys
import json
import re
from pathlib import Path
from datetime import datetime

# Plan to implementation mapping
PLAN_MAPPINGS = {
    "Ticketing_Page_Implementation_Plan.md": {
        "pages": ["src/app/(ticketing)/ticketing"],
        "components": ["src/components/pages/ticketing"],
        "key_files": ["src/app/(ticketing)/ticketing/page.tsx"]
    },
    "customer-management-plan.md": {
        "pages": ["src/app/(customers)/customers"],
        "components": ["src/components/pages/customers"],
        "key_files": ["src/app/(customers)/customers/page.tsx"]
    },
    "Cash_Drawer_Management_Plan.md": {
        "pages": ["src/app/(cash-drawers)/cash-drawers"],
        "components": ["src/components/pages/cash-drawers"],
        "key_files": ["src/app/(cash-drawers)/cash-drawers/page.tsx"]
    },
    "containers-page-plan.md": {
        "pages": ["src/app/(containers)/containers"],
        "components": ["src/components/pages/containers"],
        "key_files": ["src/app/(containers)/containers/page.tsx"]
    },
    "pricing-management-page.md": {
        "pages": ["src/app/(pricing-management)/pricing-management"],
        "components": ["src/components/pages/pricing-management"],
        "key_files": ["src/app/(pricing-management)/pricing-management/page.tsx"]
    },
    "loyalty-program-management-page.md": {
        "pages": ["src/app/(loyalty-program)/loyalty-program"],
        "components": ["src/components/pages/loyalty-program"],
        "key_files": ["src/app/(loyalty-program)/loyalty-program/page.tsx"]
    },
    "incentives-promotions-page-plan.md": {
        "pages": ["src/app/(incentives)/incentives"],
        "components": ["src/components/pages/incentives"],
        "key_files": ["src/app/(incentives)/incentives/page.tsx"]
    },
    "audit-inspections-page-plan.md": {
        "pages": ["src/app/(audit-inspections)/audit"],
        "components": ["src/components/pages/audit"],
        "key_files": ["src/app/(audit-inspections)/audit/page.tsx"]
    },
    "audit-inspections-implementation-plan.md": {
        "pages": ["src/app/(audit-inspections)/audit"],
        "components": ["src/components/pages/audit"],
        "key_files": ["src/app/(audit-inspections)/audit/page.tsx"]
    },
    "audit-inspections-completion-plan.md": {
        "pages": ["src/app/(audit-inspections)/audit"],
        "components": ["src/components/pages/audit"],
        "key_files": ["src/app/(audit-inspections)/audit/page.tsx"]
    },
    "reporting-page-plan.md": {
        "pages": ["src/app/(reporting)/reporting"],
        "components": ["src/components/pages/reporting"],
        "key_files": ["src/app/(reporting)/reporting/page.tsx"]
    },
    "admin-page-plan.md": {
        "pages": ["src/app/(admin)/admin"],
        "components": ["src/components/pages/admin"],
        "key_files": []
    },
    "center-admin-page-plan.md": {
        "pages": ["src/app/(center-admin)/center-admin"],
        "components": ["src/components/pages/center-admin"],
        "key_files": []
    },
    "settings-page-plan.md": {
        "pages": ["src/app/(settings)/settings"],
        "components": ["src/components/pages/settings"],
        "key_files": []
    },
    "handoff-page-plan.md": {
        "pages": ["src/app/(handoff)/handoff"],
        "components": ["src/components/pages/handoff"],
        "key_files": []
    },
    "refactor-hardcoded-styles-to-variables.md": {
        "pages": [],
        "components": [],
        "key_files": ["src/styles/theme.css"]
    }
}


def check_path_exists(base_path: str, relative_path: str) -> bool:
    """Check if a path exists relative to base path."""
    full_path = os.path.join(base_path, relative_path)
    return os.path.exists(full_path)


def count_files_in_dir(base_path: str, relative_path: str) -> int:
    """Count files in a directory."""
    full_path = os.path.join(base_path, relative_path)
    if not os.path.exists(full_path):
        return 0
    if os.path.isfile(full_path):
        return 1
    count = 0
    for root, dirs, files in os.walk(full_path):
        count += len([f for f in files if f.endswith(('.tsx', '.ts', '.jsx', '.js'))])
    return count


def check_plan_implementation(base_path: str, plan_name: str, mapping: dict) -> dict:
    """Check implementation status of a plan."""
    result = {
        "plan": plan_name,
        "status": "not_started",
        "pages_exist": False,
        "components_exist": False,
        "key_files_exist": False,
        "page_count": 0,
        "component_count": 0,
        "details": []
    }

    # Check pages
    for page_path in mapping.get("pages", []):
        if check_path_exists(base_path, page_path):
            result["pages_exist"] = True
            result["page_count"] = count_files_in_dir(base_path, page_path)
            result["details"].append(f"Page exists: {page_path} ({result['page_count']} files)")

    # Check components
    for comp_path in mapping.get("components", []):
        if check_path_exists(base_path, comp_path):
            result["components_exist"] = True
            result["component_count"] = count_files_in_dir(base_path, comp_path)
            result["details"].append(f"Components exist: {comp_path} ({result['component_count']} files)")

    # Check key files
    key_files_found = 0
    for key_file in mapping.get("key_files", []):
        if check_path_exists(base_path, key_file):
            key_files_found += 1
            result["details"].append(f"Key file exists: {key_file}")

    if mapping.get("key_files"):
        result["key_files_exist"] = key_files_found == len(mapping["key_files"])
    else:
        result["key_files_exist"] = True  # No key files required

    # Determine overall status
    total_score = 0
    if result["pages_exist"]:
        total_score += 1
    if result["components_exist"]:
        total_score += 1
    if result["key_files_exist"]:
        total_score += 1

    if total_score == 3 or (total_score >= 2 and result["component_count"] >= 5):
        result["status"] = "implemented"
    elif total_score >= 1:
        result["status"] = "in_progress"
    else:
        result["status"] = "not_started"

    return result


# Plan folder structure
PLAN_FOLDERS = {
    "not_started": "plans/todo",
    "in_progress": "plans/in-progress",
    "implemented": "plans/completed"
}


def validate_all_plans(project_path: str, plans_dir: str = "plans") -> dict:
    """Validate all plans in the project, scanning all status folders."""
    plans_path = os.path.join(project_path, plans_dir)

    if not os.path.exists(plans_path):
        return {"error": f"Plans directory not found: {plans_path}"}

    results = {
        "timestamp": datetime.now().isoformat(),
        "project_path": project_path,
        "plans": [],
        "summary": {
            "total": 0,
            "implemented": 0,
            "in_progress": 0,
            "not_started": 0
        }
    }

    # Folders to scan (root plans + status subfolders)
    folders_to_scan = [
        (plans_path, None),  # Root plans folder, no current status
        (os.path.join(plans_path, "todo"), "not_started"),
        (os.path.join(plans_path, "in-progress"), "in_progress"),
        (os.path.join(plans_path, "completed"), "implemented")
    ]

    for folder_path, current_folder_status in folders_to_scan:
        if not os.path.exists(folder_path):
            continue

        # Get all .md files in this folder (not recursive)
        plan_files = [f for f in os.listdir(folder_path)
                      if f.endswith('.md') and os.path.isfile(os.path.join(folder_path, f))]

        for plan_file in plan_files:
            mapping = PLAN_MAPPINGS.get(plan_file, {
                "pages": [],
                "components": [],
                "key_files": []
            })

            plan_result = check_plan_implementation(project_path, plan_file, mapping)
            plan_result["current_folder"] = current_folder_status
            plan_result["file_path"] = os.path.join(folder_path, plan_file)

            # Determine if file needs to be moved
            if current_folder_status and current_folder_status != plan_result["status"]:
                plan_result["needs_move"] = True
                plan_result["target_folder"] = PLAN_FOLDERS[plan_result["status"]]
            else:
                plan_result["needs_move"] = current_folder_status is None  # Root folder files always need organizing
                if plan_result["needs_move"]:
                    plan_result["target_folder"] = PLAN_FOLDERS[plan_result["status"]]

            results["plans"].append(plan_result)
            results["summary"]["total"] += 1
            results["summary"][plan_result["status"]] += 1

    return results


def main():
    if len(sys.argv) < 2:
        print("Usage: validate_plans.py <project_path> [--json]")
        sys.exit(1)

    project_path = sys.argv[1]
    output_json = "--json" in sys.argv

    results = validate_all_plans(project_path)

    if output_json:
        print(json.dumps(results, indent=2))
    else:
        print(f"\n{'='*60}")
        print(f"PLAN IMPLEMENTATION STATUS")
        print(f"{'='*60}")
        print(f"Timestamp: {results['timestamp']}")
        print(f"Project: {results['project_path']}")
        print(f"\nSummary:")
        print(f"  Total Plans: {results['summary']['total']}")
        print(f"  Implemented: {results['summary']['implemented']}")
        print(f"  In Progress: {results['summary']['in_progress']}")
        print(f"  Not Started: {results['summary']['not_started']}")
        print(f"\n{'-'*60}")

        for plan in sorted(results['plans'], key=lambda x: x['status']):
            status_icon = {
                "implemented": "[DONE]",
                "in_progress": "[WIP]",
                "not_started": "[TODO]"
            }.get(plan['status'], "[?]")

            print(f"\n{status_icon} {plan['plan']}")
            for detail in plan['details']:
                print(f"    - {detail}")


if __name__ == "__main__":
    main()
