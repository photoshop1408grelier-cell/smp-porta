# Integrations & Dependencies

SMP Reborn includes integration points for external Minecraft plugins and APIs. An integration being declared or compiled does not prove that its runtime behavior has been validated with every external plugin version.

## Integrations identified by the supplied project documentation

| Integration | Purpose | Runtime note |
|---|---|---|
| Vault | Economy interoperability | Requires compatible Vault provider/API setup |
| LuckPerms | Permission and group integration | Verify installed LuckPerms version |
| PlaceholderAPI | Placeholder expansion | Requires PlaceholderAPI installed |
| PacketEvents | Packet-related features | Requires compatible PacketEvents runtime |
| Simple Voice Chat | Voice functionality | Requires server-side voice plugin and client setup |
| WorldGuard | Region management hooks | Requires WorldGuard installed |
| WorldEdit | World editing integration | Optional |
| FastAsyncWorldEdit | World editing integration | Optional |
| Towny | Town-related integration | Optional; verify implemented hooks |
| SmartSpawner | Spawner-related functionality | Bundled/embedded artifact must retain its license notices |

## Maven dependency notes

The supplied `pom.xml` declares Paper API, PacketEvents, PlaceholderAPI, Vault API, Simple Voice Chat API, SQLite JDBC, MariaDB JDBC, HikariCP, JUnit and Mockito. The exact Maven scopes determine whether a library is provided by the server, bundled or used only for tests.

Do not interpret the count of direct Maven dependencies as the number of optional server plugins.

## Installation checklist for optional integrations

1. Confirm the integration is required by the feature you intend to use.
2. Install a compatible version of the external plugin.
3. Review its own documentation and license.
4. Start the server and inspect SMP Reborn's integration status.
5. Test the specific feature in-game.
6. Review logs for missing classes, version mismatches or disabled hooks.

## Protocol compatibility

ViaVersion, ViaBackwards and ViaRewind should only be advertised as supported integrations if the current release actually implements and tests the relevant hooks. Their presence in a planning list or external server stack is not proof that their functionality is bundled into SMP Reborn.

## Compatibility statement

The supplied Paper 26.3 migration report says optional integration runtime behavior was not verified on a server with those plugins installed. Describe integrations as optional/available hooks until each one has been tested with a documented plugin version.
