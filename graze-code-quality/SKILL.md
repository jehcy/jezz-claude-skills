---
name: graze-code-quality
description: |
  Enforces Graze Web codebase coding standards, patterns, and architecture for consistent, high-quality code.
  Use when: (1) Writing new components, hooks, or utilities, (2) Creating API routes or server actions,
  (3) Adding database schemas or queries, (4) Refactoring existing code, (5) Code review for pattern compliance,
  (6) User asks about project conventions or "how things are done here".
  Triggers on: new component, add feature, create hook, refactor, code review, project patterns,
  coding standards, how to structure, where should I put, best practices.
  IMPORTANT: Run alongside react-best-practices.skill for comprehensive code quality enforcement.
---

# Graze Code Quality

Enforces coding standards and patterns from the Graze Web codebase. Always apply these patterns when writing or reviewing code.

## Quick Reference

### File Naming
- **Components**: kebab-case (`media-box.tsx`, `login-button.tsx`)
- **Utilities**: camelCase (`auth.ts`, `cropUtils.ts`)
- **Schemas**: lowercase entity name (`users.ts`, `codes.ts`)

### Component Structure
```typescript
'use client' // Only if needed (hooks, events, browser APIs)

import { cn } from '@/lib/utils'

interface ComponentNameProps {
  required: string
  optional?: boolean
  className?: string // Always include for extensibility
}

export function ComponentName({ required, optional, className }: Readonly<ComponentNameProps>) {
  return (
    <div className={cn('base-classes', optional && 'conditional', className)}>
      {/* content */}
    </div>
  )
}
```

### Key Patterns
- **Named exports only** - No default exports
- **Readonly props** - Wrap props with `Readonly<Props>`
- **cn() utility** - Always use for className composition
- **Barrel exports** - Use `index.ts` for clean imports
- **Path aliases** - Use `@/` prefix for all imports

## Directory Structure

```
src/
├── app/                    # Next.js App Router
│   ├── (group)/           # Route groups (don't affect URL)
│   └── api/               # API routes
├── components/
│   ├── ui/                # Shadcn primitives (low-level)
│   ├── atoms/             # App-specific components (medium)
│   ├── layouts/           # Page layouts (high-level)
│   └── providers/         # React context providers
├── lib/
│   ├── utils/             # Utility functions
│   └── pg/schema/         # Drizzle database schemas
├── actions/               # Server actions
└── types/                 # Global type declarations
```

## Formatting Rules (Biome)

- **Indent**: 2 spaces
- **Quotes**: Single quotes for JS, double for JSX
- **Semicolons**: Only when needed (ASI)
- **Imports**: Auto-organized alphabetically
- **Properties**: Sorted alphabetically in objects

## When Writing Code

1. Check existing patterns in the directory you're modifying
2. Use `cn()` for all className composition
3. Include `className` prop for extensibility
4. Use `Readonly<>` wrapper on component props
5. Add `'use client'` only when necessary
6. Export with named exports, never default

## Detailed References

- **Component Patterns**: See [references/components.md](references/components.md)
- **TypeScript Patterns**: See [references/typescript.md](references/typescript.md)
- **Database Patterns**: See [references/database.md](references/database.md)
- **API Patterns**: See [references/api.md](references/api.md)

## Integration with react-best-practices

This skill focuses on project-specific patterns. For React/Next.js performance optimization:
- Re-render optimization
- Bundle size reduction
- Server component patterns
- Data fetching best practices

Refer to **react-best-practices.skill** which should run alongside this skill.
