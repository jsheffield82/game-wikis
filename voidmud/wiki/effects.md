---
title: "Effects"
source: "https://www.voidmud.com/wiki/effects.html"
retrieved: "2026-07-27"
---

Command Reference

# Effects

In-game equivalent: `help effects`

**Command reference:** This page documents the in-game `effects` command.

Effects

Syntax:

```
 effects
 effects <target>
 effects remove <#>
```

`effects` lists the active spell effects (buffs and debuffs) currently on you, split into beneficial and detrimental groups.

Each entry shows:

```
 A number (its position within that group)
 Effect name
 Remaining duration
 Caster (who applied it, when it can be determined)
```

Duration is shown as:

```
 A tick count and an approximate time in seconds, e.g. "10 ticks (~60s)"
 "Fading" for an effect about to wear off
 "Permanent" for effects that do not expire on their own
```

Removing effects:

```
 effects remove <#>   Removes the beneficial effect with that number, as shown
                      in the Beneficial Effects list.
 Only beneficial effects can be removed this way, and some are locked and
 cannot be removed manually (you'll be told if one is).
```

Inspecting others:

```
 effects <target>     Show the effects on yourself or one of your own pets.
```

Notes:

```
 Effects are read from your current buff/debuff data. If the caster of an
 effect can't be determined, the caster column may show as Unknown.
```

Examples:

```
 effects
 effects mag_pet
 effects remove 2
```

```
Related commands: buffs, cast, dispel
```