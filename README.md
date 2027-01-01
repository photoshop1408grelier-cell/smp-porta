# SMP Reborn 2.6.3
### Advanced All-in-One Minecraft SMP Ecosystem

**41 registered modules · 114 declared commands · 152 declared permission nodes · 95 passing automated tests**

SMP Reborn is a modular Minecraft SMP plugin designed to centralize server economy, commerce, player progression, social features, moderation, teleportation, world utilities and administration in one project.

This documentation pack is organized for both GitHub and Modrinth. It includes a project overview, complete command reference, player and administrator guides, configuration documentation, module overview, permissions guide, database guide, integrations reference, security notes and release checklist.

## Feature areas

- Economy, banking and financial administration
- Shop, selling, player shops, purchase orders and Auction House
- Player profiles, statistics, leaderboards and progression
- Missions, quests, collections, kits and rewards
- Teams, team banking, messaging, mail and player trading
- Homes, warps, spawn, teleport requests and random teleportation
- Moderation, staff tools, reports and audit logs
- World, region, protection and gameplay utilities
- Optional integrations with supported third-party plugins

## Project metrics

| Metric | Reported value |
|---|---:|
| Registered modules | 41 |
| Declared commands | 114 |
| Declared permission nodes | 152 |
| Automated tests passed | 95 |
| Event-handler annotations | 210 |
| Direct Maven dependencies | 12 |
| Bundled resources | 61 |
| YAML resources | 58 |
| TXT resources | 2 |
| Embedded JAR resources | 1 |
| Shop YAML catalogues | 15 |

These metrics are the updated project figures supplied for this documentation. Before publishing a release, make sure the source archive, `plugin.yml`, permission registry, module registry and generated JAR all correspond to the same revision. See [RELEASE-CHECKLIST.md](docs/RELEASE-CHECKLIST.md).

## Compatibility

The supplied migration report identifies the target as:

- Paper API: `26.3.build.279-stable`
- Java: 25
- Maven: 3.9+
- Database options: SQLite, MySQL and MariaDB

The migration report records 244 production Java source files compiled, 21 test source files compiled, and 95 automated tests passing with no failures, errors or skipped tests. It explicitly states that the plugin was not loaded into a live Paper game server during that validation run. Optional integrations and in-game GUI behavior therefore still require runtime verification.

## Installation

1. Use a Paper 26.3 server with Java 25.
2. Download the matching SMP Reborn release JAR.
3. Place the JAR in the server's `plugins/` directory.
4. Start the server and inspect the console.
5. Review the generated configuration directory.
6. Configure storage, modules, permissions and optional integrations.
7. Back up the database and configuration before future upgrades.

See [INSTALLATION.md](docs/INSTALLATION.md) and [ADMIN-GUIDE.md](docs/ADMIN-GUIDE.md).

## Documentation

| Document | Contents |
|---|---|
| [COMMANDS.md](docs/COMMANDS.md) | All 114 commands grouped by category |
| [PLAYER-GUIDE.md](docs/PLAYER-GUIDE.md) | Player-facing guide to the SMP systems |
| [ADMIN-GUIDE.md](docs/ADMIN-GUIDE.md) | Server setup and administration workflows |
| [CONFIGURATION.md](docs/CONFIGURATION.md) | Configuration files and safe editing |
| [MODULES.md](docs/MODULES.md) | Modular architecture and module operations |
| [PERMISSIONS.md](docs/PERMISSIONS.md) | Permission model and access-control guidance |
| [DATABASE.md](docs/DATABASE.md) | SQLite, MySQL, MariaDB and persistence |
| [INTEGRATIONS.md](docs/INTEGRATIONS.md) | Optional plugin/API integrations |
| [INSTALLATION.md](docs/INSTALLATION.md) | Installation, upgrade and recovery |
| [SECURITY.md](docs/SECURITY.md) | Security design and operational practices |
| [TESTING.md](docs/TESTING.md) | Automated validation and its limits |
| [CONTRIBUTING.md](docs/CONTRIBUTING.md) | Development and contribution workflow |
| [RELEASE-CHECKLIST.md](docs/RELEASE-CHECKLIST.md) | Final consistency checks before publication |

## Build from source

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
mvn clean verify
```

The project also documents a security audit script:

```bash
bash scripts/security-audit.sh src/main
```

## License

The supplied project README states Apache License 2.0. Include the corresponding `LICENSE` file in the repository and ensure that bundled third-party components retain their own notices and license terms.

---

**SMP Reborn — One Plugin. An Entire SMP Ecosystem.**
