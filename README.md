# SMP REBORN 2.6.3
### The Ultimate All-in-One Minecraft SMP Ecosystem

**41 Registered Modules · 114 Commands · 152 Permission Nodes · 95 Passing Tests**

A powerful, modular and extensive Minecraft SMP plugin engineered to bring together economy, progression, trading, administration, social interactions, gameplay mechanics and server management within a unified ecosystem.

SMP Reborn is designed to provide server owners with a centralized platform for operating modern multiplayer survival environments.

Instead of depending on numerous disconnected plugins, SMP Reborn brings a broad collection of systems together through a structured Java architecture, configurable modules, persistent storage and integrated interfaces.

Whether you are building an economy-driven survival server, a competitive SMP, a community-oriented multiplayer experience or a customized survival environment, SMP Reborn provides an extensive foundation.

---

# 1. PROJECT OVERVIEW

## What is SMP Reborn?

SMP Reborn is an advanced all-in-one Minecraft server plugin developed for Paper.

Its architecture combines multiple gameplay and administration domains into a single project.

The ecosystem includes:

- Advanced economy and banking.
- Dynamic shops and player trading.
- Auction House and purchase orders.
- Player profiles and statistics.
- Progression and experience systems.
- Missions, quests and collections.
- Kits and reward distribution.
- Team management and shared banking.
- Teleportation and world navigation.
- Moderation and staff management.
- Anti-cheat functionality.
- Claims-related gameplay systems.
- Competitive leaderboards.
- Custom gameplay mechanics.
- Administrative interfaces.
- Database persistence.
- Optional third-party integrations.

## Project Statistics

| Metric | Value |
|---|---:|
| Registered modules | 41 |
| Declared commands | 114 |
| Declared permission nodes | 152 |
| Automated tests passed | 95 |
| Event handler annotations | 210 |
| Direct Maven dependencies | 12 |
| Bundled resources | 61 |
| YAML resources | 58 |
| TXT resources | 2 |
| Embedded JAR resources | 1 |
| Shop YAML catalogues | 15 |

The figures describe the project's registered architecture and declared resources. Module registration does not necessarily mean every module is enabled.

---

# 2. COMPLETE FEATURE ECOSYSTEM

## 2.1 Economy & Financial Management

SMP Reborn includes an integrated financial ecosystem designed to support a server-wide player economy.

### Player Economy

Players can interact with the financial system through dedicated commands and interfaces.

Main capabilities:

- Personal account balances.
- Player-to-player money transfers.
- Financial rankings.
- Economy administration.
- Persistent transaction records.
- Banking and account management.
- Deposits and withdrawals.

### Banking

The banking system extends the standard player balance with dedicated banking functionality.

Available functionality includes:

- Personal banking interface.
- Deposit operations.
- Withdrawal operations.
- Bank account information.
- Transaction history.
- Configurable interest mechanics.
- Interest limits.
- Financial administration.

### Financial Integrity

The economy implementation uses BigDecimal-based financial calculations.

Its transaction architecture includes validation and transaction management designed to protect financial operations against inconsistent states.

---

## 2.2 Shop & Commerce Ecosystem

SMP Reborn provides a centralized commerce system with multiple ways to buy and sell items.

### Main Shop

The shop provides an interactive interface for browsing available products.

Features include:

- Item purchasing.
- Item selling.
- Catalogue navigation.
- Item searching.
- Configurable prices.
- Multiple YAML shop catalogues.
- Dynamic pricing mechanics.
- Shop administration.

### Shop Configuration

The shop system uses 15 dedicated YAML catalogues according to the supplied project statistics.

These catalogues provide a structured way to organize shop content and manage item pricing.

### Selling System

Players have multiple selling interfaces:

- Individual item selling.
- Interactive selling GUI.
- Bulk inventory selling.
- Administrative price management.

### Dynamic Market

The market system includes economic mechanics intended to make prices respond to market conditions.

Relevant concepts include:

