# Permissions & Access Control

The updated project inventory reports **152 declared permission nodes**. The permission names and defaults must be taken from the exact release's permission registry and `plugin.yml`; this guide does not fabricate the missing node list.

## Permission domains

The command inventory and supplied source identify access-control areas including:

- General player access
- Administration and reload
- Economy and balance administration
- Shop and selling
- Auction House
- Teleportation, homes and warps
- Player profiles
- Kits and rewards
- Inventory inspection
- Moderation and sanctions
- Staff chat and staff tools
- Duels
- BedWars
- Schematics
- Claims/protection
- World administration
- Shards
- Anti-cheat
- Integrated roles and permission management
- RTP queue administration
- Region administration

## Permission management

The project includes `/lp` for integrated permission/group functionality and `/role` for role management. LuckPerms is also listed as an optional external integration in the supplied project documentation.

## Recommended role model

This is an operational recommendation, not a claim about the default groups shipped by SMP Reborn.

| Role | Suggested access |
|---|---|
| Player | Ordinary gameplay, profile, shop and travel |
| Helper | Basic reports and limited support tools |
| Moderator | Sanctions and report handling |
| Administrator | Configuration, module and server administration |
| Owner | Full access, restricted to the server owner |

## Security practices

- Grant the minimum permissions needed.
- Avoid giving wildcard permissions to ordinary users.
- Separate moderation from full administration.
- Restrict economy balance editing.
- Restrict inventory inspection and editing.
- Restrict world and region administration.
- Review inheritance and group membership.
- Audit permission changes.
- Test permissions using a non-operator account.

Paper's plugin metadata supports permission declarations, descriptions, defaults and child permissions. See the [Paper plugin.yml documentation](https://docs.papermc.io/paper/dev/plugin-yml/).

## Publishing the exact 152-node list

Before release, regenerate this document from the current `plugin.yml` and any programmatic permission registrations. For every permission, document:
- Exact node name.
- Description.
- Default value.
- Parent/child relationship.
- Commands or features protected by the node.

Do not use the older 63-permission list from the source archive as though it were the updated 152-node registry.
