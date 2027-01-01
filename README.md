# SMP Reborn 2.6.3
### Advanced All-in-One Minecraft SMP Ecosystem

[![Repository checks](https://github.com/photoshop1408grelier-cell/smp-porta/actions/workflows/repository-checks.yml/badge.svg)](https://github.com/photoshop1408grelier-cell/smp-porta/actions/workflows/repository-checks.yml)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**41 registered modules · 114 declared commands · 152 declared permission nodes · 95 passing automated tests**

SMP Reborn is a modular Minecraft SMP plugin designed to centralize server economy, commerce, player progression, social features, moderation, teleportation, world utilities and administration in one project.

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

These are the updated project figures supplied for this documentation. The repository checks validate documentation and artifact consistency; they do not independently prove runtime behavior or reproduce the reported test run.

## Compatibility

The supplied migration report identifies the target as:

- Paper API: `26.3.build.279-stable`
- Java: 25
- Maven: 3.9+
- Database options: SQLite, MySQL and MariaDB

The migration report records 244 production Java source files compiled, 21 test source files compiled, and 95 automated tests passing with no failures, errors or skipped tests. It explicitly states that the plugin was not loaded into a live Paper game server during that validation run. Optional integrations and in-game GUI behavior therefore still require runtime verification.

## Downloads

Use the artifact that matches your server target. Do not mix the Paper 26.3 build with the older 1.21.11 preflight build.

- [SMP Reborn 2.6.3 — Paper 26.3 JAR](SMPReborn-2.6.3-Paper-26.3.jar)
- [SMP Reborn 2.6.3 — Paper 26.3 source archive](SMPReborn-2.6.3-Paper-26.3-Source.zip)
- [Preflight JAR — 1.21.11](SMPReborn-2.6.3-Preflight-1.21.11.jar)
- [Preflight source archive — 1.21.11](SMPReborn-2.6.3-Preflight-Source%201.21.11.zip)

## Installation

1. Stop the server and back up the server files and plugin data.
2. Confirm that the server uses the matching Paper version and Java runtime.
3. Download the matching SMP Reborn JAR from the files above.
4. Place the JAR in the server's `plugins/` directory.
5. Start the server and inspect the console.
6. Review generated configuration files and configure storage, modules and permissions.
7. Test important player and staff workflows before opening the server.

See [INSTALLATION.md](INSTALLATION.md) and [ADMIN-GUIDE.md](ADMIN-GUIDE.md).

## Documentation

| Document | Contents |
|---|---|
| [COMMANDS.md](COMMANDS.md) | All 114 commands grouped by category |
| [PLAYER-GUIDE.md](PLAYER-GUIDE.md) | Player-facing guide to the SMP systems |
| [ADMIN-GUIDE.md](ADMIN-GUIDE.md) | Server setup and administration workflows |
| [CONFIGURATION.md](CONFIGURATION.md) | Configuration files and safe editing |
| [MODULES.md](MODULES.md) | Modular architecture and module operations |
| [PERMISSIONS.md](PERMISSIONS.md) | Permission model and access-control guidance |
| [DATABASE.md](DATABASE.md) | SQLite, MySQL, MariaDB and persistence |
| [INTEGRATIONS.md](INTEGRATIONS.md) | Optional plugin/API integrations |
| [INSTALLATION.md](INSTALLATION.md) | Installation, upgrade and recovery |
| [SECURITY.md](SECURITY.md) | Security design and operational practices |
| [TESTING.md](TESTING.md) | Automated validation and its limits |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Development and contribution workflow |
| [RELEASE-CHECKLIST.md](RELEASE-CHECKLIST.md) | Final consistency checks before publication |

## Build from source

This repository currently distributes the source as a ZIP archive rather than as a Maven project at the repository root.

1. Download and extract [the Paper 26.3 source archive](SMPReborn-2.6.3-Paper-26.3-Source.zip).
2. Open a terminal in the extracted project directory (the directory containing `pom.xml`).
3. Run:

```bash
mvn clean verify
```

The documented security audit command can be run from the extracted source project if the script is present:

```bash
bash scripts/security-audit.sh src/main
```

## License

This GitHub repository currently contains an MIT `LICENSE` file. Third-party components bundled in the plugin may have separate license terms; consult their notices before redistributing the resulting JAR. The repository license and bundled dependency licenses should not be assumed to be identical.

## Support and contributions

- Use GitHub Issues for reproducible bugs and feature proposals.
- Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.
- Do not publish credentials, private player data or exploit details in public issues. See [SECURITY.md](SECURITY.md).

---

**SMP Reborn — One Plugin. An Entire SMP Ecosystem.**
