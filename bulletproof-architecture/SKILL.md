---
name: bulletproof-architecture
description: |
  Enforces Bulletproof React + Next.js 15 App Router directory structure for scalable, maintainable code.
  Use when: (1) Creating new features, components, hooks, or stores, (2) Refactoring existing code,
  (3) Adding API hooks or data fetching, (4) User asks about project structure or organization,
  (5) Code review for architectural compliance, (6) Starting a new Next.js project.
  Triggers on: new feature, add component, create hook, refactor, where should I put, project structure,
  organize code, feature module, bulletproof, scalable architecture.
---

# Bulletproof React + Next.js 15 Architecture

Enforces scalable, maintainable directory structure based on Bulletproof React and Next.js 15 App Router best practices.

## Core Principle: Unidirectional Code Flow

```
┌─────────────────────────────────────────┐
│              app/ (routes)              │
│   Composes features, minimal logic      │
└────────────────┬────────────────────────┘
                 │ imports from
                 ▼
┌─────────────────────────────────────────┐
│            features/                     │
│   Self-contained, NO cross-imports      │
└────────────────┬────────────────────────┘
                 │ imports from
                 ▼
┌─────────────────────────────────────────┐
│   components/ui | lib | hooks | types   │
│            (Shared code)                │
└─────────────────────────────────────────┘
```

**Rules:**
- `app/` imports from `features/` and shared code
- `features/` imports ONLY from shared code, NEVER from other features
- Shared code has no internal dependencies on features

## Recommended Project Structure

```
src/
├── app/                        # Next.js App Router (routes only)
│   ├── layout.tsx
│   ├── page.tsx
│   ├── globals.css
│   ├── (marketing)/            # Route group: public pages
│   ├── (auth)/                 # Route group: auth flow
│   ├── (dashboard)/            # Route group: authenticated app
│   └── api/                    # API routes
│
├── features/                   # Feature modules (Bulletproof pattern)
│   └── [feature-name]/
│       ├── api/                # TanStack Query hooks
│       ├── components/         # Feature-specific UI
│       ├── hooks/              # Feature-specific hooks
│       ├── stores/             # Zustand stores
│       ├── types/              # Feature types
│       └── utils/              # Feature utilities
│
├── components/                 # Shared components
│   ├── ui/                     # Primitives (shadcn/ui)
│   └── layout/                 # Shell components
│
├── lib/                        # Shared utilities
│   ├── utils.ts
│   ├── validations/            # Zod schemas
│   └── [service]/              # Service clients
│
├── hooks/                      # Shared hooks
├── stores/                     # Global stores
├── types/                      # Shared types
└── config/                     # App configuration
```

## Feature Module Template

```
src/features/[name]/
├── api/                        # Data fetching
│   ├── use-[resource]s.ts      # GET list
│   ├── use-[resource].ts       # GET single
│   ├── use-create-[resource].ts
│   ├── use-update-[resource].ts
│   └── use-delete-[resource].ts
├── components/                 # UI components
│   ├── [resource]-card.tsx
│   ├── [resource]-form.tsx
│   ├── [resource]-list.tsx
│   └── [resource]-detail.tsx
├── hooks/                      # Feature hooks
├── stores/                     # Feature state
│   └── [feature]-store.ts
├── types/
│   └── index.ts
└── utils/
    └── [feature]-helpers.ts
```

## Next.js App Router Conventions

| Pattern | Purpose | Example |
|---------|---------|---------|
| `(folderName)` | Route group (no URL impact) | `(dashboard)/` |
| `_folderName` | Private folder (excluded from routing) | `_components/` |
| `[param]` | Dynamic route segment | `[projectId]/` |
| `[...slug]` | Catch-all segment | `[...path]/` |
| `[[...slug]]` | Optional catch-all | `[[...filters]]/` |

## Decision Guide: Where to Put Code

| Type | Location |
|------|----------|
| Data fetching hook | `features/[feature]/api/use-*.ts` |
| Feature UI component | `features/[feature]/components/*.tsx` |
| Reusable UI primitive | `components/ui/*.tsx` |
| Layout component | `components/layout/*.tsx` |
| Zod schema | `lib/validations/*.ts` |
| Global state | `stores/*-store.ts` |
| Feature state | `features/[feature]/stores/*.ts` |
| Page route | `app/(group)/[path]/page.tsx` |
| API route | `app/api/[path]/route.ts` |
| Shared utility | `lib/*.ts` or `lib/[domain]/*.ts` |
| Shared hook | `hooks/use-*.ts` |
| Shared types | `types/*.ts` |

## Anti-Patterns to Prevent

| Anti-Pattern | Correct Approach |
|--------------|------------------|
| Cross-feature imports | Lift shared code to `lib/` or `components/` |
| 200+ files in one folder | Use subdirectories by domain |
| `utils.ts` > 500 lines | Split into `lib/[domain]/` modules |
| Nesting > 4 levels | Flatten structure |
| All code in `app/` | Move logic to `features/` |
| Barrel files (index.ts re-exports) | Import directly from source |
| Relative imports `../../../` | Use `@/` path alias |

## Code Examples

### Feature API Hook

```typescript
// src/features/products/api/use-products.ts
import { useQuery } from '@tanstack/react-query'

export function useProducts(categoryId?: string) {
  return useQuery({
    queryKey: ['products', { categoryId }],
    queryFn: async () => {
      const res = await fetch(`/api/products?category=${categoryId || ''}`)
      if (!res.ok) throw new Error('Failed to fetch')
      return res.json()
    },
  })
}
```

### Feature Component

```typescript
// src/features/products/components/product-card.tsx
import { Card, CardContent } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import type { Product } from '../types'

export function ProductCard({ product }: { product: Product }) {
  return (
    <Card>
      <CardContent>
        <h3>{product.name}</h3>
        <Badge>{product.category}</Badge>
        <p>${product.price}</p>
      </CardContent>
    </Card>
  )
}
```

### Page Composing Features

```typescript
// src/app/(dashboard)/products/page.tsx
import { ProductList } from '@/features/products/components/product-list'
import { ProductFilters } from '@/features/products/components/product-filters'
import { CartSummary } from '@/features/cart/components/cart-summary'

export default function ProductsPage() {
  return (
    <div className="flex gap-6">
      <aside>
        <ProductFilters />
      </aside>
      <main className="flex-1">
        <ProductList />
      </main>
      <aside>
        <CartSummary />
      </aside>
    </div>
  )
}
```

### Zustand Store

```typescript
// src/features/cart/stores/cart-store.ts
import { create } from 'zustand'

interface CartStore {
  items: CartItem[]
  addItem: (item: CartItem) => void
  removeItem: (id: string) => void
  clear: () => void
}

export const useCartStore = create<CartStore>((set) => ({
  items: [],
  addItem: (item) => set((s) => ({ items: [...s.items, item] })),
  removeItem: (id) => set((s) => ({ items: s.items.filter((i) => i.id !== id) })),
  clear: () => set({ items: [] }),
}))
```

## Checklist for New Features

- [ ] Create `src/features/[name]/` directory
- [ ] Add `api/` with TanStack Query hooks
- [ ] Add `components/` with feature UI
- [ ] Add `types/index.ts` for feature types
- [ ] Add `stores/` if feature needs local state
- [ ] NO imports from other features
- [ ] Page in `app/` only composes feature components
- [ ] Use `@/` path alias for imports

## References

- [Bulletproof React](https://github.com/alan2207/bulletproof-react)
- [Next.js Project Structure](https://nextjs.org/docs/app/getting-started/project-structure)
- [Feature-Sliced Design](https://feature-sliced.design/)
