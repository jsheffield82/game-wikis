---
title: "Heroicstats"
source: "https://www.voidmud.com/wiki/heroicstats.html"
retrieved: "2026-07-27"
---

Commands & Reference

# Heroicstats

In-game equivalent: `help heroicstats`

HEROICSTATS

Heroic stats are advanced stat bonuses found on high-end gear. Each heroic point does two things:

* Raises the base stat
* Raises that stat's cap

Example:

* Heroic STR +1 gives +1 STR and +1 STR cap.

--------------------------------------------------------------------- ACTIVE HEROIC EFFECTS

Heroic STR

* Raises STR and STR cap
* Improves melee damage scaling
* Improves shield AC contribution
* Adds endurance and endurance regen scaling

Heroic STA

* Raises STA and STA cap
* Adds max HP
* Improves HP regen scaling
* Adds endurance and endurance regen scaling

Heroic AGI

* Raises AGI and AGI cap
* Improves avoidance scaling
* Adds endurance and endurance regen scaling

Heroic DEX

* Raises DEX and DEX cap
* Improves ranged damage scaling
* Adds endurance and endurance regen scaling

Heroic INT

* Raises INT and INT cap
* INT casters gain max mana and mana regen scaling
* Improves worn spell damage scaling

Heroic WIS

* Raises WIS and WIS cap
* WIS casters gain max mana and mana regen scaling
* Improves worn heal amount scaling

Heroic CHA

* Raises CHA and CHA cap
* Improves chance to avoid THREATENINGLY faction aggro
* Improves detrimental spell landing (better resist modifier)
* Improves positive faction gains

--------------------------------------------------------------------- HEROIC RESISTS

Heroic MR/FR/CR/PR/DR/Corruption all currently:

* Increase the corresponding resist value
* Increase that resist cap by the same amount

This means heroic resist points [help both your current resist and your maximum possible resist](#).

--------------------------------------------------------------------- NOTES

* Heroic benefits can be class-sensitive (for mana/heal/spell paths).
* Values are tuned in code and may be rebalanced over time.

Use:

```
  score st
```

to view your current heroic-related values.

See also:

```
  help stats
```