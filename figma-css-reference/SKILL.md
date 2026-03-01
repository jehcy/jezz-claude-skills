---
name: figma-css-reference
description: >
  Comprehensive Figma-to-HTML/CSS naming reference providing complete property mappings between
  Figma design terminology and web development equivalents. Automatically triggers as additional
  context when using Figma Console MCP tools (mcp__figma-console-local__*),
  Figma Desktop MCP tools (mcp__plugin_figma_figma-desktop__*), or Figma Cloud MCP tools
  (mcp__claude_ai_Figma_Console__*). Use when: (1) Translating Figma designs to CSS/HTML code,
  (2) Setting Figma auto layout properties via MCP (hug, fill, fixed, gaps, padding),
  (3) Mapping Figma node properties to CSS equivalents, (4) Creating or modifying Figma frames
  with correct sizing/layout terminology, (5) Implementing Figma designs in code,
  (6) Any Figma MCP tool usage that involves layout, sizing, spacing, typography, effects,
  fills, strokes, or positioning.
---

# Figma ↔ CSS/HTML Reference

Use the complete property mapping in [references/figma-to-css.md](references/figma-to-css.md) when translating between Figma and CSS/HTML.

## Quick Lookup — Most Common Mappings

| Figma | CSS/HTML |
|---|---|
| Frame | `<div>` with `display: flex` |
| Auto Layout | `display: flex` |
| Hug contents | `width/height: auto` / `fit-content` |
| Fill container | `flex: 1` / `width: 100%` / `stretch` |
| Fixed | Explicit pixel value (e.g. `320px`) |
| Gap between | `gap` |
| Padding | `padding` |
| Space between (auto) | `justify-content: space-between` |
| Wrap | `flex-wrap: wrap` |
| Clip content | `overflow: hidden` |
| Absolute position | `position: absolute` |
| Constraints | `top/right/bottom/left` |
| Vertical ↓ | `flex-direction: column` |
| Horizontal → | `flex-direction: row` |

## When to Read Full Reference

Read [references/figma-to-css.md](references/figma-to-css.md) for:
- Complete sizing mode rules (min/max width/height)
- All alignment mappings (primary axis, cross axis, individual child, wrap)
- Grid layout translations
- Fill/stroke/border details (inside, outside, center, dashed)
- Full typography mapping (weights, spacing, truncation, OpenType)
- All blend modes and effects (shadows, blur, backdrop)
- Positioning and constraints (center, scale, stretch)
- Prototyping → CSS interaction mappings
- Figma-only concepts with no CSS equivalent
