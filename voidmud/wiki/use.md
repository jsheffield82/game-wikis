---
title: "Use"
source: "https://www.voidmud.com/wiki/use.html"
retrieved: "2026-07-27"
---

Command Reference

# Use

In-game equivalent: `help use`

**Command reference:** This page documents the in-game `use` command.

Use

Syntax:

```
 use
 use <ability>
 use auto <ability>
 use unauto <ability>
```

`use` executes class abilities/skills.

Output:

```
 `use` now separates abilities into:
  Combat abilities (with Auto Yes/No)
  Non-combat abilities
```

Auto combat skills:

```
 `use auto <ability>` enables automatic use of a combat ability during combat whenever it is ready.
 `use unauto <ability>` disables that automatic behavior.
```

Examples:

```
 use kick
 use auto kick
 use unauto kick
```

Notes:

```
 Auto skills only apply to combat abilities.
 Auto skills are saved in player data, so they persist.
```