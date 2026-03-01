# API Patterns

## Table of Contents
1. [API Routes](#api-routes)
2. [Server Actions](#server-actions)
3. [React Query](#react-query)
4. [Error Handling](#error-handling)
5. [Authentication](#authentication)

## API Routes

### Directory Structure
```
app/api/
├── auth/[...all]/route.ts   # Auth handler (catch-all)
└── health/route.ts          # Health check
```

### Basic Route Pattern
```typescript
// app/api/health/route.ts
import { NextResponse } from 'next/server'

export async function GET() {
  const body = {
    status: 'ok',
    timestamp: new Date().toISOString(),
  }
  return NextResponse.json(body, { status: 200 })
}
```

### Health Check Pattern
```typescript
// Parallel service checks with graceful failure handling
export async function GET() {
  const [postgresResult, redisResult] = await Promise.allSettled([
    pingPostgres(),
    pingRedis(),
  ])

  const postgres = postgresResult.status === 'fulfilled'
    ? { status: 'ok' }
    : { status: 'error', message: toMessage(postgresResult.reason) }

  const redis = redisResult.status === 'fulfilled'
    ? { status: 'ok' }
    : { status: 'error', message: toMessage(redisResult.reason) }

  const allOk = postgres.status === 'ok' && redis.status === 'ok'

  return NextResponse.json(
    {
      status: allOk ? 'ok' : 'error',
      services: { postgres, redis },
      timestamp: new Date().toISOString(),
    },
    { status: allOk ? 200 : 503 }
  )
}

function toMessage(e: unknown): string {
  return e instanceof Error ? e.message : String(e)
}
```

### Auth Route (Catch-all)
```typescript
// app/api/auth/[...all]/route.ts
import { toNextJsHandler } from 'better-auth/next-js'
import { auth } from '@/lib/auth'

export const { GET, POST } = toNextJsHandler(auth.handler)
```

## Server Actions

### File Organization
```
actions/
└── code.ts    # Referral code actions
```

### Basic Server Action Pattern
```typescript
// actions/code.ts
'use server'

import { db } from '@/lib/pg'
import { codes } from '@/lib/pg/schema'
import { eq, and, isNull } from 'drizzle-orm'

type CodeStatus = 'valid' | 'used' | 'invalid'

export async function validateCode(
  raw: string
): Promise<{ valid: boolean; status: CodeStatus; normalized?: string }> {
  // Normalize input
  const normalized = raw.trim().toUpperCase().replace(/[^A-Z0-9]/g, '')

  if (!normalized || normalized.length !== 6) {
    return { valid: false, status: 'invalid' }
  }

  // Query database
  const code = await db.query.codes.findFirst({
    where: eq(codes.value, normalized),
  })

  if (!code) {
    return { valid: false, status: 'invalid' }
  }

  if (code.refereeId) {
    return { valid: false, status: 'used' }
  }

  return { valid: true, status: 'valid', normalized }
}
```

### Mutation with Safety Guards
```typescript
export async function consumeCode(rawValue: string, userId: string): Promise<boolean> {
  // Validate first
  const validation = await validateCode(rawValue)
  if (!validation.valid || !validation.normalized) {
    throw new Error(`Invalid code: ${validation.status}`)
  }

  // Atomic update with conditions
  const result = await db
    .update(codes)
    .set({
      refereeId: userId,
      usedAt: new Date(),
    })
    .where(and(
      eq(codes.value, validation.normalized),
      isNull(codes.refereeId)  // Double-check not already used
    ))
    .returning()

  return result.length > 0
}
```

### Batch Generation
```typescript
export async function generateReferralCodes(
  userId: string,
  count = 5
): Promise<string[]> {
  const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'  // Exclude ambiguous chars
  const generated = new Set<string>()

  while (generated.size < count) {
    const bytes = new Uint8Array(6)
    crypto.getRandomValues(bytes)
    const code = Array.from(bytes)
      .map(b => chars[b % chars.length])
      .join('')
    generated.add(code)
  }

  const newCodes = Array.from(generated)

  await db
    .insert(codes)
    .values(newCodes.map(value => ({ value, userId })))
    .onConflictDoNothing()

  return newCodes
}
```

## React Query

### Provider Setup
```typescript
// components/providers/react-query-provider.tsx
'use client'

import { QueryClient, QueryClientProvider } from '@tanstack/react-query'

function makeQueryClient() {
  return new QueryClient({
    defaultOptions: {
      queries: {
        staleTime: 60 * 1000,  // 60 seconds
      },
    },
  })
}

let browserQueryClient: QueryClient | undefined = undefined

function getQueryClient() {
  if (typeof window === 'undefined') {
    // Server: always make a new query client
    return makeQueryClient()
  }
  // Browser: reuse existing client
  if (!browserQueryClient) {
    browserQueryClient = makeQueryClient()
  }
  return browserQueryClient
}

export function ReactQueryProvider({ children }: { children: React.ReactNode }) {
  const queryClient = getQueryClient()
  return (
    <QueryClientProvider client={queryClient}>
      {children}
    </QueryClientProvider>
  )
}
```

### Query Hook Pattern
```typescript
// hooks/use-user.ts
import { useQuery } from '@tanstack/react-query'

export function useUser(userId: string) {
  return useQuery({
    queryKey: ['user', userId],
    queryFn: () => fetchUser(userId),
    enabled: !!userId,
  })
}
```

### Mutation Hook Pattern
```typescript
import { useMutation, useQueryClient } from '@tanstack/react-query'
import { consumeCode } from '@/actions/code'

export function useConsumeCode() {
  const queryClient = useQueryClient()

  return useMutation({
    mutationFn: ({ code, userId }: { code: string; userId: string }) =>
      consumeCode(code, userId),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['codes'] })
    },
  })
}
```

## Error Handling

### Server Action Errors
```typescript
// Throw errors for validation failures
export async function validateCode(raw: string) {
  if (!raw) {
    throw new Error('Code is required')
  }
  // ... validation logic
}

// Catch in client components
try {
  await validateCode(input)
} catch (error) {
  toast.error(error instanceof Error ? error.message : 'Validation failed')
}
```

### API Route Errors
```typescript
export async function GET() {
  try {
    const data = await fetchData()
    return NextResponse.json(data)
  } catch (error) {
    return NextResponse.json(
      { error: error instanceof Error ? error.message : 'Unknown error' },
      { status: 500 }
    )
  }
}
```

### Promise.allSettled for Multiple Services
```typescript
const results = await Promise.allSettled([
  checkService1(),
  checkService2(),
  checkService3(),
])

const statuses = results.map((r, i) => ({
  service: services[i],
  ok: r.status === 'fulfilled',
  error: r.status === 'rejected' ? r.reason : undefined,
}))
```

## Authentication

### Better-Auth Configuration
```typescript
// lib/auth.ts
import { betterAuth } from 'better-auth'
import { drizzleAdapter } from 'better-auth/adapters/drizzle'
import { db } from '@/lib/pg'
import * as schema from '@/lib/pg/schema'

export const auth = betterAuth({
  database: drizzleAdapter(db, {
    provider: 'pg',
    schema,
  }),
  session: {
    expiresIn: 60 * 60 * 24 * 7,      // 7 days
    updateAge: 60 * 60 * 24,           // Update every day
    cookieCache: {
      enabled: true,
      maxAge: 5 * 60,                  // 5 minutes
    },
  },
  socialProviders: {
    twitter: {
      clientId: env.X_CLIENT_ID,
      clientSecret: env.X_CLIENT_SECRET,
    },
  },
})
```

### Auth Helpers
```typescript
// lib/auth.ts
export async function getCurrentUser(): Promise<User | null> {
  const session = await auth.api.getSession({
    headers: await headers(),
  })
  return session?.user ?? null
}

export async function getServerSession(): Promise<Session | null> {
  const session = await auth.api.getSession({
    headers: await headers(),
  })
  return session ?? null
}
```

### Client Auth
```typescript
// lib/auth-client.ts
import { createAuthClient } from 'better-auth/react'
import { env } from '@/lib/env'

export const authClient = createAuthClient({
  baseURL: env.NEXT_PUBLIC_APP_URL,
})

export const { signIn, signOut, useSession } = authClient
```

### Protected Routes
```typescript
// In page component
import { getCurrentUser } from '@/lib/auth'
import { redirect } from 'next/navigation'

export default async function ProtectedPage() {
  const user = await getCurrentUser()

  if (!user) {
    redirect('/login')
  }

  return <div>Welcome, {user.name}</div>
}
```
