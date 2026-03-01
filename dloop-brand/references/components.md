# Dloop UI Components

Reusable widgets in `lib/widgets/` and design constants in `lib/app/theme.dart`.

## Spacing System (`AppSpacing`)

| Constant | Value | Usage |
|----------|-------|-------|
| `xs` | 4px | Tight spacing |
| `sm` | 8px | Small gaps |
| `md` | 16px | Standard padding |
| `lg` | 24px | Section spacing |
| `xl` | 32px | Large gaps |
| `xxl` | 48px | Page-level spacing |

### Padding Presets
```dart
AppSpacing.paddingMd          // EdgeInsets.all(16)
AppSpacing.paddingHorizontalLg // EdgeInsets.symmetric(horizontal: 24)
AppSpacing.paddingVerticalSm   // EdgeInsets.symmetric(vertical: 8)
```

## Border Radius (`AppRadius`)

| Constant | Value | Usage |
|----------|-------|-------|
| `xs` | 4px | Subtle rounding |
| `sm` | 8px | Buttons, inputs |
| `md` | 12px | Cards, dialogs |
| `lg` | 16px | Feature cards |
| `xl` | 20px | Modal sheets |
| `xxl` | 24px | Large cards |
| `full` | 100px | Pills, avatars |

```dart
Container(
  decoration: BoxDecoration(
    borderRadius: AppRadius.borderLg,
  ),
)
```

## Shadow Styles (`AppShadows`)

```dart
AppShadows.small   // Subtle elevation
AppShadows.medium  // Standard card shadow
AppShadows.large   // Floating elements
AppShadows.card    // Optimized for cards

// Colored shadow (for gradient cards)
AppShadows.coloredShadow(AppColors.primary, opacity: 0.3)
```

## Core Widgets

### AppScaffold
Standard page wrapper with consistent AppBar styling.

```dart
AppScaffold(
  title: 'Page Title',
  showBackButton: true,  // optional
  actions: [IconButton(...)],  // optional
  body: YourContent(),
  bottomNavigationBar: AppBottomNav(),  // optional
)
```

### AppCard
Tappable card with brand styling.

```dart
AppCard(
  onTap: () => {},  // optional
  padding: AppSpacing.paddingMd,  // optional
  backgroundColor: AppColors.cardLight,  // optional
  child: YourContent(),
)
```

### AppButton
Standardized button with variants.

```dart
// Filled (primary)
AppButton(
  label: 'Submit',
  onPressed: () => {},
  variant: ButtonVariant.filled,
  icon: Icons.check,  // optional
  isLoading: false,
  fullWidth: true,
)

// Outlined
AppButton(
  label: 'Cancel',
  variant: ButtonVariant.outlined,
)

// Text
AppButton(
  label: 'Learn More',
  variant: ButtonVariant.text,
)
```

### AppTextField
Form input with brand decoration.

```dart
AppTextField(
  label: 'Email',
  hint: 'Enter your email',
  controller: _controller,
  obscureText: false,
  keyboardType: TextInputType.email,
)
```

### EmptyState
Placeholder for empty lists.

```dart
EmptyState(
  icon: Icons.inbox,
  title: 'No items',
  subtitle: 'Check back later',
)
```

## Common UI Patterns

### Gradient Header
```dart
Container(
  padding: AppSpacing.paddingLg,
  decoration: BoxDecoration(
    gradient: AppColors.headerGradient,
    borderRadius: BorderRadius.only(
      bottomLeft: Radius.circular(AppRadius.xxl),
      bottomRight: Radius.circular(AppRadius.xxl),
    ),
  ),
  child: Column(
    children: [
      Text('Welcome', style: AppTextStyles.headline2White),
      Text('Subtitle', style: AppTextStyles.bodyMediumWhite),
    ],
  ),
)
```

### Feature Card with Gradient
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
      Text('Daily Streak', style: AppTextStyles.cardTitle),
      Text('7 days', style: AppTextStyles.cardValue),
    ],
  ),
)
```

### Status Chip
```dart
Container(
  padding: EdgeInsets.symmetric(horizontal: 12, vertical: 6),
  decoration: BoxDecoration(
    color: AppColors.chipGreen,
    borderRadius: AppRadius.borderFull,
  ),
  child: Text('Active', style: AppTextStyles.chip),
)
```

### List Item
```dart
ListTile(
  leading: CircleAvatar(
    backgroundColor: AppColors.primary.withOpacity(0.1),
    child: Icon(Icons.person, color: AppColors.primary),
  ),
  title: Text('Title', style: AppTextStyles.bodyMedium),
  subtitle: Text('Subtitle', style: AppTextStyles.bodySmall),
  trailing: Icon(Icons.chevron_right, color: AppColors.iconSecondary),
)
```

### Bottom Navigation
Use `AppBottomNav` widget or standard `BottomNavigationBar` with theme styling:
- Active: `AppColors.navActive` (sky blue)
- Inactive: `AppColors.navInactive`

## Design Rules

1. **Spacing**: Use `AppSpacing` constants, never hardcode values
2. **Border radius**: Use `AppRadius` presets for consistency
3. **Shadows**: Use `AppShadows` presets, add colored shadows to gradient cards
4. **Cards**: 16px border radius standard, 12px for buttons/inputs
5. **Gradients**: Apply to headers and feature cards, not regular content
6. **Text on dark**: Always use `*White` text style variants
7. **Icons**: Use `AppColors.iconPrimary` on light, `AppColors.iconWhite` on dark
