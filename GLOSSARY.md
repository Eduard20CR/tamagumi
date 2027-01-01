# Tamagumi

A 2D café game: the User runs a café, sells coffee and desserts, and talks with customers who have their own personality and memory.

## Language

**User**:
The person who logs in and plays as the owner of their Café: they serve the Customers and talk with them. Users never meet each other. A User has a name, the one their Customers call them by.
_Avoid_: Player, owner, barista; username, nickname or display name for the User's name

**Café**:
The one place where the game happens. Each User has one.
_Avoid_: Shop, store, restaurant, City, Park

**Customer**:
A virtual person, played by the LLM, who comes to the Café, talks and buys.
_Avoid_: Client, guest, Resident, Gummy, character, NPC

**Personality**:
The traits that set how a Customer speaks and behaves.
_Avoid_: Character, temperament, profile

**Product**:
A coffee or a dessert the Café sells, with its price.
_Avoid_: Item, good, article

**Menu**:
All the Products the Café sells.
_Avoid_: Catalogue, inventory

**Visit**:
One stay of a Customer in the Café, from when they arrive until they leave.
_Avoid_: Session, turn

**Sale**:
A Product a Customer bought, at the price they paid.
_Avoid_: Order, transaction, purchase

**Memory**:
Something a Customer lived or was told, kept by that Customer alone and remembered in later Visits.
_Avoid_: History, log, knowledge
