---
title: "Changelog/1.82/Talents"
source: "https://idleon.wiki/wiki/Changelog/1.82/Talents"
retrieved: "2026-07-27"
---

## Changes

| Maestro |
| --- |
| **Talents** |
| **One Step Ahead** |
| ➥ *Description:* ~~*Check-Mate!*~~ => Check-Mate! +{ Points for the Vee Man! |
| ➥ *X 2:* ~~*1*~~ => 0 |

| Barbarian |
| --- |
| **Talents** |
| **Beefy Bottles** |
| ➥ *Description:* ~~*Each Lv of 'Warriors Only' Bubble raises max Lv of 'CritiKill' Talent, up to +{*~~ => Each Lv of 'Warriors Rule' Bubble raises max Lv of 'CritiKill' Talent, up to +{ |

## New

| Voidwalker |
| --- |
| **Talents** |
| **Void Trial Rerun** |
| ➥ *Name:*  => Void Trial Rerun |
| ➥ *Description:*  => Begin a Speedrun, lasts for {s. Gives } Void Talent Pts per portal unlocked from kills. |
| ➥ *X 1:*  => 150 |
| ➥ *X 2:*  => 1.5 |
| ➥ *Func X:*  => bigBase |
| ➥ *Y 1:*  => 30 |
| ➥ *Func Y:*  => bigBase |
| ➥ *Lvl Up Text:*  => +{S Speedrun Total Time |
| ➥ *Skill Index:*  => 45 |
| **Active Data** |
| ➥ *Name:*  => Void Trial Rerun |
| ➥ *K:*  => 1 |
| ➥ *D:*  => 1 |
| ➥ *S:*  => 1 |
| ➥ *Cooldown:*  => 70010 |
| ➥ *Cast Time:*  => 1 |
| ➥ *Mana Cost:*  => 5 |
| ➥ *Af Krange:*  => 125 |
| ➥ *Af Ktype:*  => buff |
| ➥ *Af Kactivity:*  => -2 |
| **Void Radius** |
| ➥ *Name:*  => Void Radius |
| ➥ *Description:*  => Hits every mob within {px. Also gives +}% Multikill Per Tier for 20 sec if speedrunning. |
| ➥ *X 1:*  => 250 |
| ➥ *X 2:*  => 2 |
| ➥ *Func X:*  => bigBase |
| ➥ *Y 1:*  => 400 |
| ➥ *Y 2:*  => 5 |
| ➥ *Func Y:*  => bigBase |
| ➥ *Lvl Up Text:*  => +{Px Hit Range |
| ➥ *Skill Index:*  => 46 |
| **Active Data** |
| ➥ *Name:*  => Void Radius |
| ➥ *K:*  => 1.15 |
| ➥ *D:*  => 1.35 |
| ➥ *S:*  => 1.3 |
| ➥ *Cooldown:*  => 40 |
| ➥ *Cast Time:*  => 1 |
| ➥ *Mana Cost:*  => 5 |
| ➥ *Af Krange:*  => 400 |
| ➥ *Af Ktype:*  => line |
| **Bossing Vain** |
| ➥ *Name:*  => Bossing Vain |
| ➥ *Description:*  => Boss kills count as portals. Also, each unique boss kill during the speedrun makes mobs respawn +}% faster |
| ➥ *X 1:*  => 100 |
| ➥ *Func X:*  => add |
| ➥ *Y 1:*  => 80 |
| ➥ *Y 2:*  => 200 |
| ➥ *Func Y:*  => decay |
| ➥ *Lvl Up Text:*  => +}% Bonus Per Boss Kill |
| ➥ *Skill Index:*  => 47 |
| ➥ *Active Data:*  => None |
| **Quad Jab** |
| ➥ *Name:*  => Quad Jab |
| ➥ *Description:*  => Punches now hit a 4th time for {% dmg. The other hits do +}% more Dmg |
| ➥ *X 1:*  => 15 |
| ➥ *X 2:*  => 3 |
| ➥ *Func X:*  => intervalAdd |
| ➥ *Y 1:*  => 0.5 |
| ➥ *Func Y:*  => add |
| ➥ *Lvl Up Text:*  => +{% 4Th Dmg & +} Other Dmg |
| ➥ *Skill Index:*  => 48 |
| ➥ *Active Data:*  => None |
| **Enhancement Eclipse** |
| ➥ *Name:*  => Enhancement Eclipse |
| ➥ *Description:*  => Enhances a new Talent for another class every 25 points invested, up to 250. |
| ➥ *X 1:*  => 1 |
| ➥ *Func X:*  => add |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => New Enhancement Every 25 Pts |
| ➥ *Skill Index:*  => 49 |
| ➥ *Active Data:*  => None |
| **Power Orb** |
| ➥ *Name:*  => Power Orb |
| ➥ *Description:*  => +{% DMG for all characters, for every 50 Class LV they are over 200. |
| ➥ *X 1:*  => 25 |
| ➥ *X 2:*  => 200 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Dmg Per 50 Class Lv |
| ➥ *Skill Index:*  => 50 |
| ➥ *Active Data:*  => None |
| **Eternal Str** |
| ➥ *Name:*  => Eternal Str |
| ➥ *Description:*  => +{ base STR for all characters. Also +} max LV to 'Fist of Rage' |
| ➥ *X 1:*  => 2 |
| ➥ *Func X:*  => add |
| ➥ *Y 1:*  => 2 |
| ➥ *Func Y:*  => add |
| ➥ *Lvl Up Text:*  => +{ Base Str And Max Lv |
| ➥ *Skill Index:*  => 51 |
| ➥ *Active Data:*  => None |
| **Eternal Agi** |
| ➥ *Name:*  => Eternal Agi |
| ➥ *Description:*  => +{ base AGI for all characters. Also +} max LV to 'Quickness Boots' |
| ➥ *X 1:*  => 2 |
| ➥ *Func X:*  => add |
| ➥ *Y 1:*  => 2 |
| ➥ *Func Y:*  => add |
| ➥ *Lvl Up Text:*  => +{ Base Agi And Max Lv |
| ➥ *Skill Index:*  => 52 |
| ➥ *Active Data:*  => None |
| **Eternal Wis** |
| ➥ *Name:*  => Eternal Wis |
| ➥ *Description:*  => +{ base WIS for all characters. Also +} max LV to 'Book of the Wise' |
| ➥ *X 1:*  => 2 |
| ➥ *Func X:*  => add |
| ➥ *Y 1:*  => 2 |
| ➥ *Func Y:*  => add |
| ➥ *Lvl Up Text:*  => +{ Base Wis And Max Lv |
| ➥ *Skill Index:*  => 53 |
| ➥ *Active Data:*  => None |
| **Eternal Luk** |
| ➥ *Name:*  => Eternal Luk |
| ➥ *Description:*  => +{ base LUK for all characters. Also +} max LV to 'Lucky Horseshoe' |
| ➥ *X 1:*  => 2 |
| ➥ *Func X:*  => add |
| ➥ *Y 1:*  => 2 |
| ➥ *Func Y:*  => add |
| ➥ *Lvl Up Text:*  => +{ Base Luk And Max Lv |
| ➥ *Skill Index:*  => 54 |
| ➥ *Active Data:*  => None |
| **Exp Cultivation** |
| ➥ *Name:*  => Exp Cultivation |
| ➥ *Description:*  => +{% Class EXP for all characters. |
| ➥ *X 1:*  => 400 |
| ➥ *X 2:*  => 250 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Class Exp |
| ➥ *Skill Index:*  => 55 |
| ➥ *Active Data:*  => None |
| **Voodoo Statufication** |
| ➥ *Name:*  => Voodoo Statufication |
| ➥ *Description:*  => All statues give {% higher Bonuses to all characters |
| ➥ *X 1:*  => 200 |
| ➥ *X 2:*  => 200 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Higher Bonuses |
| ➥ *Skill Index:*  => 56 |
| ➥ *Active Data:*  => None |
| **Species Epoch** |
| ➥ *Name:*  => Species Epoch |
| ➥ *Description:*  => +{% Critters and Souls per combined Trapping and Worship LV above 100 |
| ➥ *X 1:*  => 10 |
| ➥ *X 2:*  => 200 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Critters And Souls |
| ➥ *Skill Index:*  => 57 |
| ➥ *Active Data:*  => None |
| **Master Of The System** |
| ➥ *Name:*  => Master Of The System |
| ➥ *Description:*  => +{% Multikill per tier per 5 maps of Speedrun highscore. Applies to all characters. |
| ➥ *X 1:*  => 20 |
| ➥ *X 2:*  => 200 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Multikill Per Tier |
| ➥ *Skill Index:*  => 58 |
| ➥ *Active Data:*  => None |
| **Blood Marrow** |
| ➥ *Name:*  => Blood Marrow |
| ➥ *Description:*  => +{% Meal Cooking Spd per total LV of all Meals upgraded on the Dinner Table Menu |
| ➥ *X 1:*  => 10 |
| ➥ *X 2:*  => 250 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Meal Spd Per Upg Lv |
| ➥ *Skill Index:*  => 59 |
| ➥ *Active Data:*  => None |