- Item stock.
- Supply and demand.
- Server economy conditions.
- Market price history.
- Weekly marketplace bonuses.

---

## 2.3 Auction House & Player Trading

SMP Reborn integrates an Auction House for player-driven commerce.

### Auction House

Players can list items and purchase listings from other players.

Main capabilities:

- Auction listings.
- Item purchasing.
- Listing expiration.
- Item searching.
- Listing sorting.
- Persistent auction information.
- Transaction validation.
- Duplicate-purchase protection.
- Expired listing recovery.

### Purchase Orders

The purchase order system introduces another trading mechanism through which players can manage buying requests.

### Player Shops

Player shops provide a dedicated system for player-driven commercial activity.

### Direct Trading

The integrated trading system provides a dedicated way for players to exchange items.

---

## 2.4 Player Profiles & Statistics

Each player can access a dedicated profile and statistical environment.

### Profiles

Player profiles centralize information and statistics.

Available systems include:

- Personal profile interface.
- Player statistics.
- Playtime information.
- Competitive rankings.
- Profile privacy settings.
- Streamer mode.

### Leaderboards

SMP Reborn includes several ranking interfaces.

The unified ranking system covers categories such as:

- Money.
- Kills.
- Shards.
- Playtime.
- Teams.
- Levels.

### Mining Rankings

The TopLuck system provides rankings related to mined diamonds and ancient debris.

---

## 2.5 Progression, Missions & Collections

SMP Reborn includes several progression-oriented systems.

### Player Levels

The level system provides player XP and progression management.

### Missions

Players can interact with mission-related systems.

The ecosystem includes:

- Mission prerequisites.
- Mission management.
- Daily and weekly quest interfaces.
- Progression-related systems.

### Collections

The collections system provides a dedicated environment for player collections.

It includes collection management and collection-related reward mechanics.

### Ranks

The rank management system provides access to rank-related functionality.

---

## 2.6 Kits & Rewards

The reward ecosystem centralizes several distribution systems.

### Kits

Players can access available kits through the kit system.

Administrative functionality includes kit creation and removal.

### Weekly Rewards

The weekly reward system provides recurring reward access.

### Rewards Menu

Players can access the rewards interface to manage available rewards.

### Delivery System

The delivery system provides a dedicated mechanism for managing player deliveries and reward distribution.

---

## 2.7 Teams & Social Ecosystem

SMP Reborn includes integrated social functionality.

### Teams

The team system provides player team management.

### Team Banking

The team banking system introduces shared financial functionality.

### Communication

Social communication features include:

- Private messaging.
- Message replies.
- Staff communication.
- Player ignoring.
- Player mail.

### Player Bounties

The bounty system provides player bounty functionality as part of the server economy and competitive ecosystem.

---

## 2.8 Teleportation & Navigation

The teleportation ecosystem centralizes player movement and navigation.

### Player Teleportation

- Teleportation requests.
- Incoming teleportation requests.
- Request acceptance.
- Request rejection.
- Request cancellation.

### Homes

Players can manage personal home locations.

- Home creation.
- Home listing.
- Home deletion.
- Home teleportation.

### Spawn

Dedicated server spawn functionality.

### Warps

Server warps and player warps provide additional navigation options.

### Random Teleportation

The RTP system provides random teleportation functionality.

The RTPQ system adds a queue-based approach to random teleportation.

### Death Recovery

The death-related navigation system provides access to the last death location.

---

## 2.9 World Management & Regions

SMP Reborn includes world-related and region-related administration functionality.

The ecosystem provides:

- World information.
- Region administration.
- Region-related management.
- World navigation.
- Spawn configuration.
- Warp management.
- World-related administrative tools.

Optional integrations can extend region functionality through supported external plugins.

---

## 2.10 Moderation & Staff Administration

SMP Reborn includes a centralized moderation ecosystem.

### Sanctions

- Player warnings.
- Warning history.
- Permanent bans.
- Temporary bans.
- Permanent mutes.
- Temporary mutes.
- Unban operations.
- Unmute operations.
- Player kicks.

