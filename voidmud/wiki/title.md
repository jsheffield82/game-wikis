---
title: "Title"
source: "https://www.voidmud.com/wiki/title.html"
retrieved: "2026-07-27"
---

Command Reference

# Title

In-game equivalent: `help title`

**Command reference:** This page documents the in-game `title` command.

Title System

`title` lets you build a persistent display title from unlocked pieces.

Format: 1. Pretitle (optional) 2. Your character name (fixed) 3. Title (optional) 4. Achievement title (optional)

Commands:

* `title`

```
  Shows your current setup and all unlocked options.
```

* `title <p> <t> <a>`

```
  Select by index from the displayed lists.
  Use `0` for any slot you want empty.
```

Example:

* `title 2 1 0`

```
  Uses pretitle option 2, title option 1, and no achievement title.
```

Unlocks:

* Some title options are automatic (class/race/rebirth progression).
* Additional options can be granted by staff.

Staff:

* `title grant <player> <pre|title|achievement> <text>`

Your title appears in `who` and `finger`.