---
title: "Veins"
source: "https://shminer.miraheze.org/wiki/Veins"
retrieved: "2026-07-27"
---

| This page is up to date. (v2.2.5) |
| --- |

[![](//static.wikitide.net/shminerwiki/e/e8/Pirate_Vein.png)](/wiki/Veins "Veins")

![](//static.wikitide.net/shminerwiki/2/27/Blank_Button.png)[![](//static.wikitide.net/shminerwiki/e/e8/Pirate_Vein.png)](/wiki/Veins "Veins")

**Veins** are a currency similar to [Ores](/wiki/Ores "Ores") and [Bars](/wiki/Craft#Crafting_Bars "Craft"), but they do not reset when you Prestige. When an Ore Node is upgraded to a Vein Node, it gives both the original Ores and Veins based on the Zone. Veins are unlocked by buying a [Vein Research](/wiki/Construct#Research "Construct") in the [Construct](/wiki/Construct "Construct") menu, which requires level 19 [Obelisk](/wiki/Obelisk#Unlocks "Obelisk") to access. They are used for various upgrades in [Statues](/wiki/Construct#Statues "Construct"), [Monuments](/wiki/Construct#Monuments "Construct"), [Stargazing](/wiki/Stargazing#Upgrade_Costs "Stargazing") and others.

## Contents

* [1 Vein Upgrades](#Vein_Upgrades)
* [2 Unlocking Veins](#Unlocking_Veins)
* [3 Vein Types](#Vein_Types)
  + [3.1 Golden Veins](#Golden_Veins)
  + [3.2 Rainbow Veins](#Rainbow_Veins)
  + [3.3 Gleaming Veins](#Gleaming_Veins)
* [4 Vein Spawn Mechanics](#Vein_Spawn_Mechanics)
* [5 Vein Spawn Rate](#Vein_Spawn_Rate)
  + [5.1 Rate in Fraction](#Rate_in_Fraction)
  + [5.2 Rate in Words](#Rate_in_Words)
  + [5.3 Misinterpretation](#Misinterpretation)
* [6 Veins](#Veins)
* [7 Gallery](#Gallery)
* [8 Navigation](#Navigation)

## Vein Upgrades

See also: [Stats#Veins](/wiki/Stats#Veins "Stats")

* [Vein Spawn Rate Multiplier](/wiki/Stats#tabber-Vein_Spawn_Rate_Multiplier "Stats") - Chance for an [ore](/wiki/Ores "Ores") to transform into a vein
* [Vein Income Multiplier](/wiki/Stats#tabber-Vein_Income_Multiplier "Stats") - Increases amount of veins obtained
* [Golden Vein Chance](/wiki/Stats#tabber-Golden_Vein_Chance "Stats") - Provides a chance for a **vein** to spawn as a golden variant
* [Golden Vein Multiplier](/wiki/Stats#tabber-Golden_Vein_Multiplier "Stats") - Increases amount of veins obtained from golden veins (base x5)
* [Rainbow Vein Chance](/wiki/Stats#tabber-Rainbow_Vein_Chance "Stats") - Provides a chance for a **golden vein** to spawn as a rainbow variant
* [Rainbow Vein Multiplier](/wiki/Stats#tabber-Rainbow_Vein_Multiplier "Stats") - Increases amount of veins obtained from rainbow veins (base x20)
* [Gleaming Vein Chance](/wiki/Stats#tabber-Gleaming_Vein_Chance "Stats") - Provides a chance for a vein to spawn as a gleaming variant
* [Gleaming Vein Multiplier](/wiki/Stats#tabber-Gleaming_Vein_Multiplier "Stats") - Increases amount of **veins** obtained from gleaming veins (base x5)

## Unlocking Veins

See also: [Construct#Research](/wiki/Construct#Research "Construct")

Unlocking the vein for a specific zone requires a [research](/wiki/Construct#Research "Construct") to be performed, which costs bars from that zone and veins from the previous zone (with the exception of the first vein). After unlocking a vein, there is a chance for an ore node in the corresponding zone to be "replaced" by a vein node. Vein nodes still give the ore that they replaced, but also give veins. Veins are not reset on prestige. In world 1, the chance of a vein spawning decreases as you go to later zones, but spawn rate within a zone does not change. In other worlds the vein spawn rate is fixed across all zones.

## Vein Types

Depending on current game progress and upgrades, veins can spawn as special type veins, which provide bigger gain multipliers. All vein type gains are affected by [Vein income multiplier](/wiki/Stats#tabber-Vein_Income_Multiplier "Stats") and also certain effects stack multiplicatively. Amount of veins obtained is not affected by [floor](/wiki/Floors#Floor_Types "Floors") multipliers.

### Golden Veins

[![](//static.wikitide.net/shminerwiki/5/5c/Neon_Vein_Full_Golden.png)](/wiki/File:Neon_Vein_Full_Golden.png) Golden Veins are upgraded versions of regular veins and have a base vein multiplier of 5. See sources of [Golden Vein Chance](/wiki/Stats#tabber-Golden_Vein_Chance "Stats") and [Golden Vein Multiplier](/wiki/Stats#tabber-Golden_Vein_Multiplier "Stats").

### Rainbow Veins

[![](//static.wikitide.net/shminerwiki/8/82/Neon_Vein_Full_Rainbow.png)](/wiki/File:Neon_Vein_Full_Rainbow.png) Rainbow Veins are upgraded versions of Golden veins and have a base vein multiplier of 20. This multiplies with the existing Golden Vein Multiplier. See sources of [Rainbow Vein Chance](/wiki/Stats#tabber-Rainbow_Vein_Chance "Stats") and [Rainbow Vein Multiplier](/wiki/Stats#tabber-Rainbow_Vein_Multiplier "Stats").

### Gleaming Veins

[![](//static.wikitide.net/shminerwiki/c/cb/Neon_Vein_Full_Rainbow_Gleaming.png)](/wiki/File:Neon_Vein_Full_Rainbow_Gleaming.png) Gleaming Veins can occur independently of Golden and Rainbow veins and their effect stacks on top of other vein variants multiplicatively resulting in huge bonus to obtained gains with base vein multiplier of 5. See sources of [Gleaming Vein Chance](/wiki/Stats#tabber-Gleaming_Vein_Chance "Stats") and [Gleaming Vein Multiplier](/wiki/Stats#tabber-Gleaming_Vein_Multiplier "Stats").

## Vein Spawn Mechanics

When a node spawns, it rolls for vein chance, golden vein chance and gleaming vein chance. If golden vein chance succeeds, it then rolls for rainbow vein chance. If a vein fails the golden vein roll, it can never be a rainbow vein, even if it's turned into a vein or turned golden by [veinmorpher](/wiki/Veinmorpher "Veinmorpher"). But a node can also fail the roll for a vein but succeed the rolls for golden and rainbow vein, if veinmorpher turns it into a vein it will be a rainbow vein.

## Vein Spawn Rate

### Rate in Fraction

Please note this formula is often misinterpreted. Do not alter it without checking with the Wiki team.

The number of veins that spawn on a floor is determined by comparing your [Vein Spawn Rate Multiplier](/wiki/Stats#Veins "Stats") with the vein's rarity. Each ore node will roll a number between 0 and 1, if it's less than the output of the following formula, it will be a vein. You can find your [Vein Spawn Rate Multiplier](/wiki/Stats#Veins "Stats") in the [Stats](/wiki/Stats "Stats") screen. 2x Vein Spawn Research comes from the Research tab in Construct.

Vein Spawn Rate Multiplier
×
(
1

 or 
2

 (with 2x Research)
)


Rarity
×

Ores Per Floor
{\displaystyle {\displaystyle {\frac {{\text{Vein Spawn Rate Multiplier}}\times (1{\text{ or }}2{\text{ (with 2x Research)}})}{{\text{Rarity}}\times {\text{Ores Per Floor}}}}}}
![{\displaystyle {\frac {{\text{Vein Spawn Rate Multiplier}}\times (1{\text{ or }}2{\text{ (with 2x Research)}})}{{\text{Rarity}}\times {\text{Ores Per Floor}}}}}](/wiki/Special:MathShowImage?hash=6527220f7795a42f98685c66fa0d427f&mode=mathml)

If your 






Vein Spawn Rate Multiplier
×
(
1

 or 
2
)
{\displaystyle {\displaystyle {\text{Vein Spawn Rate Multiplier}}\times (1{\text{ or }}2)}}
![{\displaystyle {\text{Vein Spawn Rate Multiplier}}\times (1{\text{ or }}2)}](/wiki/Special:MathShowImage?hash=8c967f4fe954cf8485a3151fde58e7e9&mode=mathml) is three times the rarity, you would expect 3 ores to be veins on a floor on average.

### Rate in Words

First, the game looks at your 






Vein Spawn Rate Multiplier
{\displaystyle {\displaystyle {\text{Vein Spawn Rate Multiplier}}}}
![{\displaystyle {\text{Vein Spawn Rate Multiplier}}}](/wiki/Special:MathShowImage?hash=509f3ea7bf966af4947d5db81c1d252e&mode=mathml), and doubles it if you have 






2x Research
{\displaystyle {\displaystyle {\text{2x Research}}}}
![{\displaystyle {\text{2x Research}}}](/wiki/Special:MathShowImage?hash=02167eb3299fbe2f8480a572ff0852da&mode=mathml) for that vein type.

It then divides that number by the rarity of the vein type to determine how many veins, on average, should appear on the floor. (So, a higher rarity value reduces the number of expected veins that will spawn.)

This number is then further divided by the number of ores on screen (10 or 12), to get the chance for *each* ore to upgrade to a vein, to ensure that the expected vein count is correct. (So, more veins on screen means that each individual ore is less likely to become a vein, but the overall number of veins, on average, is identical.)

This result, usually between 0 and 1, is interpreted as a percentage (1 = 100%). Each ore then rolls for its vein upgrade with that chance of success. (Values over 100% don't do anything special; it just means that every ore is guaranteed to upgrade to a vein.)

### Misinterpretation

The "divide by the number of ores on screen" part of the formula is often misinterpreted. The point is that your number of veins per screen is *independent* of how many ores are on screen. If your vein spawn rate is 60x, and you're in the Magma Zone (rarity 20), you will get, on average, 3 magma veins per screen no matter how many ores are on screen. Each ore will have either a 30% chance of becoming a vein on a 10-ore screen, or a 25% chance on a 12-ore screen.

## Veins

| World | Vein | | Floors | Spawn rarity |
| --- | --- | --- | --- | --- |
| World 1 |  | Stone Vein | 1–8 | 15 |
|  | Magma Vein | 9–18 | 20 |
|  | Virtual Vein | 19–24 | 25 |
|  | Space Vein | 25–30 | 30 |
|  | Cloud Vein | 31–36 | 35 |
|  | Atomic Vein | 37–42 | 40 |
| World 2 |  | Deep Sea Vein | 43–48 | 50 |
|  | Beach Vein | 49–54 | 50 |
|  | Valley Vein | 55–60 | 50 |
|  | Jungle Vein | 61–66 | 50 |
|  | Volcano Vein | 67–72 | 50 |
| World 3 |  | Jurassic Vein | 73–78 | 70 |
|  | Roman Vein | 79–84 | 70 |
|  | Industrial Vein | 85–90 | 70 |
|  | Warfront Vein | 91–96 | 70 |
|  | Neon Vein | 97–102 | 70 |
| World 4 |  | Wonderland Vein | 103–108 | 100 |
|  | Pirate Vein | 109–114 | 100 |
|  | Arabian Vein | 115–120 | 100 |
|  | Enchanted Vein | 121-126 | 100 |
|  | Candyland Vein | 127-132 | 100 |

## Gallery

[Regular Veins](#tabber-Regular_Veins)[Full Veins](#tabber-Full_Veins)[Golden Veins](#tabber-Golden_Veins)[Rainbow Veins](#tabber-Rainbow_Veins)

* [![Stone Vein](//static.wikitide.net/shminerwiki/0/04/Stone_Vein.png)](/wiki/File:Stone_Vein.png "Stone Vein")

  Stone Vein
* [![Magma Vein](//static.wikitide.net/shminerwiki/5/51/Magma_Vein.png)](/wiki/File:Magma_Vein.png "Magma Vein")

  Magma Vein
* [![Virtual Vein](//static.wikitide.net/shminerwiki/4/4f/Virtual_Vein.png)](/wiki/File:Virtual_Vein.png "Virtual Vein")

  Virtual Vein
* [![Space Vein](//static.wikitide.net/shminerwiki/2/2e/Space_Vein.png)](/wiki/File:Space_Vein.png "Space Vein")

  Space Vein
* [![Cloud Vein](//static.wikitide.net/shminerwiki/6/6a/Cloud_Vein.png)](/wiki/File:Cloud_Vein.png "Cloud Vein")

  Cloud Vein
* [![Atomic Vein](//static.wikitide.net/shminerwiki/1/1f/Atomic_Vein.png)](/wiki/File:Atomic_Vein.png "Atomic Vein")

  Atomic Vein
* [![Deepsea Vein](//static.wikitide.net/shminerwiki/b/b6/Deepsea_Vein.png)](/wiki/File:Deepsea_Vein.png "Deepsea Vein")

  Deepsea Vein
* [![Beach Vein](//static.wikitide.net/shminerwiki/7/7a/Beach_Vein.png)](/wiki/File:Beach_Vein.png "Beach Vein")

  Beach Vein
* [![Valley Vein](//static.wikitide.net/shminerwiki/b/b5/Valley_Vein.png)](/wiki/File:Valley_Vein.png "Valley Vein")

  Valley Vein
* [![Jungle Vein](//static.wikitide.net/shminerwiki/e/e4/Jungle_Vein.png)](/wiki/File:Jungle_Vein.png "Jungle Vein")

  Jungle Vein
* [![Volcano Vein](//static.wikitide.net/shminerwiki/b/b8/Volcano_Vein.png)](/wiki/File:Volcano_Vein.png "Volcano Vein")

  Volcano Vein
* [![Jurassic Vein](//static.wikitide.net/shminerwiki/3/33/Jurassic_Vein.png)](/wiki/File:Jurassic_Vein.png "Jurassic Vein")

  Jurassic Vein
* [![Roman Vein](//static.wikitide.net/shminerwiki/a/a4/Roman_Vein.png)](/wiki/File:Roman_Vein.png "Roman Vein")

  Roman Vein
* [![Industrial Vein](//static.wikitide.net/shminerwiki/8/8c/Industrial_Vein.png)](/wiki/File:Industrial_Vein.png "Industrial Vein")

  Industrial Vein
* [![Warfront Vein](//static.wikitide.net/shminerwiki/5/5e/Warfront_Vein.png)](/wiki/File:Warfront_Vein.png "Warfront Vein")

  Warfront Vein
* [![Neon Vein](//static.wikitide.net/shminerwiki/8/8e/Neon_Vein.png)](/wiki/File:Neon_Vein.png "Neon Vein")

  Neon Vein
* [![Wonderland Vein](//static.wikitide.net/shminerwiki/5/5f/Wonderland_Vein.png)](/wiki/File:Wonderland_Vein.png "Wonderland Vein")

  Wonderland Vein
* [![Pirate Vein](//static.wikitide.net/shminerwiki/e/e8/Pirate_Vein.png)](/wiki/File:Pirate_Vein.png "Pirate Vein")

  Pirate Vein
* [![Arabian Vein](//static.wikitide.net/shminerwiki/a/a7/Arabian_Vein.png)](/wiki/File:Arabian_Vein.png "Arabian Vein")

  Arabian Vein
* [![Enchanted Vein](//static.wikitide.net/shminerwiki/b/bc/Enchanted_Vein.png)](/wiki/File:Enchanted_Vein.png "Enchanted Vein")

  Enchanted Vein
* [![Candyland Vein](//static.wikitide.net/shminerwiki/d/d9/Candyland_Vein.png)](/wiki/File:Candyland_Vein.png "Candyland Vein")

  Candyland Vein

* [![Stone Vein](//static.wikitide.net/shminerwiki/9/9d/Stone_Vein_Full.png)](/wiki/File:Stone_Vein_Full.png "Stone Vein")

  Stone Vein
* [![Magma Vein](//static.wikitide.net/shminerwiki/f/fb/Magma_Vein_Full.png)](/wiki/File:Magma_Vein_Full.png "Magma Vein")

  Magma Vein
* [![Virtual Vein](//static.wikitide.net/shminerwiki/2/22/Virtual_Vein_Full.png)](/wiki/File:Virtual_Vein_Full.png "Virtual Vein")

  Virtual Vein
* [![Space Vein](//static.wikitide.net/shminerwiki/4/4a/Space_Vein_Full.png)](/wiki/File:Space_Vein_Full.png "Space Vein")

  Space Vein
* [![Cloud Vein](//static.wikitide.net/shminerwiki/b/bb/Cloud_Vein_Full.png)](/wiki/File:Cloud_Vein_Full.png "Cloud Vein")

  Cloud Vein
* [![Atomic Vein](//static.wikitide.net/shminerwiki/d/d3/Atomic_Vein_Full.png)](/wiki/File:Atomic_Vein_Full.png "Atomic Vein")

  Atomic Vein
* [![Deepsea Vein](//static.wikitide.net/shminerwiki/2/2f/Deepsea_Vein_Full.png)](/wiki/File:Deepsea_Vein_Full.png "Deepsea Vein")

  Deepsea Vein
* [![Beach Vein](//static.wikitide.net/shminerwiki/9/93/Beach_Vein_Full.png)](/wiki/File:Beach_Vein_Full.png "Beach Vein")

  Beach Vein
* [![Valley Vein](//static.wikitide.net/shminerwiki/b/bb/Valley_Vein_Full.png)](/wiki/File:Valley_Vein_Full.png "Valley Vein")

  Valley Vein
* [![Jungle Vein](//static.wikitide.net/shminerwiki/5/58/Jungle_Vein_Full.png)](/wiki/File:Jungle_Vein_Full.png "Jungle Vein")

  Jungle Vein
* [![Volcano Vein](//static.wikitide.net/shminerwiki/7/76/Volcano_Vein_Full.png)](/wiki/File:Volcano_Vein_Full.png "Volcano Vein")

  Volcano Vein
* [![Jurassic Vein](//static.wikitide.net/shminerwiki/9/9f/Jurassic_Vein_Full.png)](/wiki/File:Jurassic_Vein_Full.png "Jurassic Vein")

  Jurassic Vein
* [![Roman Vein](//static.wikitide.net/shminerwiki/4/4a/Roman_Vein_Full.png)](/wiki/File:Roman_Vein_Full.png "Roman Vein")

  Roman Vein
* [![Industrial Vein](//static.wikitide.net/shminerwiki/8/87/Industrial_Vein_Full.png)](/wiki/File:Industrial_Vein_Full.png "Industrial Vein")

  Industrial Vein
* [![Warfront Vein](//static.wikitide.net/shminerwiki/c/c4/Warfront_Vein_Full.png)](/wiki/File:Warfront_Vein_Full.png "Warfront Vein")

  Warfront Vein
* [![Neon Vein](//static.wikitide.net/shminerwiki/5/55/Neon_Vein_Full.png)](/wiki/File:Neon_Vein_Full.png "Neon Vein")

  Neon Vein
* [![Wonderland Vein](//static.wikitide.net/shminerwiki/9/94/Wonderland_Vein_Full.png)](/wiki/File:Wonderland_Vein_Full.png "Wonderland Vein")

  Wonderland Vein
* [![Pirate Vein](//static.wikitide.net/shminerwiki/e/ee/Pirate_Vein_Full.png)](/wiki/File:Pirate_Vein_Full.png "Pirate Vein")

  Pirate Vein
* [![Arabian Vein](//static.wikitide.net/shminerwiki/8/89/Arabian_Vein_Full.png)](/wiki/File:Arabian_Vein_Full.png "Arabian Vein")

  Arabian Vein
* [![Enchanted Vein](//static.wikitide.net/shminerwiki/5/54/Enchanted_Vein_Full.png)](/wiki/File:Enchanted_Vein_Full.png "Enchanted Vein")

  Enchanted Vein
* [![Candyland Vein](//static.wikitide.net/shminerwiki/e/e7/Candyland_Vein_Full.png)](/wiki/File:Candyland_Vein_Full.png "Candyland Vein")

  Candyland Vein

* [![Stone Vein](//static.wikitide.net/shminerwiki/8/84/Stone_Vein_Full_Golden.png)](/wiki/File:Stone_Vein_Full_Golden.png "Stone Vein")

  Stone Vein
* [![Magma Vein](//static.wikitide.net/shminerwiki/c/c6/Magma_Vein_Full_Golden.png)](/wiki/File:Magma_Vein_Full_Golden.png "Magma Vein")

  Magma Vein
* [![Virtual Vein](//static.wikitide.net/shminerwiki/8/8e/Virtual_Vein_Full_Golden.png)](/wiki/File:Virtual_Vein_Full_Golden.png "Virtual Vein")

  Virtual Vein
* [![Space Vein](//static.wikitide.net/shminerwiki/2/2b/Space_Vein_Full_Golden.png)](/wiki/File:Space_Vein_Full_Golden.png "Space Vein")

  Space Vein
* [![Cloud Vein](//static.wikitide.net/shminerwiki/4/41/Cloud_Vein_Full_Golden.png)](/wiki/File:Cloud_Vein_Full_Golden.png "Cloud Vein")

  Cloud Vein
* [![Atomic Vein](//static.wikitide.net/shminerwiki/e/eb/Atomic_Vein_Full_Golden.png)](/wiki/File:Atomic_Vein_Full_Golden.png "Atomic Vein")

  Atomic Vein
* [![Deepsea Vein](//static.wikitide.net/shminerwiki/0/0f/Deepsea_Vein_Full_Golden.png)](/wiki/File:Deepsea_Vein_Full_Golden.png "Deepsea Vein")

  Deepsea Vein
* [![Beach Vein](//static.wikitide.net/shminerwiki/4/44/Beach_Vein_Full_Golden.png)](/wiki/File:Beach_Vein_Full_Golden.png "Beach Vein")

  Beach Vein
* [![Valley Vein](//static.wikitide.net/shminerwiki/2/24/Valley_Vein_Full_Golden.png)](/wiki/File:Valley_Vein_Full_Golden.png "Valley Vein")

  Valley Vein
* [![Jungle Vein](//static.wikitide.net/shminerwiki/9/96/Jungle_Vein_Full_Golden.png)](/wiki/File:Jungle_Vein_Full_Golden.png "Jungle Vein")

  Jungle Vein
* [![Volcano Vein](//static.wikitide.net/shminerwiki/b/b3/Volcano_Vein_Full_Golden.png)](/wiki/File:Volcano_Vein_Full_Golden.png "Volcano Vein")

  Volcano Vein
* [![Jurassic Vein](//static.wikitide.net/shminerwiki/1/16/Jurassic_Vein_Full_Golden.png)](/wiki/File:Jurassic_Vein_Full_Golden.png "Jurassic Vein")

  Jurassic Vein
* [![Roman Vein](//static.wikitide.net/shminerwiki/a/ab/Roman_Vein_Full_Golden.png)](/wiki/File:Roman_Vein_Full_Golden.png "Roman Vein")

  Roman Vein
* [![Industrial Vein](//static.wikitide.net/shminerwiki/d/d4/Industrial_Vein_Full_Golden.png)](/wiki/File:Industrial_Vein_Full_Golden.png "Industrial Vein")

  Industrial Vein
* [![Warfront Vein](//static.wikitide.net/shminerwiki/2/2f/Warfront_Vein_Full_Golden.png)](/wiki/File:Warfront_Vein_Full_Golden.png "Warfront Vein")

  Warfront Vein
* [![Neon Vein](//static.wikitide.net/shminerwiki/5/5c/Neon_Vein_Full_Golden.png)](/wiki/File:Neon_Vein_Full_Golden.png "Neon Vein")

  Neon Vein
* [![Wonderland Vein](//static.wikitide.net/shminerwiki/8/86/Wonderland_Vein_Full_Golden.png)](/wiki/File:Wonderland_Vein_Full_Golden.png "Wonderland Vein")

  Wonderland Vein
* [![Pirate Vein](//static.wikitide.net/shminerwiki/8/87/Pirate_Vein_Full_Golden.png)](/wiki/File:Pirate_Vein_Full_Golden.png "Pirate Vein")

  Pirate Vein
* [![Arabian Vein](//static.wikitide.net/shminerwiki/4/45/Arabian_Vein_Full_Golden.png)](/wiki/File:Arabian_Vein_Full_Golden.png "Arabian Vein")

  Arabian Vein
* [![Enchanted Vein](//static.wikitide.net/shminerwiki/9/91/Enchanted_Vein_Full_Golden.png)](/wiki/File:Enchanted_Vein_Full_Golden.png "Enchanted Vein")

  Enchanted Vein
* [![Candyland Vein](//static.wikitide.net/shminerwiki/e/eb/Candyland_Vein_Full_Golden.png)](/wiki/File:Candyland_Vein_Full_Golden.png "Candyland Vein")

  Candyland Vein

* [![Stone Vein](//static.wikitide.net/shminerwiki/3/3b/Stone_Vein_Full_Rainbow.png)](/wiki/File:Stone_Vein_Full_Rainbow.png "Stone Vein")

  Stone Vein
* [![Magma Vein](//static.wikitide.net/shminerwiki/0/02/Magma_Vein_Full_Rainbow.png)](/wiki/File:Magma_Vein_Full_Rainbow.png "Magma Vein")

  Magma Vein
* [![Virtual Vein](//static.wikitide.net/shminerwiki/0/07/Virtual_Vein_Full_Rainbow.png)](/wiki/File:Virtual_Vein_Full_Rainbow.png "Virtual Vein")

  Virtual Vein
* [![Space Vein](//static.wikitide.net/shminerwiki/6/6e/Space_Vein_Full_Rainbow.png)](/wiki/File:Space_Vein_Full_Rainbow.png "Space Vein")

  Space Vein
* [![Cloud Vein](//static.wikitide.net/shminerwiki/3/3a/Cloud_Vein_Full_Rainbow.png)](/wiki/File:Cloud_Vein_Full_Rainbow.png "Cloud Vein")

  Cloud Vein
* [![Atomic Vein](//static.wikitide.net/shminerwiki/2/26/Atomic_Vein_Full_Rainbow.png)](/wiki/File:Atomic_Vein_Full_Rainbow.png "Atomic Vein")

  Atomic Vein
* [![Deepsea Vein](//static.wikitide.net/shminerwiki/8/83/Deepsea_Vein_Full_Rainbow.png)](/wiki/File:Deepsea_Vein_Full_Rainbow.png "Deepsea Vein")

  Deepsea Vein
* [![Beach Vein](//static.wikitide.net/shminerwiki/1/10/Beach_Vein_Full_Rainbow.png)](/wiki/File:Beach_Vein_Full_Rainbow.png "Beach Vein")

  Beach Vein
* [![Valley Vein](//static.wikitide.net/shminerwiki/a/a6/Valley_Vein_Full_Rainbow.png)](/wiki/File:Valley_Vein_Full_Rainbow.png "Valley Vein")

  Valley Vein
* [![Jungle Vein](//static.wikitide.net/shminerwiki/1/17/Jungle_Vein_Full_Rainbow.png)](/wiki/File:Jungle_Vein_Full_Rainbow.png "Jungle Vein")

  Jungle Vein
* [![Volcano Vein](//static.wikitide.net/shminerwiki/3/36/Volcano_Vein_Full_Rainbow.png)](/wiki/File:Volcano_Vein_Full_Rainbow.png "Volcano Vein")

  Volcano Vein
* [![Jurassic Vein](//static.wikitide.net/shminerwiki/5/54/Jurassic_Vein_Full_Rainbow.png)](/wiki/File:Jurassic_Vein_Full_Rainbow.png "Jurassic Vein")

  Jurassic Vein
* [![Roman Vein](//static.wikitide.net/shminerwiki/9/9d/Roman_Vein_Full_Rainbow.png)](/wiki/File:Roman_Vein_Full_Rainbow.png "Roman Vein")

  Roman Vein
* [![Industrial Vein](//static.wikitide.net/shminerwiki/b/b9/Industrial_Vein_Full_Rainbow.png)](/wiki/File:Industrial_Vein_Full_Rainbow.png "Industrial Vein")

  Industrial Vein
* [![Warfront Vein](//static.wikitide.net/shminerwiki/0/05/Warfront_Vein_Full_Rainbow.png)](/wiki/File:Warfront_Vein_Full_Rainbow.png "Warfront Vein")

  Warfront Vein
* [![Neon Vein](//static.wikitide.net/shminerwiki/8/82/Neon_Vein_Full_Rainbow.png)](/wiki/File:Neon_Vein_Full_Rainbow.png "Neon Vein")

  Neon Vein
* [![Wonderland Vein](//static.wikitide.net/shminerwiki/7/7f/Wonderland_Vein_Full_Rainbow.png)](/wiki/File:Wonderland_Vein_Full_Rainbow.png "Wonderland Vein")

  Wonderland Vein
* [![Pirate Vein](//static.wikitide.net/shminerwiki/9/9a/Pirate_Vein_Full_Rainbow.png)](/wiki/File:Pirate_Vein_Full_Rainbow.png "Pirate Vein")

  Pirate Vein
* [![Arabian Vein](//static.wikitide.net/shminerwiki/a/a1/Arabian_Vein_Full_Rainbow.png)](/wiki/File:Arabian_Vein_Full_Rainbow.png "Arabian Vein")

  Arabian Vein
* [![Enchanted Vein](//static.wikitide.net/shminerwiki/6/64/Enchanted_Vein_Full_Rainbow.png)](/wiki/File:Enchanted_Vein_Full_Rainbow.png "Enchanted Vein")

  Enchanted Vein
* [![Candyland Vein](//static.wikitide.net/shminerwiki/f/f8/Candyland_Vein_Full_Rainbow.png)](/wiki/File:Candyland_Vein_Full_Rainbow.png "Candyland Vein")

  Candyland Vein

## Navigation

[Menu](/wiki/Obelisk_Miner_Wiki#Content "Obelisk Miner Wiki")

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Permanent | **•**  [Prestige](/wiki/Prestige "Prestige") **•**  [Drones](/wiki/Drones "Drones") **•**  [Chests](/wiki/Chests "Chests") **•**  [Relics](/wiki/Chests#Relic_Chests "Chests") **•**  [Store](/wiki/Store "Store") **•**  [Workshop](/wiki/Workshop "Workshop") **•**  [Skill-Tree](/wiki/Skill-Tree "Skill-Tree") **•**  [Challenges](/wiki/Challenges "Challenges") **•**  [Cards](/wiki/Cards "Cards") **•**  [Pets](/wiki/Pets "Pets") **•**  [Construct](/wiki/Construct "Construct") **•**  [Stargazing](/wiki/Stargazing "Stargazing") **•**  [Archaeology](/wiki/Archaeology "Archaeology") **•**  [Fishing](/wiki/Fishing "Fishing") **•**  [Arcanist](/wiki/Arcanist "Arcanist") | | | |
| This Prestige | **•**  [Craft](/wiki/Craft "Craft") **•**  [Upgrades](/wiki/Upgrades "Upgrades") **•**  [Sell](/wiki/Sell "Sell") **•**  [Contracts](/wiki/Contracts "Contracts") | | | |
| Miscellaneous | **•**  [Stats](/wiki/Stats "Stats") **•**  [Cloud](/wiki/Cloud "Cloud") | | | |
| Others | **•**  [Obelisk](/wiki/Obelisk "Obelisk") **•**  [Events](/wiki/Events "Events") **•** [Codes](/wiki/Codes "Codes") **•** [Founder](/wiki/Founder "Founder") **•**     [Floors](/wiki/Floors "Floors") **•**     [Ores](/wiki/Ores "Ores") **•**     Veins **•**     [Items](/wiki/Items "Items")  **•**     [Skins](/wiki/Skins "Skins")  **•**     [Stickers](/wiki/Stickers "Stickers") **•**     [Lootbugs](/wiki/Lootbugs "Lootbugs") **•**     [Lootfrogs](/wiki/Lootfrogs "Lootfrogs") **•**     [Bombs](/wiki/Bombs "Bombs") **•** [Offline](/wiki/Offline "Offline") **•** [Pins](/wiki/Pins "Pins") **•** [Calculators](/wiki/Calculators "Calculators") **•** [Guides](/wiki/Guides "Guides") **•** [FAQ](/wiki/FAQ "FAQ") | | | |
| Wiki | **•** [Contact Us](/wiki/Obelisk:Contact "Obelisk:Contact") **•** [External Resources](/wiki/External_Resources "External Resources") | | | |