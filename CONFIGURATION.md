# Configuration Guide

SMP Reborn uses YAML configuration resources. YAML is indentation-sensitive: use spaces, preserve nesting and avoid tabs.

## Safe editing procedure

1. Stop the server before changing core configuration unless the specific setting is documented as reloadable.
2. Back up the complete plugin data directory.
3. Edit one file at a time.
4. Preserve key names and indentation.
5. Validate the YAML structure.
6. Start the server and inspect console output.
7. Test the affected feature in-game.
8. Keep a copy of the previous working configuration.

Paper's configuration model and plugin configuration conventions are documented in the [PaperMC configuration guide](https://docs.papermc.io/paper/dev/plugin-configurations/).

## Configuration files in the supplied source snapshot

The uploaded source archive contains the following resource files. The exact files generated at runtime may depend on the plugin build and its save-resource logic.

| File | Configuration domain |
|---|---|
| `config.yml` | Main settings, language, debug and server identity |
| `database.yml` | SQLite/MySQL/MariaDB connection settings |
| `modules.yml` | Individual module activation |
| `permissions.yml` | Permission group/reference configuration |
| `messages.yml` | Player-facing messages and formatting |
| `audit.yml` | Audit logging and retention |
| `security.yml` | Security and limits |
| `anticheat.yml` | Anti-cheat settings |
| `auction.yml` | Auction limits, prices, duration and tax |
| `chat.yml` | Chat format, anti-spam, filter and announcements |
| `duels.yml` | Duel kit and duration settings |
| `economy.yml` | Starting balance, payments and banking |
| `gameplay.yml` | Hammer, vein miner, Ender Chest and shards |
| `homes.yml` | Home limits |
| `kits.yml` | Kit definitions |
| `leaves.yml` | Leaf disappearance behavior |
| `market.yml` | Weekly market and rates |
| `moderation.yml` | Moderation defaults and logging |
| `orders.yml` | Purchase order limits, fees, expiration and notifications |
| `professions.yml` | Legacy job counters/settings; source comments state jobs are disabled |
| `quests.yml` | Daily and weekly quests |
| `rankprogress.yml` | Rank progression and mission categories |
| `regions.yml` | WorldGuard region settings |
| `rewards.yml` | Daily and weekly reward settings |
| `rtpq.yml` | RTP queue settings |
| `scoreboard.yml` | Sidebar and placeholder lines |
| `servertools.yml` | Server tools such as clearlag, stacking, border and performance |
| `settings.yml` | Player preferences |
| `shop.yml` | Shop tax, dynamic pricing, forced prices and tooltip settings |
| `tablist.yml` | Tablist header and footer |
| `teleport.yml` | Teleport warmup, cancellation and RTP settings |
| `tripwire.yml` | String/tripwire duplication settings |
| `warps.yml` | Warp permission settings |
| `worlds.yml` | World borders, spawn protection and inventory groups |

## Shop catalogues

The supplied source snapshot contains catalogue files under `shops/`, including categories such as blocks, decoration, dyes, enchanting, farming, food, mobs, music, ores, potions, redstone, spawn eggs and workstations. The updated project inventory reports 15 shop YAML catalogues.

Do not assume the names or count in a different build are identical. Use the generated files from the exact release.

## Module configuration

`modules.yml` controls per-module activation in the supplied source. Review dependencies before disabling a module used by another system.

## Database configuration

See [DATABASE.md](DATABASE.md). Do not publish database credentials, passwords or connection strings in a public repository.

## Reloading

Only use reload functionality documented by the installed version. Some settings, integrations and database components may require a full server restart. If unsure, stop the server cleanly, back up data and restart after editing.
