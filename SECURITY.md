# Security & Operational Safety

SMP Reborn's supplied documentation describes security-oriented implementation practices and an automated source audit. Security statements should be limited to what was actually inspected and tested.

## Documented implementation measures

The source documentation and migration report identify:
- Prepared SQL statements.
- Input validation utilities.
- Permission-controlled commands.
- Economy transaction management.
- BigDecimal-based financial calculations.
- Audit logging.
- Configuration validation.
- Defensive handling of API/registry lookups.
- Local schematic handling without remote downloads, as described in the command metadata.

## Administrator responsibilities

- Keep the server, Paper and dependencies updated.
- Restrict console, RCON and file-system access.
- Use least-privilege permission groups.
- Protect database credentials.
- Back up configuration and persistent data.
- Review staff actions and audit records.
- Do not expose debug output or sensitive logs publicly.
- Test optional integrations before enabling them on a production server.

## Security audit scope

The supplied project README describes an audit with the following reported exclusions: no duplication command, no console backdoor, no hard-coded exemption, no encrypted payload and no undeclared outbound network request. The exact audit script and its output should be retained with the release to substantiate these statements.

## Limitations

An automated source audit is not a guarantee that a plugin is free of vulnerabilities. It does not replace:
- Runtime testing.
- Dependency vulnerability review.
- Permission review.
- Server configuration review.
- External penetration testing.
- Review of future code changes.

## Reporting a vulnerability

Do not publish exploit details in a public issue. Contact the repository maintainer through a private security reporting channel, if one is configured. Include the affected version, impact and reproducible context without exposing player data or server secrets.
