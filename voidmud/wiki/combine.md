---
title: "Combine"
source: "https://www.voidmud.com/wiki/combine.html"
retrieved: "2026-07-27"
---

Command Reference

# Combine

In-game equivalent: `help combine`

**Command reference:** This page documents the in-game `combine` command.

Combine

Use `combine` to craft with a tradeskill container (forge, oven, loom, research book, sewing kit, etc.).

Syntax:

```
 combine <container>
 combine <container> repeat
```

Basic use:

```
 Move the recipe components into the container (see `help move`), then
 `combine <container>`. If the contents match a recipe, the combine is
 attempted against your tradeskill skill.
```

Repeat mode:

```
 `combine <container> repeat` performs the combine as normal, then
 automatically refills the container from your inventory with the same
 components so you can immediately combine again. This is the easy way to
 grind out skill-ups on one recipe:
```

```
  > combine sewing kit repeat
  ...combine happens...
  You move Silk Thread to Deluxe Sewing Kit.
  You move Silk Swatch to Deluxe Sewing Kit.
  Repeat: Deluxe Sewing Kit is restocked. Combine again to continue.
```

```
 Then just repeat the same command until you run out of materials.
```

Repeat notes:

* The first combine must start from a normally filled container; repeat

```
   only refills it afterward.
```

* Components are pulled from your open inventory only - worn/equipped

```
   items are never taken.
```

* Anything the combine left inside the container counts toward the next

```
   attempt first; repeat only tops up what is missing.
```

* If you are out of a component you get a warning naming it and how many

```
   more you need.
```

* Recipes that consume the container itself cannot be restocked.

```
See also: help move, help put, help tradeskills
```