# Tamagumi

A 2D world where one person watches over a city like a god: its residents talk with them and with each other, each with their own personality and memory.

## Language

### People

**User**:
The person who logs in and watches over their City like a god: from outside, with no character of their own in it, they create Residents, talk with them and step in when they want. A Resident belongs to exactly one User, and Users never meet each other. A User has a name, the one their Residents call them by.
_Avoid_: God, owner, player, mayor; username, nickname or display name for the User's name

### Residents

**Resident**:
A virtual person who lives in the City, with their own personality, needs, health and memories.
_Avoid_: Gummy, person, citizen, character, NPC, Sim

**Personality**:
The traits that set how a Resident speaks and behaves, picked from a fixed catalogue when they are created, by the User or at random.
_Avoid_: Character, temperament, profile

**Quirk**:
A random trait a Resident gets when they are created, such as a catchphrase or a way of speaking, that sets them apart from Residents with the same Personality.
_Avoid_: Catchphrase, tic, flavor

**Need**:
A state of a Resident that gets worse over time until someone attends to it: hunger, cleanliness and fun.
_Avoid_: Stat, meter, status

**Health**:
How much harm a Resident can still take before they die; hits from other Residents lower it.
_Avoid_: Life, HP, hit points

**Death**:
The permanent end of a Resident, when their Needs are neglected or their Health runs out.
_Avoid_: Game over, despawn

**Burial**:
The User's act of taking a dead Resident out of the City. Until then, their body stays where they died.
_Avoid_: Delete, remove, funeral

**Release**:
The User's act of sending a living Resident away from the City for good, freeing their place.
_Avoid_: Delete, remove, abandon, kick out

### Places

**City**:
The one shared place where all of a User's Residents live together, move around and meet.
_Avoid_: Park, town, map, zone, world, habitat

### Time

**Turn**:
A beat of world time, every few minutes while the User has the game open, in which each living Resident chooses one Action. No time passes while the game is closed or paused.
_Avoid_: Tick, round, cycle

**Action**:
One thing a Resident can choose to do in a Turn, from a fixed list that grows over time.
_Avoid_: Move, command, behavior

**Memory**:
Something a Resident lived, did, saw or was told, kept by that Resident alone. Every living Resident sees what happens in the City; what the User tells one Resident in a chat, the others learn only if someone tells them.
_Avoid_: History, log, knowledge

### Relationships

**Affinity**:
How much one Resident likes another, or likes the User, measured in one direction: A's Affinity for B can differ from B's for A. Both what is said and what is done change it.
_Avoid_: Friendship, relationship, bond, love
