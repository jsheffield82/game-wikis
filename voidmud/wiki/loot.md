---
title: "Loot"
source: "https://www.voidmud.com/wiki/loot.html"
retrieved: "2026-07-27"
---

Command Reference

# Loot

In-game equivalent: `help loot`

**Command reference:** This page documents the in-game `loot` command.

LOOT

Usage: loot loot <#> loot <#> to <container> loot all loot all to <container> loot ground <#> loot ground <#> to <container> loot bag loot bag <container> loot bag clear loot auto loot auto status loot auto on loot auto off loot <#> always loot <#> never loot all always loot all never

Description: Shows items you can loot from kills or on the ground. Numbers match what you see in the last loot list.

Auto-loot: Set a preferred loot bag with "loot bag <container>", then enable auto-loot with "loot auto on". Auto-loot only takes items you mark with "loot <#> always". Use "loot <#> never" to ignore that item ID. Use "loot all always" to auto-loot every item, except item IDs you marked with "loot <#> never". Auto-loot may overfill your loot bag. If it does, you must remove items before manually putting more into that bag.

Examples: loot - list loot and ground loot loot 1 - take item #1 loot 2 to backpack - put item #2 in your backpack loot all - take all corpse loot loot ground 1 - pick up the first ground item loot bag backpack - set backpack as your loot bag loot auto on - enable auto-loot loot auto - toggle auto-loot on or off loot 3 always - always auto-loot this item ID loot 4 never - never auto-loot this item ID loot all always - auto-loot every item into your loot bag

Notes:

Loot numbers start at 1

Containers must be valid and have space

Loot can expire or vanish if you wait too long

Ground items are in your current room