### Staff Tools

- Player freezing.
- Player unfreezing.
- Staff invisibility.
- God mode.
- Player healing.
- Hunger restoration.
- Staff management.
- Staff communication.
- Staff activity logs.

### Reports

Players can submit reports through the report system.

Staff members can access report management functionality.

### Announcements

The broadcast system provides server-wide announcements.

---

## 2.11 Anti-Cheat & Gameplay Protection

SMP Reborn includes an anti-cheat module and dedicated management functionality.

The anti-cheat architecture provides a foundation for cheat-related detection and administrative management.

The project also includes:

- Anti-cheat configuration.
- Anti-cheat administration.
- Staff-related functionality.
- Protection-related management.
- Claim-related systems.

The precise detection coverage and effectiveness depend on the implemented checks and their runtime configuration.

---

## 2.12 Additional Gameplay Mechanics

SMP Reborn includes additional gameplay systems designed to extend standard survival gameplay.

These include:

- Shard management.
- Expanded Ender Chest functionality.
- Portable crafting.
- Vein mining.
- Hammer tools.
- Leaf disappearance settings.
- String and tripwire duplication settings.
- Player duels.
- BedWars functionality.
- Schematic-related commands.
- Protection management.

Some features are configurable or dependent on their respective modules.

---

# 3. COMPLETE COMMAND REFERENCE

SMP Reborn provides **114 declared commands**, organized into eight functional categories.

The following reference explains their intended purpose.

## 3.1 Administration & Configuration

| Command | Description |
|---|---|
| `/churros` | Central plugin administration command. Access plugin information, configuration and management functions. |
| `/set` | Access the initial server configuration process. |
| `/setname` | Configure the server's displayed name. |
| `/duper` | Open global string and tripwire duplication settings. |
| `/tripwireduper` | Manage tripwire duplication settings. |
| `/leavesdissapear` | Configure global leaf disappearance behavior. |
| `/topluck` | Access mining rankings for diamonds and ancient debris. |
| `/impersonate` | Access identity and helmet impersonation options. |
| `/adminmenu` | Open the administrative interface. |
| `/regions` | Manage WorldGuard regions and region selections. |
| `/stafflogs` | Access staff activity logs. |
| `/anticheat` | Access anti-cheat management. |
| `/lp` | Access permission management functionality. |
| `/role` | Manage server roles. |

## 3.2 Economy & Banking

| Command | Description |
|---|---|
| `/balance` | Display a player's balance and banking information. |
| `/pay` | Transfer money to another player. |
| `/baltop` | Display the richest players leaderboard. |
| `/bank` | Open banking information and transaction history. |
| `/deposit` | Deposit money into a bank account. |
| `/withdraw` | Withdraw money from a bank account. |
| `/eco` | Administrative economy operations and balance management. |

## 3.3 Commerce & Trading

| Command | Description |
|---|---|
| `/shop` | Open the main shop or search for an item. |
| `/sell` | Access the item-selling interface. |
| `/sellgui` | Open the interactive selling GUI. |
| `/sellall` | Sell all eligible items in a player's inventory. |
| `/shopadmin` | Administratively manage shop prices. |
| `/buy` | Access purchasing functionality. |
| `/ah` | Open the Auction House or list an item. |
| `/orders` | Manage purchase orders. |
| `/pshop` | Access player shops. |
| `/trade` | Exchange items with another player. |
| `/market` | Access market history. |
| `/weeklymarket` | Access weekly marketplace bonuses. |
| `/bounty` | Manage player bounties. |

## 3.4 Teleportation & Navigation

