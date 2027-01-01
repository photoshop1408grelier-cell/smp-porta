# Module Architecture

SMP Reborn is designed around a modular architecture. The updated project inventory reports **41 registered modules**.

A registered module is a component known to the module registry. It does not necessarily mean that the module is enabled, fully configured or available to every player.

## Module lifecycle concepts

- **Registration:** the module is known to the plugin.
- **Activation:** the module is enabled by configuration and its requirements are met.
- **Initialization:** the module prepares services, listeners, commands or data access.
- **Operation:** the module handles its supported functionality.
- **Shutdown:** the module releases resources and closes its services.

## Feature domains

The project groups functionality into domains such as:

| Domain | Responsibilities |
|---|---|
| Economy | Balances, transfers, banking and financial records |
| Shop | Buying, selling, catalogues and pricing |
| Auction | Listings, purchases and expiration |
| Commerce | Player trading and market activity |
| Orders | Purchase orders |
| Teleport | Requests, homes, spawn, warps and RTP |
| Profile | Player profile and statistics |
| Progression | XP, levels and rank progression |
| Missions | Mission and quest interfaces |
| Collections | Collection tracking and rewards |
| Kits | Kit definitions, cooldowns and delivery |
| Rewards | Reward menus and distribution |
| Delivery | Persistent delivery/inbox behavior |
| Moderation | Sanctions, reports and staff actions |
| Anti-cheat | Movement-related checks and alerts |
| Protection/claims | Claim-related and protection integrations |
| Regions | Region administration hooks |
| Worlds | World management |
| Duels | Player duels |
| BedWars | Optional mini-game module |
| Chat/social | Messaging, identity, mail and social tools |
| Voice | Optional voice integration |
| Placeholders | Placeholder integration |
| Schematics | Local schematic functionality |
| Gameplay/survival | Shards, tools and survival enhancements |

## Enabling and disabling modules

1. Back up the plugin data directory.
2. Inspect `modules.yml`.
3. Check whether another module depends on the target module.
4. Change the relevant setting.
5. Restart the server unless the installed version explicitly supports safe live changes.
6. Review startup logs.
7. Test the commands and features associated with the module.

The source snapshot documents a module GUI through the `/churros` administration interface and module-related subcommands. Verify exact syntax using the installed version's help output.

## Optional modules

The supplied source README identifies BedWars and authentication as optional modules disabled by default in that source revision. Do not assume this default remains unchanged in a later build; inspect the current `modules.yml`.

## Extending the architecture

When adding a module:
- Keep responsibilities focused.
- Declare configuration defaults.
- Define required dependencies.
- Register commands and listeners through the established lifecycle.
- Validate permission checks.
- Add tests for normal and failure paths.
- Document activation and operational requirements.
