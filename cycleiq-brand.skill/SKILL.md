---
name: cycleiq-brand
description: Applies CycleIQ's official brand colors, typography, and design system to UI components. Use when styling CycleIQ interfaces, creating new components, ensuring brand consistency, or when the user asks about CycleIQ styling, colors, or design patterns.
---

# CycleIQ Brand Guidelines

Apply these guidelines when building UI components for CycleIQ.

## Brand Colors

### Primary Brand (Blue)

| Token | Hex | Tailwind Class |
|-------|-----|----------------|
| brand-500 | `#0D67F7` | `bg-brand-500`, `text-brand-500` |
| brand-600 | `#0A52C6` | `bg-brand-600`, `text-brand-600` |
| brand-700 | `#08429E` | `bg-brand-700` |

Full scale: brand-25 → brand-950

### Accent (Teal)

| Token | Hex | Tailwind Class |
|-------|-----|----------------|
| accent-500 | `#19DAAA` | `bg-accent-500`, `text-accent-500` |
| accent-600 | `#14AF88` | `bg-accent-600` |

Full scale: accent-25 → accent-950

### CTA Gradient

```css
background: linear-gradient(90deg, var(--color-brand-500) 0%, var(--color-accent-500) 100%);
```

Tailwind: Use `bg-gradient-to-r from-brand-500 to-accent-500`

### State Colors

| State | Token | Usage |
|-------|-------|-------|
| Error | `error-500` `#F04438` | Validation errors, destructive actions |
| Warning | `warning-500` `#F79009` | Caution states |
| Success | `success-500` `#17B26A` | Confirmations, positive states |

## Typography

**Font Family:** Inter (with fallbacks: -apple-system, Segoe UI, Roboto, Arial)

```css
font-family: var(--font-body);
```

### Size Scale

| Token | Size | Line Height | Usage |
|-------|------|-------------|-------|
| text-xs | 12px | 18px | Labels, captions |
| text-sm | 14px | 20px | Secondary text |
| text-md | 16px | 24px | Body text |
| text-lg | 18px | 28px | Emphasis |
| text-xl | 20px | 30px | Subheadings |
| text-display-xs | 24px | 32px | Section headers |
| text-display-sm | 30px | 38px | Page titles |
| text-display-md | 36px | 44px | Hero text |

## Spacing & Layout

**Max container width:** 1280px (`--max-width-container`)

### Border Radius

| Token | Value | Usage |
|-------|-------|-------|
| radius-sm | 4px | Inputs, small buttons |
| radius-md | 6px | Cards, buttons |
| radius-lg | 8px | Modals, larger cards |
| radius-xl | 12px | Feature cards |
| radius-2xl | 16px | Hero sections |
| radius-full | 9999px | Pills, avatars |

## Shadows

| Token | Usage |
|-------|-------|
| shadow-xs | Subtle depth for inputs |
| shadow-sm | Buttons, cards |
| shadow-md | Dropdowns, popovers |
| shadow-lg | Modals, dialogs |
| shadow-xl | Large overlays |

## Semantic Colors

### Text

| Token | Light Mode | Dark Mode | Usage |
|-------|------------|-----------|-------|
| text-primary | gray-900 | gray-50 | Primary content |
| text-secondary | gray-700 | gray-300 | Secondary content |
| text-tertiary | gray-600 | gray-400 | Tertiary content |
| text-quaternary | gray-500 | gray-400 | Muted content |

### Backgrounds

| Token | Light Mode | Dark Mode | Usage |
|-------|------------|-----------|-------|
| bg-primary | white | gray-950 | Main background |
| bg-secondary | gray-50 | gray-900 | Cards, sections |
| bg-tertiary | gray-100 | gray-800 | Nested elements |
| bg-brand-solid | brand-600 | brand-600 | Primary buttons |

### Borders

| Token | Light Mode | Dark Mode |
|-------|------------|-----------|
| border-primary | gray-300 | gray-700 |
| border-secondary | gray-200 | gray-800 |
| border-brand | brand-500 | brand-400 |

## Dark Mode

Apply dark mode via `.dark-mode` class on root element.

All semantic tokens automatically adapt. Use Tailwind's `dark:` variant:

```jsx
<div className="bg-primary dark:bg-gray-950">
```

## Component Patterns

### Primary Button

```jsx
<button className="bg-brand-solid hover:bg-brand-solid_hover text-white px-4 py-2 rounded-md shadow-sm">
  Action
</button>
```

### Gradient CTA Button

```jsx
<button className="bg-gradient-to-r from-brand-500 to-accent-500 hover:from-brand-600 hover:to-accent-600 text-white px-6 py-3 rounded-lg font-semibold">
  Get Started
</button>
```

### Card

```jsx
<div className="bg-primary border border-secondary rounded-xl shadow-sm p-6">
  {/* content */}
</div>
```

### Input

```jsx
<input className="w-full px-3 py-2 border border-primary rounded-md focus:ring-2 focus:ring-brand-500 focus:border-brand-500" />
```

### Focus Ring

```css
outline: 2px solid var(--color-focus-ring); /* brand-500 */
outline-offset: 2px;
```

## Logo

The CycleIQ logo is bundled at `assets/logo.svg`.

**Composition:** Three-part design using:
- Teal `#19DAAA` (top path)
- Blue `#0D67F7` (bottom path)
- Cyan `#26A9DB` (center connector)

**Usage:** Reference the logo file when including the CycleIQ brand mark in UI.

## Quick Reference

| Element | Value |
|---------|-------|
| Primary Color | `#0D67F7` (brand-500) |
| Accent Color | `#19DAAA` (accent-500) |
| Font | Inter |
| Border Radius (default) | 6px (radius-md) |
| Focus Ring | brand-500 |
| Dark Mode Class | `.dark-mode` |
