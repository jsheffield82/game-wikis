---
title: "Changelog/1.77/Talents"
source: "https://idleon.wiki/wiki/Changelog/1.77/Talents"
retrieved: "2026-07-27"
---

## Changes

| Wizard |
| --- |
| **Talents** |
| **Mana Is Life** |
| ➥ *Description:* ~~*{% of taken dmg is dealt to MP. Also passively boosts MP regen by +}%*~~ => {% dmg taken is dealt to MP. Also, +}% Multikill per Damage Tier (World 3 feature) |
| ➥ *Y 1:* ~~*15*~~ => 40 |
| ➥ *Y 2:* ~~*0.35*~~ => 100 |
| ➥ *Func Y:* ~~*bigBase*~~ => decay |
| ➥ *Lvl Up Text:* ~~*+{% Dmg & }% Mp Regen*~~ => +{% Dmg & }% Mk Per Tier |

| Mage |
| --- |
| **Talents** |
| **Energy Bolt** |
| **Active Data** |
| ➥ *Cast Time:* ~~*1.1*~~ => 0.5 |
| ➥ *Af Krange:* ~~*1*~~ => 200 |
| ➥ *Af Ktype:* ~~*auto*~~ => line |

## New

| Elemental Sorcerer |
| --- |
| **Talents** |
| **Meteor Shower** |
| ➥ *Name:*  => Meteor Shower |
| ➥ *Description:*  => Rains down } meteors onto nearby platforms, which deal {% damage |
| ➥ *X 1:*  => 200 |
| ➥ *X 2:*  => 2.5 |
| ➥ *Func X:*  => bigBase |
| ➥ *Y 1:*  => 10 |
| ➥ *Y 2:*  => 7 |
| ➥ *Func Y:*  => intervalAdd |
| ➥ *Lvl Up Text:*  => +{% Dmg & +} Meteors |
| ➥ *Skill Index:*  => 495 |
| **Active Data** |
| ➥ *Name:*  => Meteor Shower |
| ➥ *K:*  => 1.2 |
| ➥ *D:*  => 1.2 |
| ➥ *S:*  => 1 |
| ➥ *Cooldown:*  => 12 |
| ➥ *Cast Time:*  => 0.8 |
| ➥ *Mana Cost:*  => 50 |
| ➥ *Af Krange:*  => 50 |
| ➥ *Af Ktype:*  => auto |
| **Lightning Barrage** |
| ➥ *Name:*  => Lightning Barrage |
| ➥ *Description:*  => Your next attack casts a lightning strike, dealing {% dmg to up to } mobs |
| ➥ *X 1:*  => 700 |
| ➥ *X 2:*  => 8 |
| ➥ *Func X:*  => bigBase |
| ➥ *Y 1:*  => 2 |
| ➥ *Y 2:*  => 20 |
| ➥ *Func Y:*  => intervalAdd |
| ➥ *Lvl Up Text:*  => +{% Dmg & +} Mobs |
| ➥ *Skill Index:*  => 496 |
| **Active Data** |
| ➥ *Name:*  => Lightning Barrage |
| ➥ *K:*  => 1 |
| ➥ *D:*  => 1.3 |
| ➥ *S:*  => 1 |
| ➥ *Cooldown:*  => 4 |
| ➥ *Cast Time:*  => 0.55 |
| ➥ *Mana Cost:*  => 60 |
| ➥ *Input Req:*  => 2 |
| ➥ *Af Krange:*  => 200 |
| ➥ *Af Ktype:*  => line |
| **Radiant Chainbolt** |
| ➥ *Name:*  => Radiant Chainbolt |
| ➥ *Description:*  => Cast a bolt with {% dmg and bounces up to } times, losing dmg each time |
| ➥ *X 1:*  => 50 |
| ➥ *X 2:*  => 4 |
| ➥ *Func X:*  => bigBase |
| ➥ *Y 1:*  => 3 |
| ➥ *Y 2:*  => 10 |
| ➥ *Func Y:*  => intervalAdd |
| ➥ *Lvl Up Text:*  => +{% Dmg |
| ➥ *Skill Index:*  => 497 |
| **Active Data** |
| ➥ *Name:*  => Radiant Chainbolt |
| ➥ *K:*  => 1.3 |
| ➥ *D:*  => 1 |
| ➥ *S:*  => 1 |
| ➥ *Cooldown:*  => 8 |
| ➥ *Cast Time:*  => 0.95 |
| ➥ *Mana Cost:*  => 100 |
| ➥ *Af Krange:*  => 50 |
| ➥ *Af Ktype:*  => auto |
| **Dimensional Wormhole** |
| ➥ *Name:*  => Dimensional Wormhole |
| ➥ *Description:*  => Spawns Wormhole Mobs which give +{% XP & Drop per Wormhole kill and spawn more. |
| ➥ *X 1:*  => 17 |
| ➥ *X 2:*  => 70 |
| ➥ *Func X:*  => decay |
| ➥ *Y 1:*  => 43 |
| ➥ *Y 2:*  => 0.2 |
| ➥ *Func Y:*  => bigBase |
| ➥ *Lvl Up Text:*  => +{% Reward & +} Sec |
| ➥ *Skill Index:*  => 498 |
| **Active Data** |
| ➥ *Name:*  => Dimensional Wormhole |
| ➥ *K:*  => 1 |
| ➥ *D:*  => 1 |
| ➥ *S:*  => 1.3 |
| ➥ *Cooldown:*  => 120 |
| ➥ *Cast Time:*  => 0.95 |
| ➥ *Mana Cost:*  => 100 |
| ➥ *Af Krange:*  => 50 |
| ➥ *Af Ktype:*  => auto |
| **Chaotic Force** |
| ➥ *Name:*  => Chaotic Force |
| ➥ *Description:*  => Basic attacks have a {% chance to create either a Fireball, Tornado, or Volcano. |
| ➥ *X 1:*  => 75 |
| ➥ *X 2:*  => 110 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Chance |
| ➥ *Skill Index:*  => 499 |
| ➥ *Active Data:*  => None |
| **Believer Strength** |
| ➥ *Name:*  => Believer Strength |
| ➥ *Description:*  => +{ Weapon Power for every 10 Divinity Lvs of this character. |
| ➥ *X 1:*  => 7 |
| ➥ *X 2:*  => 100 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{ Wep Power Per 10 Lv |
| ➥ *Skill Index:*  => 500 |
| ➥ *Active Data:*  => None |
| **Memorial Skulls** |
| ➥ *Name:*  => Memorial Skulls |
| ➥ *Description:*  => +{% Kill per Kill per 1000 WIS. Each kill is worth more kills! |
| ➥ *X 1:*  => 40 |
| ➥ *X 2:*  => 100 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Kill Per Kill Per 1000 |
| ➥ *Skill Index:*  => 531 |
| ➥ *Active Data:*  => None |
| **Skill Wiz** |
| ➥ *Name:*  => Skill Wiz |
| ➥ *Description:*  => WIS has a {% larger impact on Skill Efficiency. Also, +} WIS. |
| ➥ *X 1:*  => 60 |
| ➥ *X 2:*  => 80 |
| ➥ *Func X:*  => decay |
| ➥ *Y 1:*  => 1 |
| ➥ *Y 2:*  => 2 |
| ➥ *Func Y:*  => intervalAdd |
| ➥ *Lvl Up Text:*  => +{% Impact & +} Wis |
| ➥ *Skill Index:*  => 532 |
| ➥ *Active Data:*  => None |
| **Utmost Intellect** |
| ➥ *Name:*  => Utmost Intellect |
| ➥ *Description:*  => +{% WIS, and +} Max Talent Lv for 'Book of the Wise' |
| ➥ *X 1:*  => 15 |
| ➥ *X 2:*  => 100 |
| ➥ *Func X:*  => decay |
| ➥ *Y 1:*  => 1 |
| ➥ *Func Y:*  => add |
| ➥ *Lvl Up Text:*  => +{% Wis & +} Max Lv |
| ➥ *Skill Index:*  => 533 |
| ➥ *Active Data:*  => None |
| **The Family Guy** |
| ➥ *Name:*  => The Family Guy |
| ➥ *Description:*  => +{% larger Family Bonuses than what is displayed from bonuses given by this player |
| ➥ *X 1:*  => 40 |
| ➥ *X 2:*  => 100 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Bonus |
| ➥ *Skill Index:*  => 144 |
| ➥ *Active Data:*  => None |
| **Polytheism** |
| ➥ *Name:*  => Polytheism |
| ➥ *Description:*  => Link to 2nd God based on Talents Lv. Stand under Omniphau God to De-Level. |
| ➥ *X 1:*  => 70 |
| ➥ *X 2:*  => 200 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Div Pts Passive Bonus |
| ➥ *Skill Index:*  => 505 |
| ➥ *Active Data:*  => None |
| **Shared Beliefs** |
| ➥ *Name:*  => Shared Beliefs |
| ➥ *Description:*  => +{% Divinity EXP Gain for all characters. Multiplicative too, divinilicious! |
| ➥ *X 1:*  => 100 |
| ➥ *X 2:*  => 100 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Exp Gain For All |
| ➥ *Skill Index:*  => 506 |
| ➥ *Active Data:*  => None |
| **Gods Chosen Children** |
| ➥ *Name:*  => Gods Chosen Children |
| ➥ *Description:*  => +{% DMG for all chars per GOD Rank. Reach all 10 Gods first... |
| ➥ *X 1:*  => 10 |
| ➥ *X 2:*  => 200 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Dmg Per God Rank |
| ➥ *Skill Index:*  => 507 |
| ➥ *Active Data:*  => None |
| **Wormhole Emperor** |
| ➥ *Name:*  => Wormhole Emperor |
| ➥ *Description:*  => +{% DMG per POW 10 kills of Wormhole Mobs. Applies to all characters! |
| ➥ *X 1:*  => 1.5 |
| ➥ *X 2:*  => 150 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Dmg Per Power Of 10 Kills |
| ➥ *Skill Index:*  => 508 |
| ➥ *Active Data:*  => None |
| **Symbols Of Beyond ~P** |
| ➥ *Name:*  => Symbols Of Beyond ~p |
| ➥ *Description:*  => +{ Lv for all talents higher than Lv 1. This bonus goes up every 20 lvs |
| ➥ *X 1:*  => 1 |
| ➥ *X 2:*  => 20 |
| ➥ *Func X:*  => intervalAdd |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +1 All Lvs Every 20 Lvs |
| ➥ *Skill Index:*  => 539 |
| ➥ *Active Data:*  => None |