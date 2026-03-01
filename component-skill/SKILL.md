---
name: component-skill
description: >
  Enforces component-driven architecture when writing markup — planning, building, creating,
  or implementing any HTML/JSX/TSX elements. Always active whenever markup or components are
  written or modified. Triggers on: plan, build, create, implement, refactor, redesign — any
  time UI code is produced. Also triggers when using frontend-design skill, implementing Figma
  designs, or creating/editing pages, screens, components, or features.
  Forces a component-first planning phase before any code is written: audit existing components,
  plan which to reuse, identify what new components to create, and forbid inline styles and
  hardcoded values. Ensures consistent buttons, spacing, border-radius, colors, and typography
  across the entire app by mandating design token usage and reusable component composition.
---

# Component Skill

Enforce component-driven architecture for every page and screen. No page is built by writing markup directly — every page is assembled from reusable components styled exclusively with design tokens.

## Mandatory Workflow

**Execute these steps in order before writing any screen/page code.**

### Step 1: Component Audit

Before writing a single line, inventory what the page needs and what already exists.

1. Read `src/components/ui/` to list all shared primitives (GlassCard, GlassButton, GlassInput, GlassPill, IconButton, SectionHeader, StatCard, AccentBarCard, EmptyState, ConfirmModal, Toast, StatusBadge, IconTextRow, StoryBubble, StoriesBar, etc.)
2. Read `src/components/icons/` for available icons (21 SVG components with size/color/filled props)
3. Check `src/components/{feature}/` for existing feature-scoped components that can be reused
4. Read `src/theme/colors.ts` to confirm available design tokens

Output a checklist:
```
REUSE: [list existing components that apply]
CREATE: [list new components needed, with proposed names and location]
TOKENS: [list which token categories are needed — colors, spacing, radii, typography, glass, gradient]
```

### Step 2: Component-First Plan

For every new component identified in Step 1:

1. **Name** — `PascalCase`, descriptive (e.g., `RewardClaimCard`, `TransactionRow`, `FilterChip`)
2. **Location** — Shared primitive → `src/components/ui/`. Feature-scoped → `src/components/{feature}/`
3. **Props interface** — Define typed props. Provide variants via props, not duplicate components
4. **Token usage** — Map every visual property to a design token (no magic numbers)

Produce a brief component plan before writing code:
```
Component: FilterChip
Location: src/components/ui/FilterChip.tsx
Props: { label: string; active?: boolean; onPress: () => void; icon?: React.ReactNode }
Tokens: colors.coreBlue (active bg), colors.textPrimary (label), radii.pill (border-radius), spacing.sm/md (padding)
Reuses: useScalePress hook for press animation
```

### Step 3: Build Components First, Then Assemble Screen

1. Create or update each new component as a standalone file with its own `StyleSheet.create`
2. Export from the appropriate barrel (`src/components/ui/index.ts` for shared, or direct import for feature-scoped)
3. Only after all components exist, build the screen by composing them

## Absolute Rules (Non-Negotiable)

### No Inline Styles

```tsx
// FORBIDDEN
<View style={{ padding: 16, borderRadius: 12, backgroundColor: '#1F8EE7' }}>

// REQUIRED
<View style={styles.container}>
// ...
const styles = StyleSheet.create({
  container: { padding: spacing.md, borderRadius: radii.md, backgroundColor: colors.coreBlue }
});
```

### No Hardcoded Values

Every color, spacing, radius, font size, and shadow MUST come from `src/theme/colors.ts` tokens.

```tsx
// FORBIDDEN
fontSize: 14, color: '#6B7280', marginBottom: 8, borderRadius: 12

// REQUIRED
fontSize: typography.bodyMd.size, color: colors.textSecondary, marginBottom: spacing.sm, borderRadius: radii.md
```

### No Duplicate Components

Before creating a button, card, input, modal, badge, or pill — check `src/components/ui/` first. If an existing component covers 80%+ of the need, extend it with a prop variant instead of creating a new one.

### No Monolithic Screens

A screen file must NOT contain component-level markup mixed with screen layout. Extract repeating or self-contained UI into its own component file.

**Maximum inline complexity**: If a section of JSX exceeds ~40 lines or is used more than once, extract it.

### className is Semantic Only

`className` is exclusively for semantic identifiers (`c-screen-name`, `c-component-name`), never for Tailwind utilities or styling.

## Design Token Quick Reference

Import everything from `@/theme/colors`:

| Category | Import | Examples |
|----------|--------|----------|
| Colors | `colors` | `colors.coreBlue`, `colors.textPrimary`, `colors.teal` |
| On-gradient | `onGradient` | `onGradient.textPrimary`, `onGradient.icon` |
| State | `state` | `state.error`, `state.success`, `state.disabled` |
| Glass | `glass`, `glassBg`, `glassShadow`, `glowShadow`, `glassIcon` | `glass.card`, `glassShadow()` |
| Gradient | `gradient` | `gradient.colors`, `gradient.locations` |
| Spacing | `spacing` | `spacing.xs(4)`, `spacing.sm(8)`, `spacing.md(16)`, `spacing.lg(24)`, `spacing.xl(32)` |
| Radii | `radii` | `radii.sm(8)`, `radii.md(12)`, `radii.lg(16)`, `radii.pill(9999)` |
| Typography | `typography` | `typography.bodyMd`, `typography.headlineLg`, `typography.displayLg` |

## Component Inventory

For the full list of existing reusable components, their props, and usage patterns, see [references/component-inventory.md](references/component-inventory.md). **Read this file during Step 1** of every page build.

## Screen Assembly Pattern

Every screen follows this composition:

```tsx
import { colors, gradient, spacing, typography } from '@/theme/colors';
import { GlassCard, GlassButton, SectionHeader } from '@/components/ui';
import { FeatureSpecificComponent } from '@/components/{feature}/FeatureSpecificComponent';

export function MyScreen() {
  // Hooks, store selectors, animations...
  return (
    <View className="c-my-screen" style={styles.container}>
      {/* Background */}
      {/* Header section — composed from components */}
      {/* Content sections — each a component or composed from components */}
      {/* Actions — GlassButton, not raw Pressable with inline styles */}
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, backgroundColor: colors.surfaceInput },
  // All styles here, all using tokens
});
```

## Validation Checklist

Before marking a page complete, verify:

- [ ] Every visual value traces to a design token (no hex codes, no magic numbers in StyleSheet)
- [ ] Every reusable UI piece is a separate component file with typed props
- [ ] Root element has `className="c-{name}"` as first prop
- [ ] No inline `style={{...}}` objects (except animated values from `useAnimatedStyle`)
- [ ] Existing `src/components/ui/` primitives reused where applicable
- [ ] New shared components exported from barrel file
- [ ] All images have descriptive `accessibilityLabel`
- [ ] WCAG contrast rules followed (no teal text on light BG, no white text on light BG)