| Command | Description |
|---|---|
| `/tpa` | Request teleportation to another player. |
| `/tpahere` | Ask another player to teleport to your location. |
| `/tpaccept` | Accept an incoming teleportation request. |
| `/tpdeny` | Reject an incoming teleportation request. |
| `/tpcancel` | Cancel a sent teleportation request. |
| `/home` | Teleport to a registered home. |
| `/sethome` | Save a home at your current location. |
| `/delhome` | Delete a registered home. |
| `/homes` | Display registered personal homes. |
| `/spawn` | Teleport to the server spawn. |
| `/setspawn` | Configure the server spawn location. |
| `/back` | Return to a previous location. |
| `/rtp` | Perform a random teleportation. |
| `/rtpq` | Access the random teleportation queue. |
| `/warp` | Open the server warp interface. |
| `/setwarp` | Create a server warp. |
| `/delwarp` | Delete a server warp. |
| `/pwarp` | Access player-created warps. |
| `/death` | Access the last death location. |

## 3.5 Players & Progression

| Command | Description |
|---|---|
| `/profile` | Open a player profile and statistics. |
| `/streamer` | Enable or disable streamer mode. |
| `/leaderboard` | Display server leaderboards. |
| `/top` | Access unified rankings. |
| `/level` | Access player level and XP functionality. |
| `/progression` | Access progression information. |
| `/rang` | Access rank-related functionality. |
| `/mission` | Access mission prerequisite information. |
| `/missions` | Manage and view missions. |
| `/quests` | Access quests and daily/weekly quest information. |
| `/collections` | Access player collections. |

## 3.6 Rewards & Kits

| Command | Description |
|---|---|
| `/kit` | Open the kit menu or claim a kit. |
| `/kitadmin` | Create and remove kits. |
| `/weekly` | Claim the weekly reward. |
| `/rewards` | Open the rewards interface. |
| `/delivery` | Access the delivery system. |

## 3.7 Moderation & Staff

| Command | Description |
|---|---|
| `/warn` | Issue a warning to a player. |
| `/warnings` | Consult a player's sanction history. |
| `/mute` | Mute a player. |
| `/tempmute` | Apply a temporary mute. |
| `/unmute` | Remove a player's mute. |
| `/ban` | Permanently ban a player. |
| `/tempban` | Apply a temporary ban. |
| `/unban` | Remove a ban. |
| `/kick` | Remove a player from the server. |
| `/freeze` | Freeze a player. |
| `/unfreeze` | Remove a player's frozen state. |
| `/report` | Submit a player report. |
| `/reports` | Manage player reports. |
| `/vanish` | Enable or disable staff invisibility. |
| `/god` | Toggle god mode. |
| `/heal` | Restore player health. |
| `/feed` | Restore player hunger. |
| `/staff` | Access staff management functionality. |
| `/broadcast` | Send a server-wide announcement. |

## 3.8 Utilities & Additional Gameplay

| Command | Description |
|---|---|
| `/invsee` | Inspect another player's inventory. |
| `/endersee` | Inspect another player's Ender Chest. |
| `/enderchest` | Open a personal Ender Chest. |
| `/craft` | Access portable crafting functionality. |
| `/shard` | Access shard management. |
| `/msg` | Send a private message. |
| `/reply` | Reply to the latest private message. |
| `/staffchat` | Communicate through staff chat. |
| `/ignore` | Manage ignored players. |
| `/mail` | Access the player mail system. |
| `/voice` | Access voice chat functionality. |
| `/menu` | Open the main plugin menu. |
| `/help` | Display command help. |
| `/guide` | Access the server guide. |
| `/favorite` | Manage favorites. |
| `/settings` | Access player settings. |
| `/worldinfo` | Display world information. |
| `/afk` | Manage AFK status. |
| `/umv` | Access the additional utility command. |
| `/team` | Access team management. |
| `/tbank` | Access team banking. |
| `/claim` | Access claim-related functionality. |
| `/duel` | Challenge players to duels. |
| `/schem` | Access schematic functionality. |
| `/bw` | Access BedWars functionality. |
| `/protect` | Access protection management. |

### Command Distribution

| Category | Commands |
|---|---:|
| Administration | 14 |
| Economy | 7 |
| Commerce | 13 |
| Teleportation | 19 |
| Players & Progression | 11 |
| Rewards | 5 |
| Moderation | 19 |
| Utilities | 26 |
| **TOTAL** | **114** |

