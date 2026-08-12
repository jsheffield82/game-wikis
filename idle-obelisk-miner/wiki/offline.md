---
title: "Offline"
source: "https://shminer.miraheze.org/wiki/Offline"
retrieved: "2026-07-27"
---

| This page is up to date. (v2.2.5) |
| --- |

![](//static.wikitide.net/shminerwiki/2/27/Blank_Button.png)

Offline gains allow players to continue generating resources while not actively playing. Offline progression **simulates** normal gameplay systems but applies several modifiers and behavioral differences compared to active (online) play.  
Offline rewards are therefore a **reduced simulation of gameplay**, not passive rewards granted independently of normal mechanics.

## Contents

* [1 Offline Penalties](#Offline_Penalties)
* [2 Elixir Buffs](#Elixir_Buffs)
  + [2.1 **Buff Uptime Requirement**](#Buff_Uptime_Requirement)
  + [2.2 Critical Effects](#Critical_Effects)
* [3 Star Gains](#Star_Gains)
  + [3.1 Star Following Requirement](#Star_Following_Requirement)
  + [3.2 Offline Star Mechanic](#Offline_Star_Mechanic)
* [4 Offline Drop Threshold Behavior](#Offline_Drop_Threshold_Behavior)
* [5 Navigation](#Navigation)

## Offline Penalties

The following global multipliers apply during offline progression:

| System | Offline Multiplier |
| --- | --- |
| Ore Income | ×0.85 |
| Bar Output | ×0.85 |
| All Star Multiplier | ×0.85[[1]](#cite_note-1) |
| Vein Income | ×0.85 |

The gains are capped to 12h of simulated gameplay.

1. [↑](#cite_ref-1) Without CTRL+F, Star gain becomes **1/5 (20%)** of its 0.85x offline value

## Elixir Buffs

Elixir buffs function during offline progression.

They are not applied separately when rewards are claimed. Instead:

* Elixir buffs are embedded directly into production calculations.
* Offline simulation treats buffs exactly as they would behave during online play.
* Buff effects are assumed active throughout the simulated period.

### **Buff Uptime Requirement**

To build or maintain stacked elixir effects:

* Buff generation must exceed **100% uptime**.

### Critical Effects

During offline progression, critical bonuses are applied using their expected value rather than random rolls.

For example, a 10% chance to deal 3× results in an effective **1.2×** multiplier to uptime.

1
+
p
(
m
−
1
)
{\displaystyle {\displaystyle 1+p(m-1)}}
![{\displaystyle 1+p(m-1)}](/wiki/Special:MathShowImage?hash=b492ec02abddb9895d928d81d4766e41&mode=mathml)

## Star Gains

Star gain functions during offline progression but includes an additional conditional penalty.

### Star Following Requirement

If the player is **not following the star**, offline star gains are further reduced:

* Star gain becomes **1/5 (20%)** of its normal offline value.

To avoid this penalty, the player must:

1. Unlock the skill **[CTRL+F](/wiki/Skill-Tree "Skill-Tree")**
2. Actively **follow the star** before going offline

### Offline Star Mechanic

Each Star has 5 different floors which it can spawn on, see [below](/wiki/Stargazing#Star_Floors "Stargazing"). Stars do not move between floors while offline. You can use this to keep a Star on a floor by closing the game just before Stars move to new floors, then reopening it immediately after they would have moved.

Gaining stars offline behaves differently depending on if you have the Skill [Ctrl+F 'Stars'](/wiki/Skill-Tree#Skills "Skill-Tree") unlocked and are following a star (Option 1), or if you don't use Ctrl+F Stars following (Option 2).  
You can follow a Star by either clicking the "follow" button in the Stargazing menu or by clicking the Star indicator below the Relic Chest Meter, which appears when you are on a floor which currently has a Star on it.

Option 1:  
If you follow a Star and then exit the game, you will gain only the Star you followed using this formula:  







Gained Stars
=

Spawned Stars
×

Autocatch Chance
×
(



S
t
a
r
F
l
o
o
r
s
U
n
l
o
c
k
e
d
5
)
{\displaystyle {\displaystyle {\text{Gained Stars}}={\text{Spawned Stars}}\times {\text{Autocatch Chance}}\times ({\frac {StarFloorsUnlocked}{5}})}}
![{\displaystyle {\text{Gained Stars}}={\text{Spawned Stars}}\times {\text{Autocatch Chance}}\times ({\frac {StarFloorsUnlocked}{5}})}](/wiki/Special:MathShowImage?hash=744cab539fe58cb34120f010998148c7&mode=mathml)  
You do not gain any other Stars which share the same spawn floor. If a star can appear on floors you haven't yet unlocked (for example, Orion is split between World 2 and World 3 floors), you won't get those floors' fractions of the star income (reflected above in the "Star Floors Unlocked / 5" segment.

Option 2:  
Exit the game while on a floor where a Star can spawn on. It does not matter if a Star is currently on this floor. When you come back online, you will gain all Stars which can spawn on this floor. Each Star uses this formula to calculate how many you gain:  







Gained Stars
=

Spawned Stars
×

Autocatch Chance
×


1
5
{\displaystyle {\displaystyle {\text{Gained Stars}}={\text{Spawned Stars}}\times {\text{Autocatch Chance}}\times {\frac {1}{5}}}}
![{\displaystyle {\text{Gained Stars}}={\text{Spawned Stars}}\times {\text{Autocatch Chance}}\times {\frac {1}{5}}}](/wiki/Special:MathShowImage?hash=5237261ac3f6474164311e69ce9082e8&mode=mathml)  
The 1/5 multiplier in this formula exists to represent the 5 different floors the Star could move to.

In any case, your offline gains will be based on the floor you went offline on, e.g., if you go offline on a floor that has ores that can only be damaged by super crits, your clear rate will suffer as if you had stayed on that floor for the entirety of your offline time.  
Boosts to spawn rates, autocatch, and other stats from temporary buffs and fueled [Drones](/wiki/Drones#Drone_Fuel "Drones") will apply to your offline gains if you enable them when you log back on.

## Offline Drop Threshold Behavior

Offline progression can slightly benefit extremely rare drops such as cards or shards.

All offline progress for a given card or shard is taken as a lump, and a single RNG roll is made at increased odds based on that. For example, if a drop chance is **1:25000**, and you collect 10000 of the relevant resource while offline, it makes a single roll at 10000:25000 odds (2:5, or 40% chance if success). If you collect 25000 while offline, the roll has a 100% chance of success, guaranteeing a drop.

This protects you against unlucky streaks that could otherwise delay a shard drop for a long time (like pet levels…), but it does mean that if you collect *more* than the odds, the excess is wasted, as you can only earn one at a time with this method.

## Navigation

[Menu](/wiki/Obelisk_Miner_Wiki#Content "Obelisk Miner Wiki")

|  |  |  |  |  |
| --- | --- | --- | --- | --- |
| Permanent | **•**  [Prestige](/wiki/Prestige "Prestige") **•**  [Drones](/wiki/Drones "Drones") **•**  [Chests](/wiki/Chests "Chests") **•**  [Relics](/wiki/Chests#Relic_Chests "Chests") **•**  [Store](/wiki/Store "Store") **•**  [Workshop](/wiki/Workshop "Workshop") **•**  [Skill-Tree](/wiki/Skill-Tree "Skill-Tree") **•**  [Challenges](/wiki/Challenges "Challenges") **•**  [Cards](/wiki/Cards "Cards") **•**  [Pets](/wiki/Pets "Pets") **•**  [Construct](/wiki/Construct "Construct") **•**  [Stargazing](/wiki/Stargazing "Stargazing") **•**  [Archaeology](/wiki/Archaeology "Archaeology") **•**  [Fishing](/wiki/Fishing "Fishing") **•**  [Arcanist](/wiki/Arcanist "Arcanist") | | | |
| This Prestige | **•**  [Craft](/wiki/Craft "Craft") **•**  [Upgrades](/wiki/Upgrades "Upgrades") **•**  [Sell](/wiki/Sell "Sell") **•**  [Contracts](/wiki/Contracts "Contracts") | | | |
| Miscellaneous | **•**  [Stats](/wiki/Stats "Stats") **•**  [Cloud](/wiki/Cloud "Cloud") | | | |
| Others | **•**  [Obelisk](/wiki/Obelisk "Obelisk") **•**  [Events](/wiki/Events "Events") **•** [Codes](/wiki/Codes "Codes") **•** [Founder](/wiki/Founder "Founder") **•**     [Floors](/wiki/Floors "Floors") **•**     [Ores](/wiki/Ores "Ores") **•**     [Veins](/wiki/Veins "Veins") **•**     [Items](/wiki/Items "Items")  **•**     [Skins](/wiki/Skins "Skins")  **•**     [Stickers](/wiki/Stickers "Stickers") **•**     [Lootbugs](/wiki/Lootbugs "Lootbugs") **•**     [Lootfrogs](/wiki/Lootfrogs "Lootfrogs") **•**     [Bombs](/wiki/Bombs "Bombs") **•** Offline **•** [Pins](/wiki/Pins "Pins") **•** [Calculators](/wiki/Calculators "Calculators") **•** [Guides](/wiki/Guides "Guides") **•** [FAQ](/wiki/FAQ "FAQ") | | | |
| Wiki | **•** [Contact Us](/wiki/Obelisk:Contact "Obelisk:Contact") **•** [External Resources](/wiki/External_Resources "External Resources") | | | |