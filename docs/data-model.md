# Data model

Only `users` exists. The rest is the plan, and each pull request that builds a table adds its exact columns under "Tables".

```mermaid
erDiagram
  USERS ||--o{ CUSTOMERS : "has"
  CUSTOMERS ||--o{ VISITS : "makes"
  CUSTOMERS ||--o{ MEMORIES : "keeps"
  VISITS ||--o{ SALES : "includes"
  PRODUCTS ||--o{ SALES : "sold in"
```

| Entity | What it is |
|--------|------------|
| USERS | The person who logs in and owns the Café. |
| CUSTOMERS | Each Customer: their name and Personality. |
| PRODUCTS | The coffees and desserts on the Menu, with their price. |
| VISITS | Each time a Customer comes to the Café, with what was said. |
| SALES | Each Product sold in a Visit, and the price paid. |
| MEMORIES | What a Customer remembers. Embeddings are added with RAG. |

## Tables

### users

Created by `db/changelogs/v1.0.0/002-create-users.yaml`. One row per User, added the first time they log in. No email is stored: Cognito keeps it.

| Column | Type | Rules |
|--------|------|-------|
| `id` | `uuid` | Primary key, default `gen_random_uuid()` |
| `cognito_sub` | `text` | Not null, unique: the User's `sub` in Cognito |
| `name` | `text` | Not null, 1 to 50 characters, not unique, no default: the name Customers call the User by |
| `created_at` | `timestamptz` | Not null, default `now()` |