*The command reference describes the declared command names and their supplied purposes. Arguments, subcommands and exact permission requirements should be consulted in the corresponding command implementation and permission documentation.*

---

# 4. MODULE SYSTEM

SMP Reborn uses a modular architecture containing 41 registered modules.

The module architecture is intended to separate the plugin into functional components.

### Module management

The central administration system provides access to module information and management.

Module-related concepts include:

- Module registration.
- Module activation.
- Module deactivation.
- Module status.
- Configuration.
- Dependency relationships.
- Lifecycle management.

### Why modularity matters

A modular architecture helps server owners adapt the plugin to their environment.

It also provides a structured foundation for maintenance, feature development and future expansion.

**Important:** Registered modules and enabled modules are separate concepts. Their effective state depends on the server configuration.

---

# 5. CONFIGURATION GUIDE

SMP Reborn uses YAML configuration files for server customization.

Its configuration system is designed to centralize settings and make server administration easier.

## Initial setup

1. Install SMP Reborn.
2. Start the server.
3. Allow the plugin to generate its configuration resources.
4. Review the generated YAML files.
5. Configure the database.
6. Review module settings.
7. Configure economy and shop settings.
8. Review permissions and integrations.
9. Restart or reload where supported.

## Configuration principles

Administrators should:

- Keep a backup before editing configuration files.
- Preserve valid YAML indentation.
- Avoid deleting required configuration sections.
- Review console messages after changes.
- Validate optional integrations independently.
- Avoid editing configuration files while the server is actively writing to them.

## Shop Configuration

The shop system uses dedicated YAML catalogues.

These files provide structured organization for shop products and their associated settings.

The supplied project statistics identify 15 shop YAML catalogues.

## Database Configuration

SMP Reborn provides support for:

- SQLite.
- MySQL.
- MariaDB.

SQLite is the default storage direction documented by the project.

MySQL and MariaDB can be configured through the database configuration.

---

# 6. PERMISSIONS & ACCESS CONTROL

SMP Reborn declares 152 permission nodes.

The permission architecture separates access to different systems.

Permission domains include:

- Administration.
- Economy.
- Banking.
- Shop.
- Auction House.
- Teleportation.
- Homes.
- Warps.
- Player profiles.
- Kits.
- Rewards.
- Moderation.
- Inventory access.
- Staff communication.
- Duels.
- Protection.
- Anti-cheat.
- World administration.
- Shards.
- Regions.

## Permission Management

The `/lp` command provides access to permission management functionality.

LuckPerms is also listed as an optional integration.

## Recommended server administration practices

- Give ordinary players only the permissions they need.
- Separate staff and administrator access.
- Restrict economy administration.
- Restrict inventory inspection.
- Protect moderation commands.
- Restrict configuration commands.
- Review permission inheritance.
- Audit administrative access regularly.

For exact permission names and defaults, consult the project's permission reference.

---

# 7. DATABASE & PERSISTENCE

SMP Reborn includes a structured persistence architecture.

### Storage technologies

| Technology | Purpose |
|---|---|
| SQLite | Local persistent database |
| MySQL | External database |
| MariaDB | External database |
| HikariCP | Database connection pooling |

### Technical components

- Database manager.
- Database configuration.
- Database type abstraction.
- Schema migration.
- Dedicated Data Access Objects.
- Prepared SQL statements.
- Persistent player data.
- Economy transaction records.
- Auction persistence.
- Moderation records.
- Team data.
- Profile information.

### Backup recommendations

Before updating SMP Reborn:

1. Stop the server cleanly.
2. Back up the plugin configuration directory.
3. Back up the database.
4. Keep a copy of the previous plugin JAR.
5. Install the new version.
6. Review the startup log.
7. Confirm that the plugin initializes correctly.

Never perform a major database migration without a recoverable backup.

---

# 8. OPTIONAL INTEGRATIONS

SMP Reborn declares optional integration points for several external plugins and APIs.

