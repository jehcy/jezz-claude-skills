# Dloop Color Palette

All colors defined in `lib/app/theme.dart` via `AppColors` class.

**Design Reference**: See `docs/DLoop Super App For Business.jpg` for visual reference.

## Brand Identity (Logo Colors)

The Dloop logo is an **infinity symbol** with a gradient. These core brand colors form the foundation of Dloop's visual identity:

| Color | Hex | AppColors | Usage |
|-------|-----|-----------|-------|
| Cyan/Teal | `#14B8A6` | `secondary` | Logo left, primary accents |
| Sky Blue | `#0EA5E9` | `headerMid`, `navActive` | Logo center, active states |
| Blue | `#3B82F6` | `info`, `chipBlue` | Logo right, informational elements |

These colors appear in:
- Header gradient (matches logo gradient direction)
- Avatar decorative rings
- Navigation active states
- Quick action icons

## Color Usage by Component

| Component | Primary Color | Gradient |
|-----------|--------------|----------|
| Header | - | `headerGradient` |
| Balance Card | - | `tealGradient` |
| Daily Streak | - | `purpleGradient` |
| Quick Action Icons | `secondary` (#14B8A6) | - |
| Carousel Arrows | `accentGold` (#F59E0B) | - |
| Avatar Rings | `ringCyan`, `ringBlue`, `ringTeal` | - |
| Nav Active | `navActive` (#0EA5E9) | - |
| Background | `background` (#F0F5FA) | - |

## Primary Colors (Vibrant Blue Gradient Theme)
| Name | Hex | Usage |
|------|-----|-------|
| `primary` | `#4F46E5` | Main brand color, buttons, links |
| `primaryDark` | `#3730A3` | Header backgrounds, darker accents |
| `primaryLight` | `#6366F1` | Hover states, lighter accents |
| `primaryVariant` | `#4338CA` | Alternative primary shade |

## Header Gradient
| Name | Hex | Position |
|------|-----|----------|
| `headerStart` | `#4F46E5` | Gradient start (blue-purple) |
| `headerMid` | `#0EA5E9` | Gradient middle (sky blue) |
| `headerEnd` | `#14B8A6` | Gradient end (teal) |

```dart
AppColors.headerGradient // Use for header backgrounds
```

## Secondary Colors (Teal/Cyan Accent)
| Name | Hex | Usage |
|------|-----|-------|
| `secondary` | `#14B8A6` | Secondary actions, accents |
| `secondaryDark` | `#0D9488` | Darker secondary |
| `secondaryLight` | `#2DD4BF` | Lighter secondary |
| `cyan` | `#06B6D4` | Cyan accent |
| `cyanLight` | `#22D3EE` | Light cyan |

## Status Colors
| Name | Hex | Usage |
|------|-----|-------|
| `success` | `#22C55E` | Success states, confirmations |
| `successDark` | `#16A34A` | Darker success |
| `successLight` | `#4ADE80` | Lighter success |
| `warning` | `#F97316` | Warnings, caution states |
| `warningLight` | `#FBBF24` | Lighter warning |
| `error` | `#EF4444` | Errors, destructive actions |
| `errorDark` | `#DC2626` | Darker error |
| `errorLight` | `#F87171` | Lighter error |
| `info` | `#3B82F6` | Informational states |

## Chip/Tag Colors
| Name | Hex | Usage |
|------|-----|-------|
| `chipBlue` | `#3B82F6` | "All" filter chip |
| `chipPurple` | `#8B5CF6` | "Unread" chip |
| `chipOrange` | `#F97316` | "Offers" chip |
| `chipTeal` | `#14B8A6` | "Wallet" chip |
| `chipPink` | `#EC4899` | "Security" chip |
| `chipGreen` | `#22C55E` | "Rewards/Activity" chip |
| `chipYellow` | `#EAB308` | "Today/Event" chip |
| `chipRed` | `#EF4444` | "Required" chip |

## Card Colors
| Name | Hex | Usage |
|------|-----|-------|
| `cardDark` | `#1E293B` | Dark card background |
| `cardDarker` | `#0F172A` | Darker card (navy) |
| `cardLight` | `#FFFFFF` | White card |
| `cardBlue` | `#1E3A8A` | Balance card |
| `cardPurple` | `#7C3AED` | Daily streak card |
| `cardTeal` | `#0891B2` | Teal feature card |
| `cardViolet` | `#6D28D9` | Violet accent card |

## Background Colors
| Name | Hex | Usage |
|------|-----|-------|
| `background` | `#F0F5FA` | Main scaffold background |
| `backgroundSecondary` | `#E8EFF6` | Secondary sections |
| `backgroundDark` | `#0F172A` | Dark mode background |
| `surface` | `#FFFFFF` | Surface/card white |
| `surfaceDark` | `#1E293B` | Dark mode surface |

## Text Colors
| Name | Hex | Usage |
|------|-----|-------|
| `textPrimary` | `#1E293B` | Primary text (dark) |
| `textSecondary` | `#64748B` | Secondary text (gray) |
| `textTertiary` | `#94A3B8` | Tertiary/hint text |
| `textWhite` | `#FFFFFF` | Text on dark backgrounds |
| `textMuted` | `#CBD5E1` | Muted text on dark |

## Border/Divider Colors
| Name | Hex | Usage |
|------|-----|-------|
| `border` | `#E2E8F0` | Light mode borders |
| `borderDark` | `#CBD5E1` | Darker borders |
| `divider` | `#E2E8F0` | Light mode dividers |
| `dividerDark` | `#334155` | Dark mode dividers |

## Navigation Colors
| Name | Hex | Usage |
|------|-----|-------|
| `navActive` | `#0EA5E9` | Active nav item (sky blue) |
| `navInactive` | `#94A3B8` | Inactive nav item |
| `navBackground` | `#FFFFFF` | Nav bar background |

## Gradient Definitions
```dart
// Primary brand gradient
AppColors.primaryGradient

// Header gradient (blue-purple to teal)
AppColors.headerGradient

// Dark card gradient
AppColors.cardGradient

// Feature card gradients
AppColors.tealGradient
AppColors.purpleGradient
AppColors.blueCardGradient
AppColors.yellowGradient
AppColors.balanceCardGradient
```

## Usage Examples
```dart
// Background
Container(color: AppColors.background)

// Gradient header
Container(
  decoration: BoxDecoration(gradient: AppColors.headerGradient),
)

// Status indicator
Icon(Icons.check, color: AppColors.success)

// Chip
Container(
  decoration: BoxDecoration(
    color: AppColors.chipBlue,
    borderRadius: AppRadius.borderFull,
  ),
)
```
