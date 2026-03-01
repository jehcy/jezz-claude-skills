# Component Inventory

Read this file at the start of every page/screen build to know what exists before creating anything new.

## Shared UI Primitives — `src/components/ui/`

### GlassCard
Glass morphism card container. iOS: BlurView + overlay. Android: solid fallback.
```
Props: { intensity?: number, borderRadius?: number, glowing?: boolean, glowColor?: string, style?, children }
```

### GlassButton
Three-variant button with scale animation (useScalePress 0.95).
```
Props: { title: string, variant?: 'primary' | 'secondary' | 'ghost', onPress, disabled?, loading?, icon?, style? }
- primary: gradient CoreBlue→StrongBlue, pill radius, white text
- secondary: glass.card background
- ghost: transparent
```

### GlassInput
Text input with glass background, animated teal border on focus.
```
Props: { placeholder?, value?, onChangeText?, icon?: React.ReactNode, secureTextEntry?, style? }
```

### GlassPill
Small pill/chip element for tags and filters.
```
Props: { label: string, active?: boolean, onPress?, icon?, style? }
```

### IconButton
Pressable icon with 5 variants and haptics.
```
Props: { icon: React.ReactNode, variant?: 'glass' | 'overlay' | 'solid' | 'transparent' | 'primary', size?: number, onPress, haptics?: boolean, accessibilityLabel: string }
```

### SectionHeader
Two-column layout: title left, action/trailing right.
```
Props: { title: string, action?: string, onAction?: () => void, trailing?: React.ReactNode }
```

### StatCard
Stats display with icon, value, label, accent bar gradient.
```
Props: { icon: React.ReactNode, value: string | number, label: string, gradientColors?: string[], glowOrb?: boolean }
```

### AccentBarCard
Card with colored top accent bar and gradient.
```
Props: { accentColors?: string[], children, style? }
```

### EmptyState
Placeholder for empty lists/sections.
```
Props: { icon?: React.ReactNode, title: string, message: string, actionLabel?: string, onAction?: () => void }
```

### ConfirmModal
Modal dialog with confirm/cancel actions.
```
Props: { visible: boolean, title: string, message: string, confirmLabel?: string, cancelLabel?: string, onConfirm, onCancel, destructive?: boolean }
```

### Toast
Notification toast popup.
```
Props: { visible: boolean, message: string, type?: 'success' | 'error' | 'info', onDismiss }
```

### StatusBadge
Small status indicator badge.
```
Props: { status: string, color?: string }
```

### IconTextRow
Horizontal icon + text layout.
```
Props: { icon: React.ReactNode, text: string, trailing?: React.ReactNode, onPress? }
```

### StoryBubble / StoriesBar
Story UI elements for the feed.

### ArcReactionBar / AnimatedHeart
Reaction/engagement UI elements.

### BottomTabBar (PROTECTED - do not modify)
Floating pill-shaped 5-tab bar with center FAB.

### GradientBackground (PROTECTED - do not modify)
Signature animated scroll-fading gradient background.

## Icons — `src/components/icons/`

21 SVG icon components, all with uniform interface:
```
Props: { size?: number (default 24), color?: string (default '#1A1A2E'), filled?: boolean, strokeWidth?: number (default 1.8) }
```

Available: IconBookmark, IconChevron, IconClose, IconComment, IconCoupon, IconDiscover, IconFlash, IconHeart, IconHome, IconLeaf, IconLocation, IconMap, IconNotification, IconProfile, IconSearch, IconSend, IconSettings, IconShare, IconStar, IconWallet, IconPlus

Also available: `@expo/vector-icons` Ionicons for supplementary icons.

## Custom Hooks — `src/hooks/`

| Hook | Purpose | Returns |
|------|---------|---------|
| `useScalePress(scale?)` | Press animation (0.92-0.95) | `{ animatedStyle, onPressIn, onPressOut }` |
| `useScrollContainerStyle(insets)` | Safe-area scroll padding | Computed padding style object |

## Design Tokens — `src/theme/colors.ts`

All visual values must come from this file. See SKILL.md token quick reference table.
