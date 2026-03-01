---
name: debugger
description: "Systematic debugging for full-stack web apps using browser DevTools via Claude Chrome extension. Use when investigating frontend bugs, debugging API routes or network failures, analyzing console errors, tracing state/data flow issues, or when user reports something isn't working. Triggers on phrases like debug, not working, broken, error, investigate, why isn't, figure out why."
---

# Debugger

Systematic debugging workflow for full-stack web apps using browser automation.

## Workflow: Reproduce → Isolate → Diagnose → Fix → Verify

### Phase 1: Reproduce

1. Get browser context: `tabs_context_mcp` to see available tabs
2. Navigate to the issue location or ask user for URL
3. Take initial screenshot to document current state
4. Ask user to describe exact steps to reproduce

### Phase 2: Isolate

Gather evidence from multiple sources in parallel:

```
Console:     read_console_messages (pattern: "error|warn|fail")
Network:     read_network_requests (urlPattern: "/api/")
DOM:         read_page (filter: "interactive") or find specific elements
Screenshot:  computer action: "screenshot" to capture visual state
```

Key checks:
- **Console errors**: JavaScript exceptions, failed assertions, React errors
- **Network failures**: 4xx/5xx responses, failed fetches, CORS issues
- **DOM state**: Missing elements, wrong attributes, unexpected content

### Phase 3: Diagnose

Based on evidence, determine issue category:

| Category | Symptoms | Investigation |
|----------|----------|---------------|
| **Frontend** | Console errors, UI mismatch | Check component state, props, event handlers |
| **API** | Network 4xx/5xx, no response | Check route handler, request payload, auth |
| **Data** | Wrong content displayed | Check database query, data transformation |
| **State** | Stale/wrong UI state | Check hooks, context, re-render triggers |
| **Auth** | 401/403, redirect loops | Check session, tokens, middleware |

Use `javascript_tool` to inspect runtime state:
```javascript
// Check React component state (if React DevTools globals exist)
window.__REACT_DEVTOOLS_GLOBAL_HOOK__

// Check application state
window.__APP_STATE__ || localStorage.getItem('state')

// Check auth state
document.cookie
```

### Phase 4: Fix

1. Identify the root cause in code
2. Make targeted fix using Edit tool
3. Document what was changed and why

### Phase 5: Verify

1. Refresh page or re-navigate
2. Repeat reproduction steps
3. Confirm issue is resolved with screenshot
4. Check console/network for any new errors

## Quick Checks

When user reports vague issues, run these first:

```
1. Screenshot current state
2. Console errors (pattern: "error|exception|fail")
3. Network failures (look for red/failed requests)
4. Page accessibility snapshot
```

## Common Patterns

### "Page won't load"
1. Check network for failed requests
2. Check console for JS errors blocking render
3. Verify API responses contain expected data

### "Button doesn't work"
1. Find the button element
2. Check if click handler exists
3. Check console for errors on click
4. Verify network request fires (if applicable)

### "Data not showing"
1. Check network for API response
2. Verify response contains expected data
3. Check console for render errors
4. Inspect DOM for hidden/missing elements

### "Getting error message"
1. Screenshot the error
2. Search codebase for error text
3. Trace back to source of error
4. Check conditions that trigger it

## Browser Tools Reference

| Tool | Purpose |
|------|---------|
| `tabs_context_mcp` | Get current browser tabs |
| `computer screenshot` | Capture visual state |
| `read_console_messages` | Get console logs/errors |
| `read_network_requests` | Get API calls and responses |
| `read_page` | Get DOM/accessibility tree |
| `find` | Locate specific elements |
| `javascript_tool` | Execute JS to inspect state |
| `navigate` | Go to specific URL |
