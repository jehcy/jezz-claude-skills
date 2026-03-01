---
name: class-name
description: >
  Enforce semantic class name identifiers on all HTML/JSX elements (sections, divs, wrappers,
  tables, images, components) when writing markup. The identifier class is always inserted FIRST
  before any other classes. Names are derived from content/context (e.g., header, footer, sidebar,
  main, wrapper). Component elements use a "c-" prefix (e.g., c-footer, c-navbar).
  Also enforces: NO inline CSS/styles — all styling must use variables, tokens, or named style
  objects (StyleSheet.create, CSS variables, theme tokens). Hardcoded values (colors, spacing,
  font sizes, border-radius) are forbidden; use or create variables instead.
  Triggers on: plan, build, create, implement — any time markup or components are written or modified.
---

# Class Name Identifiers

Add a semantic identifier class as the **first class** on every significant HTML/JSX element.

## Rules

1. **Position**: Identifier class is always FIRST, before any utility/styling classes.
2. **Naming**: Derive the name from element content or purpose — `header`, `footer`, `main`, `sidebar`, `hero`, `nav`, `card-list`, `search-bar`, `cta-section`, etc.
3. **Component prefix**: When the element IS a component (or the root element of a component), prefix with `c-` — `c-footer`, `c-navbar`, `c-coupon-card`, `c-profile-header`.
4. **Scope**: Apply to sections, divs, wrappers, tables, images, nav, aside, main, article, form containers — any element that groups or wraps content.
5. **Images — class name**: When inserting an `<img>`, `<Image>`, or any image element, read/analyze the image to understand its content, then derive a contextual class name from what the image depicts (e.g., a photo of a coffee shop → `coffee-shop-image`, a user avatar → `user-avatar-image`).
6. **Images — alt text (required)**: Every image element MUST include a descriptive `alt` attribute. The alt text must describe what the image shows based on its actual visual content — not generic placeholders like "image" or "photo". For decorative-only images, use `alt=""` with `aria-hidden="true"`.

## No Inline CSS / No Hardcoded Values

All styling MUST use variables, tokens, or named style objects. Never write raw values directly on elements unless the user explicitly asks for inline styles.

### Rules

1. **No inline `style={{...}}` objects** — Use `StyleSheet.create`, CSS classes, or theme tokens instead. The only exception is dynamic animated values (e.g., from `useAnimatedStyle`).
2. **No hardcoded colors** — Use color variables/tokens (`colors.coreBlue`, `var(--primary)`, `theme.colors.blue`). If no variable exists, create one first.
3. **No hardcoded spacing** — Use spacing tokens (`spacing.md`, `var(--spacing-md)`, `gap-4`). If no token exists, create one.
4. **No hardcoded radii** — Use radius tokens (`radii.md`, `var(--radius-md)`, `rounded-lg`). If no token exists, create one.
5. **No hardcoded font sizes/weights** — Use typography tokens (`typography.bodyMd`, `var(--font-body)`, `text-sm`).
6. **Create variables when missing** — If the project's token/variable system doesn't have what you need, add the variable to the appropriate theme/token file first, then reference it.

### Examples

```tsx
// FORBIDDEN — inline style with hardcoded values
<View style={{ padding: 16, backgroundColor: '#1F8EE7', borderRadius: 12 }}>
<div style={{ color: '#333', fontSize: '14px', marginBottom: '8px' }}>

// CORRECT — React Native with StyleSheet + tokens
<View style={styles.container}>
const styles = StyleSheet.create({
  container: { padding: spacing.md, backgroundColor: colors.coreBlue, borderRadius: radii.md }
});

// CORRECT — Web with CSS variables or utility classes
<div className="card-body text-primary text-sm mb-2">
// or with CSS variables
.card-body { color: var(--text-primary); font-size: var(--font-sm); margin-bottom: var(--spacing-sm); }

// ALLOWED — dynamic animated values only
<Animated.View style={[styles.card, animatedStyle]}>
```

## Examples

### Plain HTML elements

```jsx
// CORRECT — identifier first
<section className="hero-section bg-blue-900 py-12">
<div className="card-list grid gap-4">
<header className="site-header flex items-center px-4">
<footer className="site-footer bg-gray-100 py-8">
<nav className="main-nav flex gap-2">
<aside className="filter-sidebar w-64">
<table className="transactions-table w-full">
<img className="banner-image w-full rounded" alt="Promotional banner showing weekend sale event" />
<div className="search-wrapper relative">
<main className="content-area flex-1 p-6">

// WRONG — missing identifier or identifier not first
<section className="bg-blue-900 py-12">
<div className="grid gap-4 card-list">

// WRONG — missing alt text or generic alt
<img className="hero-image w-full" />
<img className="hero-image w-full" alt="image" />
<img className="hero-image w-full" alt="photo" />
```

### Component root elements

```jsx
// Component: CouponCard
export function CouponCard() {
  return (
    <div className="c-coupon-card rounded-lg shadow p-4">
      <div className="coupon-header flex justify-between">
        <img className="coupon-image w-16 h-16 rounded" alt="20% off coupon for local coffee shop" />
      </div>
      <div className="coupon-body mt-2">
        ...
      </div>
    </div>
  );
}

// Component: ProfileHeader
export function ProfileHeader() {
  return (
    <header className="c-profile-header flex items-center gap-4 p-6">
      <img className="avatar-image w-20 h-20 rounded-full" alt="User profile photo" />
      <div className="user-info flex flex-col">
        ...
      </div>
    </header>
  );
}
```

### React Native / NativeWind

```tsx
// Component: FeedScreen
export function FeedScreen() {
  return (
    <View className="c-feed-screen flex-1 bg-white">
      <View className="feed-header px-4 py-2">
        ...
      </View>
      <ScrollView className="feed-list flex-1">
        ...
      </ScrollView>
    </View>
  );
}
```

## Quick Reference

| Element type | Naming pattern | Example |
|---|---|---|
| Page section | `{purpose}-section` | `hero-section`, `features-section` |
| Wrapper/container | `{content}-wrapper` | `search-wrapper`, `form-wrapper` |
| Header/footer | `site-header`, `site-footer` | `site-header`, `page-footer` |
| Navigation | `{scope}-nav` | `main-nav`, `footer-nav` |
| List/grid container | `{item}-list` | `card-list`, `product-grid` |
| Image | `{context}-image` + **required `alt`** | `coffee-shop-image` alt="Cozy coffee shop interior with warm lighting" |
| Table | `{data}-table` | `transactions-table`, `users-table` |
| Component root | `c-{component-name}` | `c-coupon-card`, `c-navbar` |
| Inner component div | `{purpose}` (no c- prefix) | `coupon-header`, `user-info` |
