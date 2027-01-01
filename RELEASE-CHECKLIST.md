# Release Consistency Checklist

This checklist is particularly important because the uploaded source archive and the updated project metrics supplied for this documentation do not currently match.

## Verify the source of truth

Before publishing the documentation pack alongside a release, confirm that all these artifacts come from the same commit/build:

- [ ] `plugin.yml` declares the intended command set.
- [ ] Programmatic command registrations are included in the command count.
- [ ] Aliases are not double-counted as independent commands.
- [ ] The permission registry contains the intended 152 permission nodes.
- [ ] The module registry contains the intended 41 registered modules.
- [ ] The module configuration reflects the intended defaults.
- [ ] The resource inventory matches the reported 61 resources.
- [ ] The shop catalogue directory contains the reported 15 YAML catalogues.
- [ ] The JAR was built from the same source revision as the source ZIP.
- [ ] README and all documentation files match the release.
- [ ] The changelog identifies the changes since the previous release.

## Discrepancy found in the supplied source archive

The uploaded source ZIP's own `README.md` still reports 17 modules, 76 commands, 63 permissions and 7 shop catalogues. Its `plugin.yml` also reflects an older command/permission declaration set. The updated metrics and 114-command inventory provided later in the conversation are therefore treated as the intended newer documentation values, not independently verified facts from that older ZIP.

Do not publish the older source ZIP as if it already contains the updated 41/114/152 registry unless the source and JAR have been updated and checked.

## Technical release validation

- [ ] Run `mvn clean verify`.
- [ ] Confirm 95 tests (or the current release's actual count) and retain test reports.
- [ ] Run the security audit and retain its output.
- [ ] Verify Paper API and Java target.
- [ ] Test plugin startup on a clean Paper test server.
- [ ] Test critical commands with player, staff and administrator accounts.
- [ ] Test database creation, restart persistence and restore.
- [ ] Test optional integrations individually.
- [ ] Verify GUI rendering in a Minecraft client.
- [ ] Check console logs for warnings and errors.
- [ ] Generate SHA-256 checksums for release artifacts.

## Publication

- [ ] GitHub README updated.
- [ ] Modrinth description updated.
- [ ] Version number consistent.
- [ ] Compatibility metadata accurate.
- [ ] License and third-party notices included.
- [ ] Screenshots reflect the published version.
- [ ] Download links point to the matching JAR and source archive.
