# Unity draws the City, exported to the web

The City is made with Unity and exported to the web, so the game is still played in the browser. It replaces Phaser. This is a personal project, not a product: we prefer having a visual editor and the features Unity brings ready-made over building them by hand on top of Phaser.

Unity draws only the City. The React web stays around it, with the login, the pages, the chats and every call to the API, and loads Unity's web build in the page where Phaser was. So the Cognito login, the API client and its generated types ([ADR-0008](0008-openapi-schema-is-the-api-web-contract.md)) stay as they are, and Unity never handles a token.

## Considered Options

- **Stay with Phaser**: lighter, and only code, but everything Unity's editor gives would be built by hand.
- **Godot**: also exports to the web and its scenes are easier to read in a pull request; rejected, the user prefers Unity's features.
- **The whole game in Unity, with no React**: rejected, it would redo the login, the API client and the text-heavy chats, which already have a place on the web.

## Consequences

- The web build is heavier to download than Phaser's.
- Unity's scenes are hard to review in a pull request, and some work can only be done in the Unity editor, by hand.
- Building in CI needs a Unity license there. Until that is decided, the checks on pull requests do not build the Unity project.
