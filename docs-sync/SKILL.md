---
name: docs-sync
description: |
  Synchronizes project documentation by marking implemented plans as done and updating CLAUDE.md with codebase changes.

  **Triggers:**
  - When user creates a PR (`/pr`, `create pr`, `open pull request`)
  - When user pushes to origin (`git push`, `push to origin`, `push changes`)
  - When user merges to staging (`merge to staging`, `merged to staging`)
  - When user explicitly requests docs sync (`/docs-sync`, `sync docs`, `update documentation`)

  **What it does:**
  1. Validates /plans/*.md files against implemented code
  2. Marks plans as DONE, IN_PROGRESS, or TODO based on implementation status
  3. Analyzes git diff to identify CLAUDE.md updates needed
  4. Generates report of documentation actions required

  Use this skill to keep documentation in sync with the codebase, especially before PRs or after significant implementations.
---

# Documentation Sync Skill

Keeps `/plans/*.md` files and `CLAUDE.md` synchronized with the actual codebase implementation.

## Plan Folder Structure

Plans are automatically organized into status-based folders:

```
plans/
├── todo/           # Not started plans
├── in-progress/    # Plans currently being implemented
└── completed/      # Fully implemented plans
```

| Folder | Status | Description |
|--------|--------|-------------|
| `plans/todo/` | Not Started | No implementation found |
| `plans/in-progress/` | In Progress | Partial implementation |
| `plans/completed/` | Implemented | Fully implemented |

## Quick Reference

| Trigger | Action |
|---------|--------|
| PR creation | Validate plans + suggest CLAUDE.md updates |
| Push to origin | Check plan implementation status |
| Merge to staging | Full sync with auto-marking + file moves |
| Manual `/docs-sync` | Run full validation report |

## Workflow

### 1. Validate Plan Implementation

Run the validation script to check which plans are implemented:

```bash
python3 ~/.claude/skills/docs-sync/scripts/validate_plans.py /path/to/project
```

Output shows:
- `[DONE]` - Plan fully implemented (page + components exist)
- `[WIP]` - Plan partially implemented
- `[TODO]` - Plan not started

The script scans all folders: `plans/`, `plans/todo/`, `plans/in-progress/`, `plans/completed/`

### 2. Organize Plans into Folders

Automatically move plans to the correct status folder:

```bash
python3 ~/.claude/skills/docs-sync/scripts/mark_plans_done.py /path/to/project
```

This will:
1. Create `plans/todo/`, `plans/in-progress/`, `plans/completed/` if needed
2. Add status badges to each plan file
3. Move files to the appropriate folder based on implementation status

**Dry run** (see what would change without moving):
```bash
python3 ~/.claude/skills/docs-sync/scripts/mark_plans_done.py /path/to/project --dry-run
```

### 3. Analyze CLAUDE.md Updates

Detect what sections of CLAUDE.md need updating:

```bash
python3 ~/.claude/skills/docs-sync/scripts/analyze_changes.py /path/to/project --base-branch main
```

Detects:
- New pages/routes added
- New components created
- New hooks added
- New dependencies installed
- Structure changes

### 4. Full Sync (Recommended)

Run the orchestration script for complete sync:

```bash
python3 ~/.claude/skills/docs-sync/scripts/sync_docs.py /path/to/project --auto-mark --trigger pr
```

Options:
- `--auto-mark` - Automatically update plan status badges and move files
- `--dry-run` - Show what would change without modifying files
- `--trigger [pr|push|merge|manual]` - Indicate what triggered the sync
- `--json` - Output as JSON for programmatic use

## Plan Status Detection

Plans are marked based on these checks:

| Check | Weight | Description |
|-------|--------|-------------|
| Page exists | High | `src/app/(feature)/feature/page.tsx` |
| Components exist | Medium | `src/components/pages/feature/` |
| Key files exist | High | Feature-specific required files |

**Implemented**: Page + Components + Key files all exist → moves to `plans/completed/`
**In Progress**: Some but not all checks pass → moves to `plans/in-progress/`
**Not Started**: No implementation found → moves to `plans/todo/`

## Status Badges

Each plan file gets a status badge at the top:

```markdown
<!-- STATUS: IMPLEMENTED -->
> **Status:** Implemented
> **Completed:** 2025-01-09

<!-- IMPLEMENTATION_DETAILS_START -->
**Implementation Details:**
- Page exists: src/app/(feature)/feature (5 files)
- Components exist: src/components/pages/feature (12 files)
<!-- IMPLEMENTATION_DETAILS_END -->
```

## CLAUDE.md Update Detection

The skill detects changes requiring CLAUDE.md updates:

1. **App Directory Structure** - New route groups, pages
2. **Components Directory** - New shared/page components
3. **Custom Hooks** - New hooks in `/src/hooks/`
4. **Type Definitions** - New types in `/src/lib/types/`
5. **Key Libraries** - New dependencies in package.json

## Updating CLAUDE.md

When updates are detected, manually update these sections:

### For New Pages
Add to "App Directory Structure":
```markdown
├── (new-feature)/                  # New Feature route group
│   └── new-feature/                # /new-feature - Description
```

### For New Components
Add to "Components Directory Structure":
```markdown
│   ├── new-feature/                # New Feature page components
```

### For New Hooks
Document in "Other Directories" or create new hooks section.

### For New Dependencies
Add to "Key Libraries" section if significant.

## Integration with Git Hooks

To auto-run on git events, add to `.claude/hooks.json`:

```json
{
  "hooks": {
    "pre-push": {
      "command": "python3 ~/.claude/skills/docs-sync/scripts/sync_docs.py . --trigger push --auto-mark"
    }
  }
}
```

## Example Output

```
============================================================
ORGANIZING PLAN FILES
============================================================

Folders created:
  + plans/todo
  + plans/in-progress
  + plans/completed

------------------------------------------------------------
FILE MOVEMENTS:
  MOVE: pricing-management-page.md
        → plans/todo
  MOVE: Ticketing_Page_Implementation_Plan.md
        → plans/in-progress
  MOVE: audit-inspections-page-plan.md
        → plans/completed

------------------------------------------------------------
STATUS UPDATES:
  [DONE] audit-inspections-page-plan.md
  [WIP] Ticketing_Page_Implementation_Plan.md
  [TODO] pricing-management-page.md

============================================================
Summary:
  Files moved: 17
  Files updated: 17
  Skipped: 0
============================================================
```
