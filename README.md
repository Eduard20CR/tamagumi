# Tamagumi

## Vision

### Problem

Learning AI engineering from articles and toy examples leaves gaps: calling an LLM safely, giving it a personality, memory, tools, other agents to talk to, and keeping it in check, cheap and observable. Tamagumi is a game built to learn those things by doing them.

### Who it is for

One User who logs in and watches over their own City. Users never meet each other.

### What it does

Tamagumi is a 2D world: a City where virtual people, the Residents, live their lives. The User watches over it like a god, from outside and with no character of their own: they create Residents, talk with them and step in when they want ([ADR-0012](docs/adr/0012-a-city-of-residents-instead-of-virtual-pets.md)).

A City has up to 6 Residents (the limit is configurable). Each one is created with a name, a Personality, a look and a random Quirk, and has Needs (hunger, cleanliness, fun), Health, their own Memories and an Affinity for the User and for every other Resident. At first the User talks with them and attends to their Needs. Later, Residents will choose their own Actions, and talk and fight with each other. A Resident can die from neglected Needs or at the hands of another; their body stays in the City until the User buries them. Time only passes while the User has the game open.

The City starts small and grows a piece at a time.

### Success

The project works if each AI engineering concept below is built into the game and understood:

1. Calling an LLM from a server, with the API key never in the browser.
2. Prompts: each Resident's Personality lives in their prompt.
3. Structured output: the LLM answers in validated JSON.
4. Short-term memory: each Resident's conversation, with summaries when it gets too long.
5. Embeddings and RAG with pgvector: a Resident pulls up only the Memories that matter.
6. An agent with tools: a Resident chooses their own Actions.
7. Multiple agents: Residents talk to each other and react based on their Personalities.
8. Evals: tests that check each Resident stays in character, remembers correctly and returns valid JSON.
9. Guardrails: limits on what Residents can say and do.
10. Costs and tokens: what each conversation costs, kept in check.
11. Observability: every LLM call logged with its prompt, answer, time and cost.

Not in scope for now: queues, Redis, cron, Users meeting each other. Maybe later: Twitch.

## How to run it locally

### The database

