# Administrator Guide

This guide is intended for server owners and authorized staff operating SMP Reborn. Administrative commands should only be granted to trusted personnel.

## 1. Before opening the server

- Confirm the server is running the intended Paper version and Java runtime.
- Install the matching SMP Reborn JAR.
- Start the server and inspect the complete startup log.
- Confirm that the plugin initializes without errors.
- Review generated configuration files.
- Select and configure the database backend.
- Review module activation.
- Configure permission groups.
- Test essential player workflows with non-administrator accounts.
- Back up the server before public launch.

## 2. Initial configuration

Use `/set` for the initial configuration flow and `/setname` to set the server name, according to the installed build's command usage.

Use `/churros` to access plugin information and administration. The source snapshot documents administrative subcommands including:

- `/churros help`
- `/churros info`
- `/churros modules`
- `/churros audit`
- `/churros versions`
- `/churros reload`

The exact availability of these subcommands must be checked against the release JAR being deployed.

## 3. Modules

Review `modules.yml` and the in-game module management interface. A registered module is not necessarily enabled. Check dependencies and configuration before disabling or enabling a module.

Recommended sequence:
1. Identify the feature required.
2. Check whether its module is registered.
3. Check module dependencies.
4. Back up relevant configuration and database data.
5. Change one module setting at a time.
6. Restart or reload only using a supported procedure.
7. Inspect logs and test the affected feature.

## 4. Economy administration

The economy administration command is `/eco`. Banking and player-facing commands include `/balance`, `/pay`, `/bank`, `/deposit` and `/withdraw`.

Operational recommendations:
- Restrict economy administration to trusted staff.
- Review transaction and audit logs after incidents.
- Use test accounts to verify pricing changes.
- Avoid editing database balances manually while the server is running.
- Back up the database before economy migrations or major pricing changes.

## 5. Shop and market administration

Use `/shopadmin` for shop price administration. Review the shop configuration and catalogue files before making changes.

The supplied source tree contains a `shops/` resource directory. The updated project inventory reports 15 YAML shop catalogues. Check the installed release's generated files rather than copying catalogues from a different version.

Test:
- Purchase price.
- Selling price.
- Tax behavior.
- Confirmation thresholds.
- Dynamic pricing.
- Full-inventory reward delivery.
- Item metadata and stack behavior.

## 6. Moderation workflow

Moderation commands include `/warn`, `/warnings`, `/mute`, `/tempmute`, `/unmute`, `/ban`, `/tempban`, `/unban`, `/kick`, `/freeze`, `/unfreeze`, `/report` and `/reports`.

Good practice:
- Apply sanctions consistently.
- Record a clear reason.
- Use temporary sanctions when appropriate.
- Review prior warnings before escalating.
- Keep access to sanction history restricted.
- Do not use staff tools for personal disputes.
- Review staff logs after sensitive actions.

## 7. Staff tools

The command inventory includes `/staff`, `/staffchat`, `/stafflogs`, `/vanish`, `/god`, `/heal`, `/feed`, `/broadcast`, `/invsee` and `/endersee`.

Grant only the minimum permissions required for each staff role. Inventory inspection and modification should be especially restricted.

## 8. World and region administration

The command inventory includes `/regions`, `/umv`, `/worldinfo`, `/setspawn`, `/warp`, `/setwarp` and `/delwarp`.

The source snapshot documents WorldGuard region integration hooks and a separate world management configuration. Verify that optional dependencies are installed and compatible before relying on integrated region operations.

## 9. Anti-cheat and protection

`/anticheat` provides anti-cheat management functionality. The source migration report mentions checks related to fly, elytra-fly and air-jump behavior. Detection effectiveness must be evaluated on the target server and should not be advertised as complete anti-cheat coverage without live testing.

The claims system is described in the migration report as a competition/ranking feature; it should not be represented as automatic construction protection. Use a dedicated protection implementation where actual block protection is required.

## 10. Audit and troubleshooting

Use `/stafflogs` and `/churros audit` where available. Review console logs for:
- Missing dependencies.
- Invalid YAML.
- Database connection errors.
- Module initialization failures.
- Command registration issues.
- Permission denials.
- Deprecated API warnings.

Do not use a full plugin reload as a substitute for diagnosing a startup or database problem. Prefer a clean server restart when changing core configuration.
