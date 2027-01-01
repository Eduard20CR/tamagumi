# Liquibase owns the database schema

Every change to the database schema (tables, columns, indexes, extensions) is a Liquibase changeset, applied by hand with the Liquibase CLI. The API reads and writes rows but never creates or alters the schema: no Alembic and no `create_all()`; its SQLAlchemy models only describe tables Liquibase already made. We picked Liquibase over Alembic because the user has used it on several projects, it has always worked well, and it is reliable. The cost is a second tool, in Java, next to a Python backend, and models that can drift from the real schema.

## Layout

The project lives in `db/`, was created with `liquibase init project`, and Liquibase runs from there.

- `db/liquibase.properties` holds the connection and defaults, never a secret. The password comes from `LIQUIBASE_COMMAND_PASSWORD`, and any `LIQUIBASE_COMMAND_*` variable overrides the file.
- `db/changelog-root.yaml` is the master changelog. It lists every changeset with its own `include`, in the order they run.
- Changesets are YAML files named `db/changelogs/<version>/NNN-<name>.yaml`, grouped by version folder starting with `v1.0.0/`.

We chose this layout because it is the one the Liquibase CLI creates and documents, and version folders keep the changesets of each release together. The cost is one `include` line per changeset, written by hand.