| Integration | Intended purpose |
|---|---|
| Vault | Economy interoperability |
| LuckPerms | Permissions |
| PacketEvents | Packet-related functionality |
| PlaceholderAPI | Placeholder support |
| Simple Voice Chat | Voice chat |
| SmartSpawner | Spawner-related integration |
| WorldEdit | World editing |
| FastAsyncWorldEdit | Advanced world editing |
| WorldGuard | Region management |
| Towny | Town-related integration |
| ViaVersion | Protocol compatibility |
| ViaBackwards | Older client protocol support |
| ViaRewind | Additional protocol compatibility |

These integrations are optional.

Their actual functionality depends on the installed versions and implemented integration hooks.

They are not all bundled into the SMP Reborn JAR.

---

# 9. SECURITY & CODE QUALITY

Security is an important aspect of SMP Reborn's architecture.

The source includes several security-oriented mechanisms.

### Database security

- Prepared SQL statements.
- Structured database access.
- Dedicated persistence components.

### Economy security

- BigDecimal-based calculations.
- Transaction management.
- Financial validation.
- Transaction records.

### Administration security

- Permission-controlled functionality.
- Administrative audit logging.
- Configuration validation.
- Input validation.

### Source reconstruction

The project was independently reconstructed in the `fr.churros.smp` Java package following static analysis and sanitization of its reference repository.

Malicious components identified during the reference analysis were excluded from the reconstructed implementation.

---

# 10. TECHNICAL ARCHITECTURE

| Component | Specification |
|---|---|
| Project | SMP Reborn |
| Release | 2.6.3 |
| Platform | Paper |
| Target API | Paper 26.3 |
| Java | 25 |
| Build system | Apache Maven |
| Minimum Maven version | 3.9+ |
| Language | Java |
| Configuration | YAML |
| Storage | SQLite / MySQL / MariaDB |
| Main package | `fr.churros.smp` |
| Direct Maven dependencies | 12 |

### Source organization

The source project is organized into several technical domains:

- API.
- Commands.
- Configuration.
- Core.
- Database.
- Integrations.
- Modules.
- Audit.
- Tests.
- Documentation.
- Build infrastructure.

This separation helps keep the implementation organized and maintainable.

---

# 11. TESTING & VALIDATION

SMP Reborn 2.6.3 includes an automated validation suite.

### Final automated test results

| Result | Count |
|---|---:|
| Passed | 95 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |

**95 automated tests successfully passed during the final validation run.**

### Paper 26.3 compatibility

The migration targets Paper API `26.3.build.279-stable` and Java 25.

The final migration validation includes:

- 244 production Java source files compiled.
- 21 Java test source files compiled.
- Automated regression testing.
- GUI and edge-case test coverage.
- Economy and database testing.
- Command-related test coverage.
- Security-related regression testing.

### Validation limitations

The final automated tests do not establish that every feature has been tested on a live Minecraft server.

In particular:

- The plugin was not loaded into a live Paper game server during the documented migration validation.
- Optional integrations require runtime testing with their corresponding plugins.
- Visual GUI rendering was not independently verified with a Minecraft client.
- Network latency and real multiplayer behavior require additional testing.

The complete migration report is available in:

`docs/migration-26.3/REPORT.md`

---

# 12. INSTALLATION GUIDE

## Requirements

- Paper 26.3.
- Java 25.
- Access to the server plugin directory.

## Installation

**Step 1 — Download**

Download the SMP Reborn 2.6.3 JAR from the official release.

**Step 2 — Install**

Place the JAR in:

```text
plugins/
```

**Step 3 — Start**

Start or restart the Paper server.

**Step 4 — Configuration**

Allow SMP Reborn to generate its configuration files.

**Step 5 — Administration**

Use the central administration command:

```text
/churros
```

**Step 6 — Verification**

Review plugin initialization and configuration messages in the server console.

---

# 13. BUILDING FROM SOURCE

SMP Reborn uses Apache Maven.

### Requirements

- Java 25 JDK.
- Apache Maven 3.9 or newer.

