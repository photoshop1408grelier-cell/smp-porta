# Testing & Validation

## Final automated results

The supplied Paper 26.3 migration report records:

| Metric | Result |
|---|---:|
| Production Java sources compiled | 244 |
| Test Java sources compiled | 21 |
| Automated tests passed | 95 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |

The report states that the final test suite passed and that compilation targeted Paper API `26.3.build.279-stable` with Java 25.

## Areas covered

The migration regression report identifies automated coverage in areas including:
- Economy, shop, selling and market behavior.
- Shards, progression, collections and delivery.
- Claims and WorldGuard-related behavior.
- RTP and RTP queue logic.
- Commands, GUIs and permissions.
- Profiles, statistics, social systems and teams.
- Anti-cheat and combat-related regressions.
- Database persistence and DAO behavior.
- Integration compilation and associated unit tests.

## Important limits

The report explicitly says:
- The plugin was not loaded into a live Paper game server during the migration validation.
- Optional integrations were not runtime-tested with their external plugins installed.
- Client-side GUI rendering was not verified.
- Real multiplayer latency and network behavior were not verified.
- Real server shutdown/recovery and wall-clock weekly cycles were not fully verified.

Therefore, “95 tests passed” means the automated test suite passed. It must not be presented as proof that every feature has been tested in a live Minecraft environment.

## Reproduce the build

```bash
mvn clean verify
```

Run the documented security audit:

```bash
bash scripts/security-audit.sh src/main
```

Keep the Maven output, test reports and audit output with the release artifacts.
