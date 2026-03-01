---
name: qa-tester
description: >
  QA testing skill using Claude Chrome extension for browser automation. Use when testing new implementations, refactors, page changes, or file changes. Validates UI rendering, user flows, error handling, and logic correctness. Triggers on: "test this page", "QA the changes", "validate the implementation", "check for errors", "test user flow", "verify the fix", "run QA", or after implementing features.
---

# QA Tester

Automated QA testing using Claude Chrome extension for browser-based validation.

## Quick Start

1. Get browser context: `tabs_context_mcp` (createIfEmpty: true)
2. Navigate to target: `navigate` to localhost or staging URL
3. Take screenshot: `computer` with action: "screenshot"
4. Read page structure: `read_page` for accessibility tree
5. Execute test scenarios
6. Report findings

## Testing Workflow

### Phase 1: Setup

```
1. Call tabs_context_mcp to get/create tab
2. Navigate to the page being tested (usually http://localhost:3000/...)
3. Take initial screenshot for baseline
4. Read page with read_page to understand structure
```

### Phase 2: Visual Validation

Check for:
- Page renders without blank/broken state
- Components display correctly (no missing elements)
- Layout matches expected design
- No console errors (use read_console_messages with pattern: "error|Error|ERROR")
- Images/assets load properly
- Text is readable (no truncation, overflow issues)

### Phase 3: Interactive Testing

Test interactions:
- Click buttons/links with `computer` (action: "left_click")
- Fill forms with `form_input`
- Submit forms and verify responses
- Test navigation flows
- Verify modals/dialogs open/close
- Check dropdown/select behavior

### Phase 4: User Flow Validation

For each critical path:
1. Document the expected flow
2. Execute each step
3. Screenshot after each action
4. Verify state changes
5. Check for error handling

### Phase 5: Error Scenario Testing

Test edge cases:
- Empty states
- Invalid input handling
- Network error responses (check read_network_requests)
- Missing data scenarios
- Permission denied states

## Common Test Patterns

### Page Load Test
```
1. navigate to URL
2. wait 2 seconds
3. screenshot
4. read_console_messages (pattern: "error|Error|fail|Fail")
5. read_page to verify elements exist
```

### Form Submission Test
```
1. find form inputs
2. form_input for each field
3. find submit button
4. left_click submit
5. wait for response
6. verify success/error state
```

### Navigation Flow Test
```
1. screenshot initial state
2. find navigation element
3. left_click
4. wait for page load
5. screenshot new state
6. verify URL changed
7. verify content updated
```

### API Response Validation
```
1. Trigger action that calls API
2. read_network_requests (urlPattern: "/api/")
3. Check response status codes
4. Verify data in UI matches API response
```

## Reporting Format

After testing, report:

```markdown
## QA Test Report

**Page/Feature**: [name]
**URL**: [tested URL]
**Date**: [timestamp]

### Tests Performed
- [ ] Visual rendering
- [ ] Console errors check
- [ ] Network requests check
- [ ] Interactive elements
- [ ] User flow validation

### Issues Found
1. **[Severity]** [Description]
   - Steps to reproduce
   - Expected behavior
   - Actual behavior
   - Screenshot reference

### Passed Checks
- [List of passing validations]

### Recommendations
- [Any suggested improvements]
```

## Severity Levels

- **Critical**: Blocks user, crashes app, data loss
- **High**: Major feature broken, significant UX issue
- **Medium**: Feature partially works, workaround exists
- **Low**: Minor visual issue, edge case

## Console Error Patterns

Watch for:
- React hydration errors
- Undefined/null reference errors
- Network request failures
- Missing dependency warnings
- TypeScript runtime errors

## Network Request Validation

Check:
- API calls return 200/201
- No 404/500 errors
- Response times reasonable
- Correct endpoints called
- Auth headers present

## VibeCodr-Specific Checks

For this project, validate:
- InstantDB queries resolve
- Auth state persists
- Real-time updates work
- Glass UI effects render
- Animations don't break layout
- Mobile responsiveness (use resize_window)

## Mobile Testing

```
1. resize_window (width: 375, height: 812) for iPhone
2. screenshot
3. Test touch interactions
4. Verify responsive layout
5. resize_window (width: 1280, height: 800) to restore
```

## Tips

- Always screenshot before and after actions
- Use descriptive names when reporting issues
- Check both light and dark mode if applicable
- Test with slow network (3G) for loading states
- Verify loading skeletons appear
- Test empty states with no data
