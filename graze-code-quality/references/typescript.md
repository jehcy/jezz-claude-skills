# TypeScript Patterns

## Table of Contents
1. [Type Organization](#type-organization)
2. [Naming Conventions](#naming-conventions)
3. [Type Inference](#type-inference)
4. [Zod Patterns](#zod-patterns)
5. [TSConfig](#tsconfig)

## Type Organization

### Global Types (`/src/types/`)
- Window interface extensions
- Third-party library declarations (.d.ts)

```typescript
// types/index.ts - Global declarations
declare global {
  interface Window {
    umami?: {
      track: (event: string | { event_name: string; data?: Record<string, unknown> }) => void
      identify: (data: Record<string, unknown>) => void
    }
  }
}
```

### Co-located Types
- Schema types live with their Drizzle definitions
- Component props defined in component files
- Utility types defined where used

## Naming Conventions

### Database/Schema Types
```typescript
// PascalCase, inferred from Drizzle schema
export type User = InferSelectModel<typeof users>
export type Account = InferSelectModel<typeof accounts>
export type Session = InferSelectModel<typeof sessions>
export type Code = InferSelectModel<typeof codes>
```

### Component Props
```typescript
// ComponentName + Props suffix
interface MediaBoxProps { ... }
interface CardWrapperProps { ... }
interface DefaultLayoutProps { ... }
```

### Utility Types
```typescript
// Descriptive camelCase for local types
type MediaVariant = { bit_rate?: number; url?: string }
type CodeStatus = 'valid' | 'used' | 'invalid'
```

### Function Return Types
```typescript
// Explicit when not obvious
export async function getCurrentUser(): Promise<User | null>
export async function validateCode(raw: string): Promise<{ valid: boolean; status: CodeStatus }>
```

## Type Inference

### Drizzle Schema Inference
```typescript
import { InferSelectModel } from 'drizzle-orm'
import { pgTable, text, uuid, timestamp } from 'drizzle-orm/pg-core'

export const users = pgTable('users', {
  id: uuid('id').defaultRandom().primaryKey(),
  email: text('email').notNull().unique(),
  name: text('name').notNull(),
  createdAt: timestamp('created_at', { withTimezone: true }).defaultNow().notNull(),
})

// Infer type from schema - eliminates duplication
export type User = InferSelectModel<typeof users>
```

### React Component Props
```typescript
// Extend HTML element props
type ButtonProps = React.ComponentProps<'button'> &
  VariantProps<typeof buttonVariants> & {
    asChild?: boolean
  }

// Extend Radix primitive props
type LabelProps = React.ComponentProps<typeof LabelPrimitive.Root>

// Extend Next.js Link props
type PaginationLinkProps = {
  isActive?: boolean
  size?: 'default' | 'sm' | 'lg' | 'icon'
} & React.ComponentProps<typeof Link>
```

### Intersection Types
```typescript
// Combine multiple type sources
interface Props = PropsWithChildren & {
  className?: string
  maxHeight?: string
}
```

## Zod Patterns

### Environment Validation
```typescript
// lib/env.ts - Using @t3-oss/env-nextjs
import { createEnv } from '@t3-oss/env-nextjs'
import { z } from 'zod'

export const env = createEnv({
  server: {
    NODE_ENV: z.enum(['development', 'test', 'production']).default('development'),
    BETTER_AUTH_SECRET: z.string(),
    POSTGRES_URL: z.url(),
    REDIS_URL: z.url(),
  },
  client: {
    NEXT_PUBLIC_ENVIRONMENT: z.enum(['development', 'qa', 'production']).default('development'),
    NEXT_PUBLIC_APP_URL: z.url(),
  },
  runtimeEnv: {
    NODE_ENV: process.env.NODE_ENV,
    BETTER_AUTH_SECRET: process.env.BETTER_AUTH_SECRET,
    // ... map all vars
  },
  skipValidation: yn(process.env.SKIP_ENV_VALIDATION),
  emptyStringAsUndefined: true,
})
```

### Usage
```typescript
import { env } from '@/lib/env'

// Type-safe environment access
const dbUrl = env.POSTGRES_URL  // string (validated URL)
const isDev = env.NODE_ENV === 'development'  // boolean expression
```

## TSConfig

### Project Configuration
```json
{
  "extends": "@tsconfig/next/tsconfig.json",
  "compilerOptions": {
    "strict": true,
    "resolveJsonModule": true,
    "esModuleInterop": true,
    "noUncheckedIndexedAccess": true,
    "noImplicitOverride": true,
    "paths": {
      "@/public/*": ["./public/*"],
      "@/*": ["./src/*"]
    },
    "sourceMap": true,
    "incremental": true,
    "target": "ES2024"
  }
}
```

### Key Settings Explained

| Setting | Purpose |
|---------|---------|
| `strict: true` | All strict type checking enabled |
| `noUncheckedIndexedAccess: true` | Prevents unsafe `array[index]` access |
| `noImplicitOverride: true` | Requires explicit `override` keyword |
| `target: ES2024` | Modern JavaScript features |
| `paths: @/*` | Absolute imports from src/ |

### Import Patterns
```typescript
// Always use path aliases
import { cn } from '@/lib/utils'
import { db } from '@/lib/pg'
import { Button } from '@/components/ui/button'
import { MediaBox } from '@/components/atoms/media-box'
import { DefaultLayout } from '@/components/layouts'
import { env } from '@/lib/env'

// Never use relative imports for cross-directory
// ❌ import { cn } from '../../../lib/utils'
// ✅ import { cn } from '@/lib/utils'
```
