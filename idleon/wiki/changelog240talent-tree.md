---
title: "Changelog/2.40/Talent Tree"
source: "https://idleon.wiki/wiki/Changelog/2.40/Talent_Tree"
retrieved: "2026-07-27"
---

## Changes

| Shaman |
| --- |
| **Talents** |
| **Auspicious Aura** |
| ➥ *X 2:* ~~*3*~~ => 0.6 |
| ➥ *Description:* ~~*Casts } aura which heals you and damages monsters. The strength of the aura is {%*~~ => Casts } aura which heals you and damages monsters. The aura deals {% DMG |

## New

| Arcane Cultist |
| --- |
| **Talents** |
| **Arcanist Form** |
| ➥ *Name:*  => Arcanist Form |
| ➥ *Description:*  => Enter/Exit Arcanist Form to collect Tachyons, while coping with new combat stats. Also gives +{% Arcanist DMG |
| ➥ *X 1:*  => 200 |
| ➥ *X 2:*  => 300 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Arcanist Form Dmg |
| ➥ *Skill Index:*  => 585 |
| **Active Data** |
| ➥ *Name:*  => Arcanist Form |
| ➥ *K:*  => 1 |
| ➥ *D:*  => 1 |
| ➥ *S:*  => 1 |
| ➥ *Cooldown:*  => 5 |
| ➥ *Cast Time:*  => 1 |
| ➥ *Mana Cost:*  => 1 |
| ➥ *Af Krange:*  => 230 |
| ➥ *Af Ktype:*  => buff |
| ➥ *Af Kactivity:*  => -2 |
| **Tesseract** |
| ➥ *Name:*  => Tesseract |
| ➥ *Description:*  => Opens the Tesseract, which upgrades Arcanist Form and more. Also gives a +{% boost to Tachyons found. |
| ➥ *X 1:*  => 150 |
| ➥ *X 2:*  => 300 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Tachyons Found |
| ➥ *Skill Index:*  => 586 |
| **Active Data** |
| ➥ *Name:*  => Tesseract |
| ➥ *K:*  => 1 |
| ➥ *D:*  => 1 |
| ➥ *S:*  => 1 |
| ➥ *Cooldown:*  => 3 |
| ➥ *Cast Time:*  => 1 |
| ➥ *Mana Cost:*  => 1 |
| ➥ *Af Krange:*  => 230 |
| ➥ *Af Ktype:*  => buff |
| ➥ *Af Kactivity:*  => -2 |
| **Arcane Skulls** |
| ➥ *Name:*  => Arcane Skulls |
| ➥ *Description:*  => Sizzling skulls are now Arcane, can hit Arcane mobs, and last {% longer. You also cast skulls every basic attack. |
| ➥ *X 1:*  => 300 |
| ➥ *X 2:*  => 300 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Skull Duration |
| ➥ *Skill Index:*  => 587 |
| ➥ *Active Data:*  => None |
| **Arcane Crystals** |
| ➥ *Name:*  => Arcane Crystals |
| ➥ *Description:*  => When fully charged by normal kills, spawns { Arcane mobs immune to non-arcane dmg. Use again to change colour! |
| ➥ *X 1:*  => 3 |
| ➥ *X 2:*  => 50 |
| ➥ *Func X:*  => intervalAdd |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{ Arcane Mobs Spawned |
| ➥ *Skill Index:*  => 588 |
| **Active Data** |
| ➥ *Name:*  => Arcane Crystals |
| ➥ *K:*  => 1 |
| ➥ *D:*  => 1 |
| ➥ *S:*  => 1 |
| ➥ *Cooldown:*  => 2 |
| ➥ *Cast Time:*  => 1 |
| ➥ *Mana Cost:*  => 1 |
| ➥ *Af Krange:*  => 230 |
| ➥ *Af Ktype:*  => buff |
| ➥ *Af Kactivity:*  => -2 |
| **Overwhelming Energy** |
| ➥ *Name:*  => Overwhelming Energy |
| ➥ *Description:*  => During Arcanist Form, defeating arcane mobs perma-buffs EXP, DR, or AFK for the current map up to {x, shown in AFK Info |
| ➥ *X 1:*  => 1 |
| ➥ *X 2:*  => 500 |
| ➥ *Func X:*  => decayMulti |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{X Max Bonus |
| ➥ *Skill Index:*  => 589 |
| ➥ *Active Data:*  => None |
| **Ghastly Power** |
| ➥ *Name:*  => Ghastly Power |
| ➥ *Description:*  => +{% Arcanist DMG and +}% Attack Speed per 100 Tesseract Upgrades total |
| ➥ *X 1:*  => 40 |
| ➥ *X 2:*  => 250 |
| ➥ *Func X:*  => decay |
| ➥ *Y 1:*  => 3 |
| ➥ *Y 2:*  => 300 |
| ➥ *Func Y:*  => decay |
| ➥ *Lvl Up Text:*  => +{% Dmg & +}% Aspd |
| ➥ *Skill Index:*  => 590 |
| ➥ *Active Data:*  => None |
| **Ghoulish Power** |
| ➥ *Name:*  => Ghoulish Power |
| ➥ *Description:*  => +{% Arcanist Accuracy and Defence per 100 Tesseract Upgrades total |
| ➥ *X 1:*  => 10 |
| ➥ *X 2:*  => 250 |
| ➥ *Func X:*  => decay |
| ➥ *Y 1:*  => 10 |
| ➥ *Y 2:*  => 250 |
| ➥ *Func Y:*  => decay |
| ➥ *Lvl Up Text:*  => +{% Acc And Def |
| ➥ *Skill Index:*  => 591 |
| ➥ *Active Data:*  => None |
| **Labotomizer** |
| ➥ *Name:*  => Labotomizer |
| ➥ *Description:*  => +{% Arcanist Critical Hit chance per 10 Laboratory LV |
| ➥ *X 1:*  => 1.5 |
| ➥ *X 2:*  => 200 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Crit Chance |
| ➥ *Skill Index:*  => 592 |
| ➥ *Active Data:*  => None |
| **Individuality** |
| ➥ *Name:*  => Individuality |
| ➥ *Description:*  => +{ base WIS |
| ➥ *X 1:*  => 5 |
| ➥ *Func X:*  => add |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{ Wis |
| ➥ *Skill Index:*  => 593 |
| ➥ *Active Data:*  => None |
| **Primo Prisma** |
| ➥ *Name:*  => Primo Prisma |
| ➥ *Description:*  => Arcane mobs have a {x higher chance of dropping Prisma bubbles. |
| ➥ *X 1:*  => 6 |
| ➥ *X 2:*  => 250 |
| ➥ *Func X:*  => decayMulti |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{X Higher Chance |
| ➥ *Skill Index:*  => 594 |
| ➥ *Active Data:*  => None |
| **Essential Essence** |
| ➥ *Name:*  => Essential Essence |
| ➥ *Description:*  => All Summoning Upgrades are {% cheaper per 100 total upgrades you have! |
| ➥ *X 1:*  => 500 |
| ➥ *X 2:*  => 220 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Cheapness |
| ➥ *Skill Index:*  => 595 |
| ➥ *Active Data:*  => None |
| **Passion Of The Summon** |
| ➥ *Name:*  => Passion Of The Summon |
| ➥ *Description:*  => {x Summoning EXP gain, and }% chance to get a DOUBLE Summoning Familiar! Works on all players. |
| ➥ *X 1:*  => 6 |
| ➥ *X 2:*  => 300 |
| ➥ *Func X:*  => decayMulti |
| ➥ *Y 1:*  => 100 |
| ➥ *Y 2:*  => 150 |
| ➥ *Func Y:*  => decay |
| ➥ *Lvl Up Text:*  => {X Exp, +}% 2X Odds |
| ➥ *Skill Index:*  => 596 |
| ➥ *Active Data:*  => None |
| **Absolute Stardom** |
| ➥ *Name:*  => Absolute Stardom |
| ➥ *Description:*  => Summoning Doublers from Gambit Cavern give the upgrade +{% multi, instead of just +100% multi. |
| ➥ *X 1:*  => 100 |
| ➥ *X 2:*  => 0.15 |
| ➥ *Func X:*  => bigBase |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Better Doublers |
| ➥ *Skill Index:*  => 597 |
| ➥ *Active Data:*  => None |
| **Tachyon Truth** |
| ➥ *Name:*  => Tachyon Truth |
| ➥ *Description:*  => No Bubble Left Behind has a +{% chance to give +3 LV per POW 10 Tachyons collected |
| ➥ *X 1:*  => 12 |
| ➥ *X 2:*  => 250 |
| ➥ *Func X:*  => decay |
| ➥ *Func Y:*  => txt |
| ➥ *Lvl Up Text:*  => +{% Chance |
| ➥ *Skill Index:*  => 598 |
| ➥ *Active Data:*  => None |
| **Backup Energy** |
| ➥ *Name:*  => Backup Energy |
| ➥ *Description:*  => Backup needed? How about {x Tachyon Gain and -} kills needed to charge Arcane Crystals |
| ➥ *X 1:*  => 0.5 |
| ➥ *X 2:*  => 250 |
| ➥ *Func X:*  => decayMulti |
| ➥ *Y 2:*  => 50 |
| ➥ *Func Y:*  => intervalAdd |
| ➥ *Lvl Up Text:*  => {X Tachyon & -} Charge |
| ➥ *Skill Index:*  => 599 |
| ➥ *Active Data:*  => None |