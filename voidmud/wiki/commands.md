---
title: "Commands"
source: "https://www.voidmud.com/wiki/commands.html"
retrieved: "2026-07-27"
---

Command Reference

# Commands

In-game equivalent: `help commands`

**Command reference:** This page documents the in-game `commands` command.

Important Commands

```
Note: for a full list of commands type 'commands'.
```

Typical MUD stuff:

* Obvious exits like north, south, east, northeast.
* look: look at your room's contents or at an item

```
   look at <item> in <container>
```

* alias: set alias commands to make life easier. Like EQ macros!

```
   see help alias for more.
```

* who: see who's online
* title: build your pretitle/title/achievement display (see [help title](title.html))
* stand: useful for after you've fallen down (maybe by feigning death)
* screen: change your screen dimensions with 'screen <width> <height>'

Movement:

* n/s/e/w/ne/nw/se/sw (you know, cardinal directions)

```
   Limited by your run speed - your movement will be queued over time.
```

* N/S/E/W/NE/NW/SE/SW

```
   Quick-run: starts autorun in that direction until blocked or stopped.
```

* run: essential mapped travel to landmarks, targets, and zone lines

```
   Type 'run' to list destinations; use 'run zone <name>' to cross a border.
   See help run and help race guides.
```

* swim up / swim down

```
   Vertical swim movement between map layers when terrain rules allow it (see help swim)
```

Combat:

* look: be sure to look at your enemy for a difficult rating
* target: target your enemy by name (must be in your room) or by number
* attack: turn your attack on/off
* consider: consider an enemy's difficulty
* combat: guide to estimating offensive and defensive stat impact

Equipment/Items:

* equip/unequip: wear or remove some armor or weapon
* loot: loot #, or loot ground #
* move: move items between inventory and containers

```
   move <item> to <container>
   move <qty> <item> to <container>
   move <item> from <container>
   move <qty> <item> from <container>
```

* put: alias to move (also supports `put <item> in <container>`)
* combine: attempt a tradeskill combine in a container
* restack: merge matching stackable items in your inventory and bags
* insert/uninsert: for handling equipment augmentations
* upgrade: use Small Radiant Shards to increase item radiance (see [help upgrade](upgrade.html))
* label: add a custom label to an item for easier identification
* list/buy/sell: vendor commands (see [help merchants](merchants.html))

```
   sell <item> in <container>
```

Spells:

* spells: lists all spells available to you

```
   spells 1 5: shows all spells available to your class from level 1 to 5
   spells <class> 1 5: shows all spells available to cleric from level 1 to 5
```

* spell <name>: get more information about a specific spell
* twist: build and run bard song rotation sets (see [help twist](twist.html))

Skills:

* train: see all skils available to you and your levels
* use: use a skill (example: use kick)

Talking:

* <channel name> hi!: talk on a channel
* last <channel>: review recent channel messages (example: last chat)
* say: say something the people in your room
* tell <player> <message>: send a private tell
* tell -h / last tell: review recent tells from this login session

Quests:

* say: sometimes NPCs will respond to certain things you say
* trade: used to trade items to a quest NPC
* give: alias to trade