# Release Consistency Checklist

## Verify the source of truth

Before publishing a release, confirm that all these artifacts come from the same commit/build:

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

## Source and metrics consistency

The documentation reports 41 modules, 114 commands, 152 permissions, 95 automated tests, 210 event-handler annotations, 12 direct Maven dependencies, 61 resources and 15 shop YAML catalogues. Treat these as release figures only after checking the exact source archive and JAR being published.

The previous source archive inspected during documentation preparation contained older figures in its own README and `plugin.yml`. Do not publish that older archive as if it already contains the updated registries unless the source and JAR have been updated and checked.

## Technical release validation

- [ ] Run `mvn clean verify` from the extracted source project root.
- [ ] Confirm the actual test count and retain test reports.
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
