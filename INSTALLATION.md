# Installation, Upgrade & Recovery

## Requirements

The supplied migration documentation targets:
- Paper API `26.3.build.279-stable`
- Java 25
- Apache Maven 3.9+ for source builds

Use the exact Paper build and Java runtime stated by the release you download.

## Install from a release JAR

1. Stop the server.
2. Back up the server and plugin data.
3. Download the SMP Reborn JAR matching the server target.
4. Place the JAR in `plugins/`.
5. Start the server.
6. Review the console for plugin initialization errors.
7. Review generated configuration files.
8. Configure the database and modules.
9. Test key player and staff workflows before opening the server.

Paper plugins are loaded from the server's `plugins` directory as JAR files. See [Paper's plugin lifecycle documentation](https://docs.papermc.io/paper/dev/how-do-plugins-work/).

## Build from source

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
mvn clean verify
```

Optional audit command documented by the project:

```bash
bash scripts/security-audit.sh src/main
```

## Upgrade procedure

1. Announce maintenance.
2. Stop the server cleanly.
3. Back up the plugin directory and database.
4. Save the previous JAR.
5. Install the new JAR.
6. Start the server and monitor logs.
7. Review configuration changes and migration notes.
8. Test economy, shop, homes, teams, moderation and other critical systems.
9. Keep the backup until the new release has been verified.

## Rollback

If the new release fails:
1. Stop the server.
2. Preserve logs and the failed database state for diagnosis.
3. Restore the previous JAR.
4. Restore the matching backup if a schema migration changed stored data.
5. Start the server and verify recovery.

Do not blindly restore an old database backup over newer player data without understanding what will be lost.
