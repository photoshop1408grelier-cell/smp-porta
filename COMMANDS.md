# Command Reference

SMP Reborn's updated command inventory contains **114 declared command names**, grouped below into eight functional categories. The descriptions explain the purpose supplied for each command; they do not invent argument syntax, aliases or permission nodes.

> **Important:** The command list below is based on the updated inventory supplied for this documentation. Ensure that the matching release's command registration and `plugin.yml` expose the same commands.

## Administration & configuration

| Command | Purpose |
|---|---|
| `/churros` | Plugin information, administration and configuration entry point. |
| `/set` | Initial server configuration. |
| `/setname` | Set the server name. |
| `/duper` | String/tripwire duplication settings. |
| `/tripwireduper` | Tripwire duplication configuration. |
| `/leavesdissapear` | Configure leaf disappearance behavior. |
| `/topluck` | Mining rankings. |
| `/impersonate` | Identity/appearance impersonation functionality. |
| `/adminmenu` | Open the administration menu. |
| `/regions` | Region administration. |
| `/stafflogs` | View staff and important action logs. |
| `/anticheat` | Anti-cheat settings, alerts and administration. |
| `/lp` | Integrated permission/group management. |
| `/role` | Role management. |

## Economy

| Command | Purpose |
|---|---|
| `/balance` | View a player's balance. |
| `/pay` | Transfer money to another player. |
| `/baltop` | Display the richest-player ranking. |
| `/bank` | Open or inspect banking features. |
| `/deposit` | Deposit funds. |
| `/withdraw` | Withdraw funds. |
| `/eco` | Administrative economy operations. |

## Commerce

| Command | Purpose |
|---|---|
| `/shop` | Open and browse the server shop. |
| `/sell` | Sell eligible items. |
| `/sellgui` | Open the selling interface. |
| `/sellall` | Sell eligible inventory contents. |
| `/shopadmin` | Manage shop prices and administration. |
| `/buy` | Search for or purchase shop items. |
| `/ah` | Open the Auction House and manage listings. |
| `/orders` | Manage purchase orders. |
| `/pshop` | Access player-created shops. |
| `/trade` | Exchange items with another player. |
| `/market` | View market prices and transaction history. |
| `/weeklymarket` | View weekly market bonus items. |
| `/bounty` | Manage player bounties. |

## Teleportation & navigation

| Command | Purpose |
|---|---|
| `/tpa` | Request teleportation to a player. |
| `/tpahere` | Ask a player to teleport to your location. |
| `/tpaccept` | Accept a teleport request. |
| `/tpdeny` | Reject a teleport request. |
| `/tpcancel` | Cancel a sent teleport request. |
| `/home` | Teleport to a saved home. |
| `/sethome` | Save the current location as a home. |
| `/delhome` | Delete a saved home. |
| `/homes` | List saved homes. |
| `/spawn` | Teleport to the server spawn. |
| `/setspawn` | Set the server spawn location. |
| `/back` | Return to a previous location where supported. |
| `/rtp` | Random teleportation. |
| `/rtpq` | Random teleportation queue. |
| `/warp` | Access server warps. |
| `/setwarp` | Create a server warp. |
| `/delwarp` | Delete a server warp. |
| `/pwarp` | Access player-created warps. |
| `/death` | View or return to the last death location. |

## Players & progression

| Command | Purpose |
|---|---|
| `/profile` | View player profile and statistics. |
| `/streamer` | Manage streamer mode. |
| `/leaderboard` | Display leaderboards. |
| `/top` | Access rankings. |
| `/level` | View level, XP and progress. |
| `/progression` | Open progression information. |
| `/rang` | View rank progression. |
| `/mission` | View mission prerequisites and categories. |
| `/missions` | Open daily and weekly missions. |
| `/quests` | View quests. |
| `/collections` | Open player collections. |

## Rewards

| Command | Purpose |
|---|---|
| `/kit` | Access and claim available kits. |
| `/kitadmin` | Administer kits. |
| `/weekly` | Claim or view weekly rewards. |
| `/rewards` | Open the rewards interface. |
| `/delivery` | Access persistent reward/item deliveries. |

## Moderation

| Command | Purpose |
|---|---|
| `/warn` | Issue a player warning. |
| `/warnings` | View warning/sanction history. |
| `/mute` | Mute a player. |
| `/tempmute` | Apply a temporary mute. |
| `/unmute` | Remove a mute. |
| `/ban` | Permanently ban a player. |
| `/tempban` | Temporarily ban a player. |
| `/unban` | Remove a ban. |
| `/kick` | Remove a player from the server. |
| `/freeze` | Freeze a player. |
| `/unfreeze` | Unfreeze a player. |
| `/report` | Submit a player report. |
| `/reports` | Review and manage reports. |
| `/vanish` | Toggle staff invisibility. |
| `/god` | Toggle god mode where permitted. |
| `/heal` | Restore health. |
| `/feed` | Restore hunger. |
| `/staff` | Access staff mode/tools. |
| `/broadcast` | Send a server-wide announcement. |

## Utilities & additional gameplay

| Command | Purpose |
|---|---|
| `/invsee` | Inspect a player's inventory. |
| `/endersee` | Inspect a player's Ender Chest. |
| `/enderchest` | Open the player's Ender Chest. |
| `/craft` | Open portable crafting. |
| `/shard` | View/manage shards and shard shop. |
| `/msg` | Send a private message. |
| `/reply` | Reply to the latest private message. |
| `/staffchat` | Communicate in staff chat. |
| `/ignore` | Ignore or unignore private messages from a player. |
| `/mail` | Use persistent player mail. |
| `/voice` | Access voice chat features. |
| `/menu` | Open the main SMP menu. |
| `/help` | Open command help. |
| `/guide` | Open the new-player guide. |
| `/favorite` | Manage menu favorites. |
| `/settings` | Open player settings. |
| `/worldinfo` | Display loaded-world information. |
| `/afk` | Toggle AFK status. |
| `/umv` | Multi-world and inventory-group management. |
| `/team` | Manage an SMP team. |
| `/tbank` | Access shared team banking. |
| `/claim` | Access the claim-related competition/ranking system. |
| `/duel` | Challenge players and access duel features. |
| `/schem` | Manage local schematic functionality. |
| `/bw` | Access the optional BedWars module. |
| `/protect` | Access protection-related tools. |

## Category totals

| Category | Commands |
|---|---:|
| Administration & configuration | 14 |
| Economy | 7 |
| Commerce | 13 |
| Teleportation & navigation | 19 |
| Players & progression | 11 |
| Rewards | 5 |
| Moderation | 19 |
| Utilities & additional gameplay | 26 |
| **Total** | **114** |

## Usage notes

- The command name alone does not define its full syntax. Use `/help` or the command's in-game usage output for arguments.
- Some commands may require elevated permissions or an enabled module.
- Optional features such as BedWars and voice chat may require additional setup.
- Do not assume every command is available to every player.
