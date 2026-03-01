---
name: dloop-brand
description: |
  Applies Dloop's official brand colors, typography, spacing, and design system to Flutter UI components.
  Use when: (1) Creating new screens or widgets for the Dloop app, (2) Styling UI components,
  (3) Ensuring brand consistency across screens, (4) User asks about Dloop colors, fonts, or design patterns,
  (5) Reviewing code for design compliance, (6) Building cards, buttons, headers, or navigation elements.
  Triggers on: new screen, add widget, create component, style, colors, theme, brand, design system,
  AppColors, AppTextStyles, AppSpacing, gradient, card styling.
---

# Dloop Brand Guidelines

Ensure all UI follows Dloop's design system in `lib/app/theme.dart`.

## Quick Reference

### Imports
```dart
import 'package:dloop/app/theme.dart';
```

### Brand Identity (Logo Colors)
The Dloop logo uses these core brand colors in an infinity gradient:
- **Cyan/Teal**: `AppColors.secondary` (#14B8A6) - Logo left, accents
- **Sky Blue**: `AppColors.navActive` (#0EA5E9) - Logo center, active states
- **Blue**: `AppColors.info` (#3B82F6) - Logo right, informational

### Primary Theme Colors
- **Primary**: `AppColors.primary` (#4F46E5 - Indigo)
- **Secondary**: `AppColors.secondary` (#14B8A6 - Teal)
- **Accent**: `AppColors.navActive` (#0EA5E9 - Sky Blue)

### Header Gradient
```dart
Container(
  decoration: BoxDecoration(gradient: AppColors.headerGradient),
)
```

### Text Styles
- Headlines: `AppTextStyles.headline1` through `headline4` (Poppins)
- Body: `AppTextStyles.bodyLarge`, `bodyMedium`, `bodySmall` (Inter)
- On dark: Use `*White` variants (`headline2White`, `bodyMediumWhite`)

### Spacing
```dart
AppSpacing.sm   // 8px
AppSpacing.md   // 16px (standard)
AppSpacing.lg   // 24px
```

### Border Radius
```dart
AppRadius.borderMd  // 12px (inputs, buttons)
AppRadius.borderLg  // 16px (cards)
AppRadius.borderFull // pills, avatars
```

## Design Rules

1. **Always use theme constants** - Never hardcode colors, sizes, or spacing
2. **Use AppScaffold** - Wrap screens with `AppScaffold` for consistent AppBar
3. **Use AppCard, AppButton** - Use existing widgets from `lib/widgets/`
4. **Gradient headers only** - Apply gradients to headers/feature cards, not regular content
5. **White text on dark** - Use `*White` style variants on gradient/dark backgrounds
6. **Shadows on gradient cards** - Add `AppShadows.coloredShadow()` to gradient containers

## Detailed References

- **Colors**: See [references/colors.md](references/colors.md) for full color palette
- **Typography**: See [references/typography.md](references/typography.md) for text styles
- **Components**: See [references/components.md](references/components.md) for widgets and patterns

## Common Patterns

### Screen Structure
```dart
AppScaffold(
  title: 'Screen Title',
  showBackButton: true,
  body: SingleChildScrollView(
    padding: AppSpacing.paddingMd,
    child: Column(children: [...]),
  ),
  bottomNavigationBar: AppBottomNav(currentIndex: 0),
)
```

### Feature Card
```dart
Container(
  padding: AppSpacing.paddingMd,
  decoration: BoxDecoration(
    gradient: AppColors.purpleGradient,
    borderRadius: AppRadius.borderLg,
    boxShadow: AppShadows.coloredShadow(AppColors.cardPurple),
  ),
  child: Column(
    children: [
      Text('Title', style: AppTextStyles.cardTitle),
      Text('Value', style: AppTextStyles.cardValue),
    ],
  ),
)
```

### Status Indicator
```dart
Container(
  padding: EdgeInsets.symmetric(horizontal: 12, vertical: 6),
  decoration: BoxDecoration(
    color: AppColors.success,  // or chipGreen, chipBlue, etc.
    borderRadius: AppRadius.borderFull,
  ),
  child: Text('Status', style: AppTextStyles.chip),
)
```

## Checklist for New UI

- [ ] Using `AppColors` for all colors?
- [ ] Using `AppTextStyles` for all text?
- [ ] Using `AppSpacing` for padding/margins?
- [ ] Using `AppRadius` for border radius?
- [ ] Using `AppShadows` for elevation?
- [ ] Screen wrapped in `AppScaffold`?
- [ ] White text variants on dark backgrounds?
- [ ] Existing widgets (`AppCard`, `AppButton`) used where applicable?
