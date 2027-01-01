# The world runs only while the User is present

Nothing happens in a User's Café while the game is closed or paused: no Customers come, and nothing is worked out on return. We chose this because the project exists to learn AI engineering, not to run a simulation: it needs no queues, no cron and no catch-up logic, and keeps LLM costs tied to time actually played.

## Considered Options

- **Catch-up on open**: work out what happened while the User was away when they come back. Rejected: extra design (how many events, how to cap cost) for no learning value.
- **Server loop or cron**: rejected, it needs infrastructure we chose not to run, and spends tokens while nobody is watching.
