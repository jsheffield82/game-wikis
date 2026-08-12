---
title: "Spells"
source: "https://www.voidmud.com/wiki/spells.html"
retrieved: "2026-07-27"
---

Command Reference

# Spells

In-game equivalent: `help spells`

**Command reference:** This page documents the in-game `spells` command.

Spells

Syntax:

```
 spells [<min>] [<max>]
 spells <pet|buff|debuff|detrimental|heal|charm>
 spells <resist|situational|movement>
 spells <search term>
```

Category filters (resist, situational, movement) use the same category groups as the 'buffs' command, so you can see exactly which spells fall in the buckets 'buffs' treats as opt-in. 'spells extra' is an alias for 'spells situational'.

Explanation: No arguments: spells Displays your available spells from level 1 to your current level.

Single level: spells <min> Displays your available spells at the specified level <min>.

Range of levels: spells <min> <max> Displays your available spells from level <min> to level <max>.

Examples: spells Show all your spells up to your current level.

spells 1 Show spells available at level 1.

spells 5 10 Show spells available from level 5 to 10.

spells swords Spells for Shm/Enc/Mag:

```
  Level: 41
    Shock of Swords
```

```
  Level: 49
    Rain of Swords
```

```
NOTE: Everyone gets the spell 'Origin'. Origin will gate you back to your starting city, where you first started in the game. Simply 'cast origin' (15 second cast time). There is a 10 minute delay to recast Origin.
```

Everyone also gets the spell 'Into the Void'. If you cast Into the Void from any zone, it will transport you to the Void. Casting Into the Void again from within the Void, will transport you back to the place where you originally casted. So if you're camping and need to go sell or need to go afk, you can cast Into the Void and go camp out in the Void. This effect lasts over reboots.