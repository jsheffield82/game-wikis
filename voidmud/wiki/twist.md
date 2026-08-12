---
title: "Twist"
source: "https://www.voidmud.com/wiki/twist.html"
retrieved: "2026-07-27"
---

Command Reference

# Twist

In-game equivalent: `help twist`

**Command reference:** This page documents the in-game `twist` command.

Twist Command

Syntax:

```
 twist
 twist add <set> <spell>
 twist del <set> <spell>
 twist reset <set>
 twist <set>
 twist off
 twist list spells
```

Description: The twist command manages up to 10 bard song rotation sets and auto-casts them in order.

How it works:

* Build a set with `twist add`.
* Start a set with `twist <set>`.
* The set casts in a loop, one spell at a time.
* Stop with `twist off`.

Notes:

* Twist rotation only runs while you have a valid target.
* Detrimental twist spells cast on your current target.
* `twist list spells` shows what your character can currently twist.

Examples:

```
 twist add 1 725
 twist add 1 730
 twist 1
 twist off
```

See also:

```
 help spells
 help cast
 help crowd control
```