# Dloop Typography

All text styles defined in `lib/app/theme.dart` via `AppTextStyles` class.

## Font Families
- **Headings**: Poppins (via Google Fonts)
- **Body text**: Inter (via Google Fonts)

## Heading Styles

| Style | Font | Size | Weight | Letter Spacing | Usage |
|-------|------|------|--------|----------------|-------|
| `headline1` | Poppins | 32px | Bold | -0.5 | Page titles |
| `headline2` | Poppins | 24px | Bold | -0.25 | Section headers |
| `headline3` | Poppins | 20px | SemiBold | 0 | Card titles |
| `headline4` | Poppins | 18px | SemiBold | 0 | Subsection headers |

```dart
Text('Welcome', style: AppTextStyles.headline1)
Text('Dashboard', style: AppTextStyles.headline2)
```

## Body Styles

| Style | Font | Size | Weight | Line Height | Usage |
|-------|------|------|--------|-------------|-------|
| `bodyLarge` | Inter | 16px | Normal | 1.5 | Main content text |
| `bodyMedium` | Inter | 14px | Normal | 1.5 | Secondary content |
| `bodySmall` | Inter | 12px | Normal | 1.4 | Captions, metadata |

```dart
Text('Description text', style: AppTextStyles.bodyMedium)
```

## Button & Label Styles

| Style | Font | Size | Weight | Letter Spacing | Usage |
|-------|------|------|--------|----------------|-------|
| `button` | Poppins | 14px | SemiBold | 0.5 | Button labels |
| `buttonSmall` | Poppins | 12px | SemiBold | 0.5 | Small buttons |
| `caption` | Inter | 12px | Normal | 0 | Captions |
| `label` | Inter | 11px | Medium | 0.5 | Form labels |

## White Text Variants (for dark backgrounds)

| Style | Usage |
|-------|-------|
| `headline1White` | Titles on dark/gradient backgrounds |
| `headline2White` | Section headers on dark |
| `headline3White` | Card titles on dark cards |
| `bodyLargeWhite` | Body text on dark |
| `bodyMediumWhite` | Secondary text on dark |
| `bodySmallMuted` | Muted text on dark backgrounds |

```dart
// On gradient header
Text('Balance', style: AppTextStyles.headline2White)

// On dark card
Text('Details', style: AppTextStyles.bodyMediumWhite)
```

## Card-Specific Styles

| Style | Font | Size | Weight | Usage |
|-------|------|------|--------|-------|
| `cardTitle` | Poppins | 16px | SemiBold | Card header text |
| `cardSubtitle` | Inter | 12px | Normal | Card secondary info |
| `cardValue` | Poppins | 28px | Bold | Numeric values |
| `balanceValue` | Poppins | 36px | Bold | Large balance display |

```dart
// Balance card
Text('\$1,234.56', style: AppTextStyles.balanceValue)

// Feature card
Text('Points', style: AppTextStyles.cardTitle)
Text('1,500', style: AppTextStyles.cardValue)
```

## Special Styles

| Style | Font | Size | Weight | Usage |
|-------|------|------|--------|-------|
| `chip` | Inter | 12px | Medium | Chip/tag labels |
| `navLabel` | Inter | 10px | Medium | Navigation labels |
| `badge` | Inter | 10px | SemiBold | Badge text |

## Color Variations
Apply color to any style using `.copyWith()`:

```dart
AppTextStyles.bodyMedium.copyWith(color: AppColors.textSecondary)
AppTextStyles.headline3.copyWith(color: AppColors.primary)
AppTextStyles.caption.copyWith(color: AppColors.success)
```

## Usage Guidelines

1. **Page titles**: Use `headline1` or `headline2`
2. **Section headers**: Use `headline3` or `headline4`
3. **Body content**: Use `bodyMedium` (default) or `bodyLarge` (emphasis)
4. **Helper text**: Use `bodySmall` or `caption`
5. **On dark backgrounds**: Use `*White` variants
6. **Cards with gradients**: Use `cardTitle`, `cardValue`, `cardSubtitle`
