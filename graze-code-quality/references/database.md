# Database Patterns

## Table of Contents
1. [Schema Organization](#schema-organization)
2. [Table Definitions](#table-definitions)
3. [Relations](#relations)
4. [Query Patterns](#query-patterns)
5. [Enums](#enums)

## Schema Organization

### Directory Structure
```
lib/pg/
├── index.ts           # Database instance export
└── schema/
    ├── index.ts       # Barrel export all schemas
    ├── enums.ts       # Shared enum definitions
    ├── relations.ts   # Table relationships
    ├── users.ts       # User table
    ├── accounts.ts    # OAuth accounts
    ├── sessions.ts    # User sessions
    ├── codes.ts       # Referral codes
    └── verifications.ts
```

### Barrel Export Pattern
```typescript
// schema/index.ts
export * from './enums'
export * from './users'
export * from './accounts'
export * from './sessions'
export * from './codes'
export * from './verifications'
export * from './relations'
```

### Database Instance
```typescript
// lib/pg/index.ts
import { drizzle } from 'drizzle-orm/bun-sql'
import { SQL } from 'bun'
import * as schema from './schema'
import { env } from '@/lib/env'

const client = new SQL(env.POSTGRES_URL)

export const db = drizzle({
  client,
  schema,
  logger: env.NODE_ENV === 'development',
})
```

## Table Definitions

### Standard Table Pattern
```typescript
// schema/users.ts
import { pgTable, text, timestamp, uuid, index, uniqueIndex } from 'drizzle-orm/pg-core'
import { InferSelectModel } from 'drizzle-orm'
import { userRoleEnum } from './enums'

export const users = pgTable(
  'users',
  {
    // Primary key - always UUID with random default
    id: uuid('id').defaultRandom().primaryKey(),

    // Required fields
    email: text('email').notNull().unique(),
    name: text('name').notNull(),

    // Optional fields
    username: text('username').unique(),
    image: text('image'),
    banner: text('banner'),
    bio: text('bio'),

    // Enum fields
    role: userRoleEnum('user_role').default('guest').notNull(),

    // Timestamps - always with timezone
    createdAt: timestamp('created_at', { withTimezone: true }).defaultNow().notNull(),
    updatedAt: timestamp('updated_at', { withTimezone: true }).defaultNow().notNull(),
    deletedAt: timestamp('deleted_at', { withTimezone: true }),  // Soft delete
  },
  (t) => [
    // Indexes for common queries
    index('idx_user_email').on(t.email),
    index('idx_user_username').on(t.username),
    index('idx_user_created_at').on(t.createdAt),
    index('idx_user_deleted_at').on(t.deletedAt),
  ]
)

// Type inference - eliminates manual type definitions
export type User = InferSelectModel<typeof users>
```

### Foreign Key Pattern
```typescript
// schema/codes.ts
export const codes = pgTable(
  'codes',
  {
    id: uuid('id').defaultRandom().primaryKey(),
    value: text('value').notNull().unique(),

    // Foreign keys
    userId: uuid('user_id')
      .notNull()
      .references(() => users.id, { onDelete: 'cascade' }),
    refereeId: uuid('referee_id')
      .references(() => users.id, { onDelete: 'set null' }),

    createdAt: timestamp('created_at', { withTimezone: true }).defaultNow().notNull(),
    usedAt: timestamp('used_at', { withTimezone: true }),
  },
  (t) => [
    index('idx_code_user_id').on(t.userId),
    index('idx_code_referee_id').on(t.refereeId),
    index('idx_code_value').on(t.value),
    index('idx_code_user_referee').on(t.userId, t.refereeId),
  ]
)

export type Code = InferSelectModel<typeof codes>
```

## Relations

### Defining Relations
```typescript
// schema/relations.ts
import { defineRelations } from 'drizzle-orm'
import * as schema from './index'

export const relations = defineRelations(schema, ({ one, many }) => ({
  // User has many sessions, accounts, codes
  users: {
    sessions: many(schema.sessions),
    accounts: many(schema.accounts),
    codes: many(schema.codes, { relationName: 'userCodes' }),
    referrals: many(schema.codes, { relationName: 'referrerCodes' }),
  },

  // Session belongs to user
  sessions: {
    user: one(schema.users, {
      fields: [schema.sessions.userId],
      references: [schema.users.id],
    }),
  },

  // Account belongs to user
  accounts: {
    user: one(schema.users, {
      fields: [schema.accounts.userId],
      references: [schema.users.id],
    }),
  },

  // Code belongs to user and optionally referee
  codes: {
    user: one(schema.users, {
      fields: [schema.codes.userId],
      references: [schema.users.id],
      relationName: 'userCodes',
    }),
    referee: one(schema.users, {
      fields: [schema.codes.refereeId],
      references: [schema.users.id],
      relationName: 'referrerCodes',
    }),
  },
}))
```

## Query Patterns

### Find One
```typescript
const user = await db.query.users.findFirst({
  where: eq(users.email, email),
})

const code = await db.query.codes.findFirst({
  where: and(
    eq(codes.value, normalizedValue),
    isNull(codes.refereeId)
  ),
})
```

### Select with Conditions
```typescript
import { eq, and, isNull, desc } from 'drizzle-orm'

const activeCodes = await db
  .select()
  .from(codes)
  .where(and(
    eq(codes.userId, userId),
    isNull(codes.usedAt)
  ))
  .orderBy(desc(codes.createdAt))
```

### Update with Safety Guards
```typescript
// Atomic update with conditions
const result = await db
  .update(codes)
  .set({
    refereeId: userId,
    usedAt: new Date(),
  })
  .where(and(
    eq(codes.value, normalizedValue),
    isNull(codes.refereeId)  // Safety: only update if not already used
  ))
  .returning()
```

### Batch Insert
```typescript
await db
  .insert(codes)
  .values(newCodes.map(value => ({
    value,
    userId,
  })))
  .onConflictDoNothing()  // Handle duplicate codes gracefully
```

### With Relations (Eager Loading)
```typescript
const userWithCodes = await db.query.users.findFirst({
  where: eq(users.id, userId),
  with: {
    codes: true,
    sessions: {
      where: gt(sessions.expiresAt, new Date()),
    },
  },
})
```

## Enums

### Defining Enums
```typescript
// schema/enums.ts
import { pgEnum } from 'drizzle-orm/pg-core'

export const userRoleEnum = pgEnum('user_role', [
  'owner',
  'admin',
  'member',
  'guest',
])
```

### Using Enums
```typescript
// In table definition
role: userRoleEnum('user_role').default('guest').notNull(),

// In queries
const admins = await db
  .select()
  .from(users)
  .where(eq(users.role, 'admin'))
```

### TypeScript Type from Enum
```typescript
// If needed, extract type from enum
type UserRole = 'owner' | 'admin' | 'member' | 'guest'
```