### Clone

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
```

### Build and test

```bash
mvn clean verify
```

### Security audit

```bash
bash scripts/security-audit.sh src/main
```

### Output

The generated plugin JAR is located in:

```text
target/
```

---

# 14. TROUBLESHOOTING

## Plugin does not load

Check:

- Java version.
- Paper version.
- Plugin JAR integrity.
- Startup console errors.
- Dependency availability.

## Database problems

Check:

- Database configuration.
- File permissions.
- MySQL or MariaDB connectivity.
- Database credentials.
- Database logs.

## Optional integrations unavailable

Check:

- Whether the external plugin is installed.
- Whether its version is compatible.
- Whether the integration is enabled.
- Whether the required API is available.
- Whether startup logs contain integration errors.

## Commands unavailable

Check:

- Whether the associated module is enabled.
- Whether the command is declared.
- Whether the player has the required permission.
- Whether another plugin conflicts with the command.
- Whether the plugin initialized successfully.

## Configuration errors

Check:

- YAML indentation.
- Invalid values.
- Missing configuration sections.
- Console validation messages.

---

# 15. DOCUMENTATION STRUCTURE

The project documentation is organized around dedicated technical references.

| Document | Purpose |
|---|---|
| `docs/ORIGINAL_FEATURES.md` | Feature inventory |
| `docs/EXCLUSIONS.md` | Excluded components |
| `docs/ARCHITECTURE.md` | Technical architecture |
| `docs/ROADMAP.md` | Development roadmap |
| `docs/COMMANDS.md` | Command reference |
| `docs/PERMISSIONS.md` | Permission reference |
| `docs/CONFIGURATION.md` | YAML configuration |
| `docs/INSTALLATION.md` | Installation and updates |
| `docs/DATABASE.md` | Database documentation |
| `docs/MODULES.md` | Module documentation |
| `docs/INTEGRATIONS.md` | Integration documentation |
| `docs/SECURITY.md` | Security documentation |
| `docs/SECURITY_AUDIT.md` | Security audit |
| `docs/TESTS.md` | Automated tests |
| `docs/CHANGELOG.md` | Version history |
| `docs/migration-26.3/` | Paper migration documentation |

---

# 16. DEVELOPMENT PHILOSOPHY

SMP Reborn is built around several engineering objectives.

### Modularity

Separate systems into functional components.

### Maintainability

Keep the architecture structured and easier to extend.

### Configurability

Provide server owners with configuration options.

### Reliability

Use validation, persistent storage and automated regression tests.

### Security

Protect sensitive operations through validation and access control.

### Integration

Provide a foundation for interoperability with established Minecraft server APIs.

### Extensibility

Keep the project suitable for future gameplay and administration improvements.

---

# 17. PROJECT FAQ

### Is SMP Reborn an all-in-one plugin?

Yes. Its objective is to centralize a broad collection of SMP gameplay, economy and administration systems.

### How many commands does it provide?

The supplied project inventory lists 114 declared commands.

### How many modules are registered?

41 modules.

### How many permission nodes are declared?

152 permission nodes.

### Does it support databases?

Yes. SQLite, MySQL and MariaDB are supported by the documented persistence architecture.

### Does it support Paper 26.3?

The project targets Paper 26.3 and Java 25.

### Are all integrations included in the JAR?

No. Several integrations are optional and depend on external plugins.

### Have all features been tested in-game?

No. The documented final validation reports 95 passing automated tests, but does not establish complete live-server validation.

### Can modules be configured independently?

The project uses a modular architecture with module activation and configuration management.

---

# 18. LICENSE

SMP Reborn is distributed under the Apache License 2.0.

See the `LICENSE` file for the complete terms and conditions.

---

# SMP REBORN 2.6.3

**41 MODULES. 114 COMMANDS. 152 PERMISSIONS. 95 PASSING TESTS.**

### ONE PLUGIN. AN ENTIRE SMP ECOSYSTEM.

Built for modern Minecraft multiplayer servers.

