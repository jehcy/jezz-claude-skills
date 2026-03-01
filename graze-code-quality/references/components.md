# Component Patterns

## Table of Contents
1. [Component Hierarchy](#component-hierarchy)
2. [Props Patterns](#props-patterns)
3. [Styling Patterns](#styling-patterns)
4. [Composition Patterns](#composition-patterns)
5. [Examples](#examples)

## Component Hierarchy

```
ui/        → Shadcn primitives (button, input, card)
   ↓
atoms/     → App-specific composed components
   ↓
layouts/   → Page-level layout composition
   ↓
app/       → Pages consume layouts
```

### ui/ Components
- Imported from Shadcn/ui
- Use CVA (class-variance-authority) for variants
- Include `data-slot` attribute for styling hooks
- Extend `React.ComponentProps<'element'>` for props

### atoms/ Components
- App-specific, domain-aware
- Built from ui/ primitives
- Include `'use client'` when using hooks/events
- Define custom interfaces for props

### layouts/ Components
- Page-level wrappers
- Include header, footer, main structure
- Use barrel exports via index.ts

## Props Patterns

### Custom Props Interface
```typescript
interface MediaBoxProps {
  image?: string
  video?: string
  alt?: string
  className?: string  // Always include
  rounded?: boolean
}

export function MediaBox({ image, video, alt, className, rounded }: Readonly<MediaBoxProps>) {
  // ...
}
```

### Extending HTML Elements (ui/ components)
```typescript
function Button({
  className,
  variant,
  size,
  asChild = false,
  ...props
}: React.ComponentProps<'button'> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean
  }) {
  // ...
}
```

### With Children
```typescript
interface CardWrapperProps {
  href?: string
  children: ReactNode
  className?: string
  external?: boolean
  onClick?: (e: React.MouseEvent<HTMLDivElement>) => void
}
```

### With forwardRef
```typescript
export interface ScrollableHandle {
  scrollToTop: () => void
  scrollElement: HTMLDivElement | null
}

type Props = PropsWithChildren & {
  className?: string
  maxHeight?: string
}

export const Scrollable = forwardRef<ScrollableHandle, Props>(
  function Scrollable({ children, className, maxHeight }, ref) {
    // useImperativeHandle for ref methods
  }
)
```

## Styling Patterns

### cn() Utility Usage
```typescript
import { cn } from '@/lib/utils'

// Basic composition
<div className={cn('base-classes', className)} />

// Conditional classes
<div className={cn(
  'relative overflow-hidden',
  rounded && 'rounded-xl',
  active ? 'bg-primary' : 'bg-muted',
  className
)} />

// Multiple conditions
<div className={cn(
  'pointer-events-none absolute inset-x-0',
  'transition-opacity duration-300',
  showGradient ? 'opacity-100' : 'opacity-0'
)} />
```

### CVA for Variant Components
```typescript
import { cva, type VariantProps } from 'class-variance-authority'

const buttonVariants = cva(
  'inline-flex items-center justify-center rounded-md',
  {
    variants: {
      variant: {
        default: 'bg-primary text-primary-foreground hover:bg-primary/90',
        destructive: 'bg-destructive text-destructive-foreground',
        outline: 'border border-input bg-background hover:bg-accent',
        ghost: 'hover:bg-accent hover:text-accent-foreground',
      },
      size: {
        default: 'h-9 px-4 py-2',
        sm: 'h-8 px-3 text-xs',
        lg: 'h-10 px-8',
        icon: 'h-9 w-9',
      },
    },
    defaultVariants: {
      variant: 'default',
      size: 'default',
    },
  }
)

export function Button({ className, variant, size, ...props }: ButtonProps) {
  return (
    <button className={cn(buttonVariants({ variant, size, className }))} {...props} />
  )
}

export { buttonVariants }
```

### data-slot Attribute
```typescript
// Used in ui/ components for styling hooks
<div data-slot="card" className={cn('...', className)} {...props} />
<div data-slot="card-header" className={cn('...', className)} {...props} />
```

## Composition Patterns

### Compound Components
```typescript
// card.tsx - Multiple related components
function Card({ className, ...props }: React.ComponentProps<'div'>) {
  return <div data-slot="card" className={cn('...', className)} {...props} />
}

function CardHeader({ className, ...props }: React.ComponentProps<'div'>) {
  return <div data-slot="card-header" className={cn('...', className)} {...props} />
}

function CardTitle({ className, ...props }: React.ComponentProps<'div'>) {
  return <div data-slot="card-title" className={cn('...', className)} {...props} />
}

function CardContent({ className, ...props }: React.ComponentProps<'div'>) {
  return <div data-slot="card-content" className={cn('...', className)} {...props} />
}

export { Card, CardHeader, CardTitle, CardContent }
```

### Wrapper Components
```typescript
// Handles conditional rendering and navigation
export const CardWrapper = ({ href, external, children, className, onClick }: CardWrapperProps) => {
  if (!href) {
    return (
      <div className={cn('cursor-pointer', className)} onClick={onClick}>
        {children}
      </div>
    )
  }

  if (external) {
    return (
      <a href={href} target="_blank" rel="noopener noreferrer" className={className}>
        {children}
      </a>
    )
  }

  return (
    <Link href={href} className={className}>
      {children}
    </Link>
  )
}
```

### Provider Pattern
```typescript
// providers/providers.tsx
'use client'

import { ThemeProvider } from 'next-themes'
import { ReactQueryProvider } from './react-query-provider'

export function Providers({ children }: { children: React.ReactNode }) {
  return (
    <ThemeProvider attribute="class" defaultTheme="dark" enableSystem disableTransitionOnChange>
      <ReactQueryProvider>
        {children}
      </ReactQueryProvider>
    </ThemeProvider>
  )
}
```

## Examples

### Atom Component
```typescript
// atoms/media-box.tsx
'use client'

import { cn } from '@/lib/utils'

interface MediaBoxProps {
  image?: string
  video?: string
  alt?: string
  className?: string
  rounded?: boolean
}

export function MediaBox({ image, video, alt, className, rounded }: Readonly<MediaBoxProps>) {
  return (
    <div
      className={cn(
        'relative overflow-hidden bg-gray-100 dark:bg-gray-900',
        rounded && 'rounded-xl',
        className
      )}
    >
      {video ? (
        <video src={video} autoPlay loop muted playsInline className="h-full w-full object-cover" />
      ) : image ? (
        <img src={image} alt={alt || ''} className="h-full w-full object-cover" />
      ) : null}
    </div>
  )
}
```

### Layout Component
```typescript
// layouts/default-layout/default-layout.tsx
import { Footer } from './footer'
import { Header } from './header'

interface DefaultLayoutProps {
  children: React.ReactNode
}

export function DefaultLayout({ children }: Readonly<DefaultLayoutProps>) {
  return (
    <div className="flex min-h-screen flex-col">
      <Header />
      <main className="flex-1">{children}</main>
      <Footer />
    </div>
  )
}
```

### Barrel Export
```typescript
// layouts/index.ts
export { DefaultLayout } from './default-layout'

// layouts/default-layout/index.ts
export { DefaultLayout } from './default-layout'
```
