# Database & Persistence

SMP Reborn includes a persistence layer intended to store player, economy and gameplay data.

## Supported database options

| Database | Intended use |
|---|---|
| SQLite | Local database stored with the plugin/server data |
| MySQL | External database server |
| MariaDB | External database server |

The supplied Maven project declares SQLite JDBC, MariaDB JDBC and HikariCP. MySQL connectivity should be verified against the exact JDBC driver and configuration shipped in the release before being advertised as a separately validated runtime path.

## Connection pooling

The project declares HikariCP for connection pooling. Pool configuration belongs in the database configuration and should be adjusted according to the server's workload and database environment.

## Data access architecture

The source contains a database manager, database type/configuration classes, a schema migrator and dedicated DAO classes. The source tree includes persistence components for areas such as:
- Auctions
- Audit records
- Deliveries
- Duels
- Economy
- Ender Chests
- Homes
- Kit cooldowns
- Permission/group-related data
- Profiles and privacy
- Reports and sanctions
- Rewards and settings
- Shards
- Teams
- TopLuck
- Warps
- Worlds

## Configuration safety

- Keep credentials outside public source control.
- Use a dedicated database account with only required privileges.
- Restrict remote database network access.
- Use strong credentials.
- Back up before schema changes.
- Test restore procedures.
- Do not manually edit live database tables while the server is running.

## Backup procedure

1. Stop the Minecraft server cleanly.
2. Copy the plugin data directory.
3. Back up the SQLite file or take a consistent MySQL/MariaDB backup.
4. Store the backup separately from the live server.
5. Record the plugin version and database schema version.
6. Test restoration on a separate test server.

## Migration and recovery

The project includes a schema migration component. Before upgrading:
- Read the release notes.
- Back up all database files.
- Keep the previous JAR.
- Perform the upgrade on a test copy first.
- Inspect migration logs.
- Verify representative player, economy and auction records.

The migration report documents SQLite/DAO automated tests. It does not claim that a complete live-server shutdown/restart and recovery test was performed.
