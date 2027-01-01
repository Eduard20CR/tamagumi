# A café with Customers instead of a City

This replaces [ADR-0012](0012-a-city-of-residents-instead-of-virtual-pets.md). The game is now a café: the User is its owner, sells coffee and desserts, and talks with the Customers, who are played by the LLM. We chose this because a Customer's Visit is short and has a clear end (they come in, talk, buy or not, and leave), so it is quick to build and easy to evaluate, and it still gives room for memory, tools and Customers who talk with each other. The project exists to learn AI engineering, and a whole City delayed the first LLM call too much.

The web stays in React, with Phaser to draw the Café. There is no Unity: a game this simple does not need it.

## Consequences

- Residents, Needs, Health, Death, Burial, Release, Affinity, Turns and Actions are gone.
- [ADR-0001](0001-world-runs-only-while-user-is-present.md) still holds without Turns: Customers come only while the User has the game open, and nothing happens while it is closed.
- [ADR-0002](0002-llm-decides-code-executes.md) still holds: the Customer decides what to say and whether to buy; the code checks the Product and the price, and records the Sale.
- [ADR-0011](0011-memories-refer-to-the-user-by-role.md) still holds. Where it says "Gummy", read "Customer".
- Login with Cognito, FastAPI, Postgres and the infrastructure that already exist stay as they are.
