---
title: "Useitem"
source: "https://www.voidmud.com/wiki/useitem.html"
retrieved: "2026-07-27"
---

Command Reference

# Useitem

In-game equivalent: `help useitem`

**Command reference:** This page documents the in-game `useitem` command.

USEITEM

The 'useitem' command activates the magical effect of an item.

Syntax:

```
  useitem <item name>
  useitem <item name> at <target>
  useitem <item name> at <target #>
```

If no target is provided and the spell needs a target, your current target will be sent. If you dont have a target, YOU are the target. To use a number, reference the bracketed index shown by 'look' (for example: [2] Goblin Scout â cast Frost Bolt at 2).

This will trigger the spell or effect contained within the specified item, as long as it is equipped and has a magical ability.

Example:

```
  useitem Ring of Flames
```

```
Note: Items with some abilities like Identify require the target to be
```

holding the item to be identified. See [help hold](hold.html).

```
Note: Some item-based buffs are suspended and will remain active as long
```

as the item stays equipped.