---
title: "Swim"
source: "https://www.voidmud.com/wiki/swim.html"
retrieved: "2026-07-27"
---

Command Reference

# Swim

In-game equivalent: `help swim`

**Command reference:** This page documents the in-game `swim` command.

SWIM

usage:

```
 swim up
 swim down
```

Swim down rules:

* You must be standing on water terrain (w, W, r, or R).
* A lower map layer must exist at your current location.
* The tile directly below you on that lower layer must be walkable.

Swim up rules:

* You must be standing on a walkable tile.
* A higher map layer must exist at your current location.
* The tile directly above you on that higher layer must be water (w, W, r, or R).

If any requirement is not met, swim up/down will fail.