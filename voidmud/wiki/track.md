---
title: "Track"
source: "https://www.voidmud.com/wiki/track.html"
retrieved: "2026-07-27"
---

Command Reference

# Track

In-game equivalent: `help track`

**Command reference:** This page documents the in-game `track` command.

Track

Syntax:

```
 track
 track all
 track rares
 track <name>
 track all <name>
 track help
```

`track` scans for NPCs in your zone based on your Tracking skill.

Output:

```
 Rare spawns are shown first and highlighted.
 Then standard tracked NPCs are listed in a target-list style:
  t# ft away  direction  NPC
```

Filtering:

```
 `track <name>` filters by NPC name/short text.
 `track all <name>` shows the full filtered list.
```

Range and list size:

```
 Better Tracking skill improves scan distance.
 `track` shows a default limited list.
 `track all` shows full results.
```

Notes:

```
 You must be trained in Tracking to use this command.
 Results register into your target list for quick follow-up targeting.
 Some NPCs are intentionally hidden from tracking (special/no-target/invisible types).
```

Examples:

```
 track
 track rares
 track all
 track all frog
```