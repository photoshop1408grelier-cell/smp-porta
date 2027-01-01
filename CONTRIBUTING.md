# Contributing

Thank you for helping improve SMP Reborn.

## Before changing code

- Read the architecture and module documentation.
- Identify the owning module.
- Check command and permission registrations.
- Review configuration defaults.
- Check database and migration impact.
- Confirm compatibility with the target Paper API and Java version.

## Development environment

The source code is distributed in the repository's source ZIP archive. Extract the archive first, then work from the directory containing `pom.xml`.

- Java 25 JDK
- Apache Maven 3.9+
- Git
- Paper 26.3 API target

## Build and test

From the extracted source project root:

```bash
mvn clean verify
```

If changing security-sensitive code, run the audit script from the extracted source project root when it is present:

```bash
bash scripts/security-audit.sh src/main
```

## Code expectations

- Keep module responsibilities focused.
- Validate user input.
- Enforce permissions at the operation boundary.
- Use prepared SQL statements.
- Avoid blocking I/O on the server tick thread.
- Do not access live Bukkit/Paper world or entity state from arbitrary asynchronous threads.
- Handle missing optional integrations safely.
- Keep configuration backward compatibility in mind.
- Add regression tests for bug fixes.
- Update the command, permission and configuration documentation when behavior changes.

Paper's official development documentation covers plugin lifecycle, commands, permissions, configuration and event handling: https://docs.papermc.io/paper/dev/

## Pull request checklist

- [ ] Build succeeds from the extracted source project.
- [ ] Relevant tests pass.
- [ ] Security audit reviewed where relevant.
- [ ] Commands documented.
- [ ] Permissions documented.
- [ ] Configuration documented.
- [ ] Database migrations reviewed.
- [ ] Optional integration behavior documented.
- [ ] No secrets or credentials committed.
- [ ] Release notes updated.
