---
title: "Compute"
source: "https://spaceidle.game-vault.net/wiki/Compute"
retrieved: "2026-07-27"
---

[![](https://img-spaceidle.game-vault.net/thumb/3/39/ComputeScreen.png/300px-ComputeScreen.png)](/wiki/File:ComputeScreen.png)

The Compute screen

Compute is a **system** in Unnamed Space Idle, unlocked right at the start of the game. Here, you can allocate *Compute Power* to various "bars", which grant bonuses to damage and max shields when filled up, or increase the effectiveness of the bars preceding them. Compute progress can be improved with *Compute Speed*, which multiplies the amount of *Compute Power* each bar receives every second. When filled up, they will generate a certain amount of *Compute Levels*, which can be multiplied with boosts to "Compute Levels Gained".

Players start with 10 *Compute Power* by default and can be increased by spending [Void Matter](https://spaceidle.game-vault.net/wiki/Resources#Void_Matter), through [Warp](https://spaceidle.game-vault.net/wiki/Warp_Drive) upgrades or via [Energy Research](https://spaceidle.game-vault.net/wiki/Research#Normal_Research). Additionally, [Salvage](https://spaceidle.game-vault.net/wiki/Resources#Salvage) can also be drained continually in order to improve *Compute Speed*, with a logarithmic effect.

*Compute Power* can be automatically allocated using the *Compute Optimize Button* [AI upgrade](https://spaceidle.game-vault.net/wiki/AI) and its automatic equivalent, the *Compute Auto Optimize* [AI upgrade](https://spaceidle.game-vault.net/wiki/AI).

By default each bar can be filled up to 20 times per second. This can be increased with upgrades from [Base 1](https://spaceidle.game-vault.net/wiki/Bases#Base_1) (whose *Compute Cap+* upgrade adds 20 more levels to all compute bars), Cap+ compute bars (from [Base 2](https://spaceidle.game-vault.net/wiki/Bases#Base_2)'s *Compute Improvements* upgrade), and from [Crew](https://spaceidle.game-vault.net/wiki/Crew).

After reaching a 1.00e22x multiplier to damage and max shields, this bonus will be permanent, all compute bars will disappear, and [prestiging](https://spaceidle.game-vault.net/wiki/Prestige) will not reset the multiplier anymore, which will save a lot of time due to not having to focus on the system anymore after a prestige.

## Contents

* [1 Basic Compute](#Basic_Compute)
* [2 Advanced Compute](#Advanced_Compute)
* [3 Fighter Compute](#Fighter_Compute)
  + [3.1 Priority Order](#Priority_Order)
  + [3.2 Spec Points](#Spec_Points)
* [4 Compute Strata](#Compute_Strata)
  + [4.1 Iteration Points](#Iteration_Points)
  + [4.2 Strata Growths](#Strata_Growths)

## Basic Compute

The first set of compute bars grants a direct boost to damage and max shields. The amount of levels generated from each bar each have diminishing returns due to the *compute exponent*, which can be increased by 0.04 for each successful completion of the [Core Computing challenge](https://spaceidle.game-vault.net/wiki/Challenges#Core_Computing). The total damage/shield bonus is equal to the effects of each bar added together.

For the formulas, L is the number of levels on the upgrade and B is the number of core computing completions.

Unnamed Space Idle Basic Compute

| Name | Level Cost | Effect Formula |
| --- | --- | --- |
| Damage 1.1 | 60 | 0.05\*(8L+1)0.5+0.04B |
| Shield 1.1 | 60 | 0.05\*(8L+1)0.5+0.04B |
| Damage 1.25 | 6000 | 0.125\*(8L+1)0.5+0.04B |
| Shield 1.25 | 6000 | 0.125\*(8L+1)0.5+0.04B |
| Damage 2 | 6.00e5 | 0.5\*(8L+1)0.5+0.04B |
| Shield 2 | 6.00e5 | 0.5\*(8L+1)0.5+0.04B |
| Damage 4 | 6.00e7 | 1.5\*(8L+1)0.5+0.04B |
| Shield 4 | 6.00e7 | 1.5\*(8L+1)0.5+0.04B |
| Damage 10 | 6.00e9 | 4.5\*(8L+1)0.5+0.04B |
| Shield 10 | 6.00e9 | 4.5\*(8L+1)0.5+0.04B |

## Advanced Compute

*Advanced Compute* is unlocked from an upgrade from [Base 2](https://spaceidle.game-vault.net/wiki/Bases#Base_2). Instead of providing damage/shield bonuses, these bars increase the maximum number of times the previous compute bars can fill up every second. For example, having 1000 levels of 1.1 Cap+ will increase the speed cap of Damage 1.1 and Shield 1.1 by 1000, with the exception of 1.1 Cap+++, which increases the speed cap of 1.1 Cap+ Cap+ by `(levels of 1.1 Cap+++)^1.23`.

Unnamed Space Idle Advanced Compute

| Name | Level Cost |
| --- | --- |
| 1.1 Cap+ | 6.00e12 |
| 1.25 Cap+ | 6.00e15 |
| 2 Cap+ | 6.00e18 |
| 4 Cap+ | 6.00e21 |
| 10 Cap+ | 6.00e24 |
| 1.1 Cap+ Cap+ | 6.00e28 |
| 1.25 Cap+ Cap+ | 6.00e32 |
| 2 Cap+ Cap+ | 6.00e36 |
| 4 Cap+ Cap+ | 6.00e40 |
| 10 Cap+ Cap+ | 6.00e44 |
| 1.1 Cap+++ | 6.00e58 |

## Fighter Compute

**Major Spoilers**
for Sectors 75+
(click here to dismiss)

*Fighter Compute* is unlocked at sector 75. It works very differently to previous compute systems, as it now no longer buffs the players damage and max shields, instead increasing their [fighter](https://spaceidle.game-vault.net/wiki/Fighters) stats. Compute now also works with tiers instead of pure levels: Levels have no direct effect until getting to the next tier of a given bar, after which levels reset and that bar tiers up, increasing the level cost, and the respective fighter stat.

*Fighter Compute* and *Spec Points* still reset on prestige, though the 1.00e22x boost to damage and shield doesn't.

Unnamed Space Idle Fighter Compute

| Name | Levels to Next Tier | Level Cost at Tier 0 | Cost Scaling | Effect Formula |
| --- | --- | --- | --- | --- |
| Damage | 1.00e5 | 6.00e69 | \*10/tier | 1.1tier |
| Durability | 1.00e5 | 6.00e69 | \*10/tier | 1.1tier |
| Maneuverability | 1.00e5 | 6.00e73 | \*100/tier | 1+0.2\*tier |
| Speed | 1.00e5 | 6.00e76 | \*1000/tier | 1+0.05\*tier |
| Weapon Range | 1.00e6 | 6.00e78 | \*1e4/tier | 1+0.05\*tier |
| Resource Gain | 1.00e6 | 6.00e80 | \*1e5/tier | 1.25tier |

#### Priority Order

Upgrades are leveled in order of the shortest time required to level up. If two upgrades take the same amount of time, the following priority is used:
Resource Gain → Damage → Durability → Weapon Range → Maneuverability → Speed.

### Spec Points

*Spec Points* are obtained every time players tier up *Fighter Compute* 7 times (reduced by 2 with [Compute Spec Mastery](https://spaceidle.game-vault.net/wiki/Crew#Mastery), then reduced by 1 each with 116 and 142 reinforce rewards). *Spec Points* can be used on several upgrades and can be respec-ed for free with no cooldown.

Effects per level are additive unless otherwise stated. In cost formulas, n is the number of levels you already have. *Hangar Bay Focus* and *Adaptium Collector* are unlocked on reaching sector 82. *Damage Tuning* and *Hull Enhancement* are unlocked on clearing BB1 in galaxy UNND-GLX-z89-5.

Unnamed Space Idle Compute Spec Point Upgrades

| Name | Icon | Max Level | Cost Formula | Effect |
| --- | --- | --- | --- | --- |
| Pulverium Damage Focus |  | 5 | n+1 | Fighter Pulverium Part Damage x1.25 |
| Fortifium Damage Focus |  | 5 | n+1 | Fighter Fortifium Part Damage x1.25 |
| Adaptium Damage Focus |  | 5 | n+1 | Fighter Adaptium Part Damage x1.25 |
| Pulverium Collector |  | 5 | n+1 | Pulverium Amount Multiplier x1.3 |
| Fortifium Collector |  | 5 | n+1 | Fortifium Amount Multiplier x1.3 |
| Adaptium Collector |  | 5 | n+1 | Adaptium Amount Multiplier x1.3 |
| Speedy Assembly |  | 3 | 2n+1 | Fighter Spawn Time x0.8 (Multiplicative) |
| Pristine Armor |  | 2 | 2n+2 | Fighter First Pass Damage Taken Divider x2 Fighter Durability x2 |
| Damage Tradeoff |  | 4 | 2n+2 | Fighter Damage x1.5 Fighter Efficiency x0.67 (Multiplicative) |
| Resource Tradeoff |  | 4 | 2n+2 | Fighter Efficiency x1.5 Fighter Damage x0.67 (Multiplicative) |
| Damage Tuning |  | 10 | n+1 | Fighter Damage x1.1 (Multiplicative) |
| Hull Enhancement |  | 10 | n+1 | Fighter Durability x1.1 (Multiplicative) |

## Compute Strata

**Major Spoilers**
for Sectors 150+
(click here to dismiss)

### Iteration Points

### Strata Growths

| Unnamed Space Idle Wiki This box: [view](/wiki/Template:NavBox "Template:NavBox") • [talk](https://spaceidle.game-vault.net/wiki/Template_talk:NavBox) • [edit](https://spaceidle.game-vault.net/w/index.php?title=Template:NavBox&action=edit) | |
| --- | --- |
| Systems | [Core](https://spaceidle.game-vault.net/wiki/Core) • [Compute](https://spaceidle.game-vault.net/wiki/Compute) • [Synth](https://spaceidle.game-vault.net/wiki/Synth) • [V-Device](https://spaceidle.game-vault.net/wiki/V-Device) • [Prestige](https://spaceidle.game-vault.net/wiki/Prestige) • [Reactor](https://spaceidle.game-vault.net/wiki/Reactor) • [Research](https://spaceidle.game-vault.net/wiki/Research) • [Bases](https://spaceidle.game-vault.net/wiki/Bases) • [Challenges](https://spaceidle.game-vault.net/wiki/Challenges) • [Warp Drive](https://spaceidle.game-vault.net/wiki/Warp_Drive) • [Crew](https://spaceidle.game-vault.net/wiki/Crew) • [Task List](https://spaceidle.game-vault.net/wiki/Task_List) • [Reinforce](https://spaceidle.game-vault.net/wiki/Reinforce) • [Fleet](https://spaceidle.game-vault.net/wiki/Fleet) |
| General | [Resources](https://spaceidle.game-vault.net/wiki/Resources) • [AI](https://spaceidle.game-vault.net/wiki/AI) • [Enemies](https://spaceidle.game-vault.net/wiki/Enemies) • [Secret Codes](https://spaceidle.game-vault.net/wiki/Secret_Codes) |
| Progression | [Achievements](https://spaceidle.game-vault.net/wiki/Achievements) • [Unlocks](https://spaceidle.game-vault.net/wiki/Unlocks) • [Sectors](https://spaceidle.game-vault.net/wiki/Sectors#tab=sectorTab) • [Offline Progress](https://spaceidle.game-vault.net/wiki/Offline_Progress) |
| Gameplay | [Standard](https://spaceidle.game-vault.net/wiki/Gameplay) • [Capital](https://spaceidle.game-vault.net/wiki/Capital_Gameplay) • [Fleet](https://spaceidle.game-vault.net/wiki/Fleet_Gameplay) |
| Events | [Spacemas](https://spaceidle.game-vault.net/wiki/Events#Spacemas) • [Spaceversary](https://spaceidle.game-vault.net/wiki/Events#Spaceversary) |
| Guides | [All Guides](https://spaceidle.game-vault.net/wiki/Guide:Contents) • [Beginner Tips](https://spaceidle.game-vault.net/wiki/Beginner_Tips) • [Ship Configuration](https://spaceidle.game-vault.net/wiki/Guide:Ship_Configuration) • [Core Computing](https://spaceidle.game-vault.net/wiki/Guide:Core_Computing_Challenge) • [Synth Purity](https://spaceidle.game-vault.net/wiki/Guide:Synth_Purity_Challenge) • [Power Hungry](https://spaceidle.game-vault.net/wiki/Guide:Power_Hungry_Challenge) • [Base Carry](https://spaceidle.game-vault.net/wiki/Guide:Base_Carry_Challenge) • [Galaxies](https://spaceidle.game-vault.net/wiki/Guide:Galaxies) • [Useful Tools](https://spaceidle.game-vault.net/wiki/Useful_Tools) |
| Internal | [Icons](https://spaceidle.game-vault.net/wiki/Internal:Icons) |