You need Docker and the [Liquibase CLI](https://docs.liquibase.com/start/install/home.html). Only Postgres runs in Docker; Liquibase, the API and the web run on your machine.

1. Copy the templates and set your own values in each. Every piece has its own `.env`, and no piece reads another's:

   ```sh
   cp .env.example .env                    # Docker Compose: POSTGRES_*
   cp db/.env.example db/.env              # Liquibase: LIQUIBASE_COMMAND_PASSWORD
   cp apps/api/.env.example apps/api/.env  # the API: DATABASE_URL and COGNITO_*
   cp apps/web/.env.example apps/web/.env  # the web: VITE_COGNITO_*
   ```

   Each `.env.example` explains its variables. The same database password goes in the first three files. The Cognito values come from `terraform output` ([infra/README.md](infra/README.md#where-each-output-goes)). Every `.env` is ignored by git.

2. Start Postgres with pgvector. Its data is kept in the `db-data` volume:

   ```sh
   docker compose up -d
   ```

3. Apply the changelog with the standard Liquibase command. Run it from the repo root as shown: inside `db/`, where Liquibase finds `liquibase.properties`, it loads `db/.env` and runs `liquibase update`. The parentheses keep those variables out of your shell:

   ```sh
   (cd db && set -a && . ./.env && set +a && liquibase update)
   ```

   `db/liquibase.properties` holds the connection and defaults, with no password. Liquibase reads the password from `LIQUIBASE_COMMAND_PASSWORD` in `db/.env`. Any `LIQUIBASE_COMMAND_*` variable overrides the same setting in `liquibase.properties`.

4. Check that pgvector is enabled:

   ```sh
   docker compose exec db sh -c 'psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -c "\dx vector"'
   ```

The Liquibase project in `db/` was created with `liquibase init project` ([ADR-0006](docs/adr/0006-liquibase-project-layout.md)):

```
db/
├── liquibase.properties      connection and defaults, no secrets
├── changelog-root.yaml       master changelog, includes the changesets in order
└── changelogs/
    └── v1.0.0/
        ├── 001-enable-pgvector.yaml
        └── 002-create-users.yaml
```

Every schema change is a new changeset in `db/changelogs/<version>/NNN-<name>.yaml`, added at the end of `db/changelog-root.yaml` with its own `include` ([ADR-0005](docs/adr/0005-liquibase-owns-the-database-schema.md)).

To stop the database, run `docker compose down`. Add `-v` to also delete its data.

### The API

You need [uv](https://docs.astral.sh/uv/). It installs the Python version in `apps/api/.python-version` if you do not have it. The API reads its settings, `DATABASE_URL` and the three `COGNITO_*`, from the environment or from `apps/api/.env` (see `apps/api/.env.example`), and does not start without them. Locally, `DATABASE_URL` is `postgresql://user:password@localhost:port/database`, with no `?query` part.

On Neon, paste the pooled URL as Neon gives it, with `?sslmode=require&channel_binding=require`: `postgresql://<user>:<password>@<endpoint>-pooler.<region>.aws.neon.tech/<db>?sslmode=require&channel_binding=require`.

1. Install the dependencies:

   ```sh
   cd apps/api
   uv sync
   ```

2. With the database running and its changelog applied, start the API:

   ```sh
   uv run uvicorn app.main:app --reload
   ```

3. Check that it reaches the database:

   ```sh
   curl http://127.0.0.1:8000/api/status
   ```

   It answers `{"status":"ok","database":"ok","pgvector":"<version>"}`, or 503 with `{"status":"error","database":"unreachable"}` if the database does not answer. The interactive API docs are at http://127.0.0.1:8000/docs.

### The web

You need Node 24 LTS (the version in `apps/web/.nvmrc`; with nvm, run `nvm use` in `apps/web`) and npm. The web reads the three `VITE_COGNITO_*` settings from `apps/web/.env` (see `apps/web/.env.example`), and does not start without them. In development, Vite's dev server sends every path under `/api` to the API at `http://127.0.0.1:8000`, so the browser calls its own origin and there is no CORS.

1. Install the dependencies:

   ```sh
   cd apps/web
   npm ci
   ```

2. With the API running, start the web:

   ```sh
   npm run dev
   ```

3. Open http://localhost:5173. The Home page lets you log in or sign up, and then http://localhost:5173/app shows the empty City, which the web still calls the Park. The API status page, http://localhost:5173/status, shows "API ok · pgvector <version>", or "API error" with the reason when the API or its database does not answer.

### The game

The Unity project is not in the repo yet (#159). You need [Unity Hub](https://unity.com/download) and Unity 6, with its **Web Build Support** module.

To create it, once:

1. In Unity Hub, create a 2D project named `game` inside `apps/`, so it ends up in `apps/game`.
2. Save its scene as `Assets/Scenes/City.unity`, and leave it as the only one in the build's scene list.
3. In the Web tab of **Project Settings > Player**, under **Publishing Settings**, set **Compression Format** to **Disabled**: Vite's dev server does not send the headers that compressed files need.

To export it to the web, open **File > Build Profiles**, choose **Web**, press **Switch Platform** the first time and then **Build**, and pick the folder `apps/web/public/unity`. It must have that exact name, because Unity names the files after it. The exported files are not kept in git: export the game once after cloning the repo, and again after changing it.

## How to test it

### The API

From `apps/api`, one command each:

```sh
uv run pytest                 # tests
uv run ruff check .           # lint
uv run ruff format --check .  # format (run `uv run ruff format .` to fix)
uv run mypy                   # type check, strict
```

The tests do not need the database: they swap each repository for a fake.

### The web

From `apps/web`, one command each:

```sh
npm test                # tests, with Vitest
npm run lint            # lint, with ESLint
npm run format          # format, with Prettier (run `npx prettier . --write` to fix)
npm run typecheck       # type check, with tsc --noEmit
npm run build           # production build in dist/
```

The tests do not need the API: MSW answers `/api/status` and `/api/me`, and Phaser, which cannot draw in jsdom, is replaced by a fake.

### The web's API types

The web's types for the API are generated from the API's OpenAPI schema into `apps/web/src/api/schema.d.ts`, which is committed and never edited by hand ([ADR-0008](docs/adr/0008-openapi-schema-is-the-api-web-contract.md)). After changing the API's models or routes, regenerate it from the repo root and commit the result:

```sh
./scripts/generate-api-types.sh
```

It needs uv and the web's dependencies installed (`npm ci` in `apps/web`), but no server and no database.

The **Check OpenAPI contract** workflow (`.github/workflows/openapi-contract.yml`) runs this script on every pull request to `main` and fails the pull request if the committed `schema.d.ts` is stale.

## How it is deployed

Not set up yet. The app will run on AWS, with its database on Neon. Its AWS infrastructure is Terraform code in `infra/`, for now the bucket for the Terraform state and the Cognito User Pool; [infra/README.md](infra/README.md) explains how to apply it.

## Documentation

- [Glossary](GLOSSARY.md)
- [Architecture](docs/architecture.md)
- [Data model](docs/data-model.md)
- [Decisions (ADR)](docs/adr/)
