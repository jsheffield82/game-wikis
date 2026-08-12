---
title: "Changelog/0.1.30b/Quests"
source: "https://idleon.wiki/wiki/Changelog/0.1.30b/Quests"
retrieved: "2026-07-27"
---

## Changes

| Gangster Gus |
| --- |
| **Perfect Progress Score** |
| ➥ *DialogueText:* ~~*If you get 100% Progress by passing them rooms you'll awaken the boss... and you KNOW he finna have that loot on 'im! QUEST:Defeat Snakenhotep who will come out of hiding if you get 100% Progress.*~~ => If you get 100% Progress by passing them rooms you'll awaken the boss... and you KNOW he finna have that loot on 'im!   QUEST:Defeat Snakenhotep who will come out of hiding if you get 100% Progress. |
| **Sanke Revival Denial** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Nah man I ain't gon let this slide. You go on in there and defeat that big bad for real!   QUEST: Defeat Enraged Snakenhotep. I'll give you a hint... those skull rocks must be destroyed at all costs! |
| ➥ *NextIndex:*  => 12 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 11 |
| *Rewards* |
| ➥ *0:*  => 3x [Dungeon Loot Dice](/wiki/Dungeon_Loot_Dice "Dungeon Loot Dice") |
| ➥ *1:*  => 25x [Dungeon Credits](/wiki/Dungeon_Credits "Dungeon Credits") |
| ➥ *QuestName:*  => Gangster Gus3 |
| ➥ *Difficulty:*  => 5 |
| ➥ *Name:*  => Sanke Revival Denial |
| ➥ *CustomType:*  => Gangster Gus3 |
| *Custom Array* |
| ➥ *0:*  => Defeat Snakenhotep 2: > 1 |

| Bandit Bob |
| --- |
| **The Desert Dungeon Prequest** |
| ➥ *DialogueText:* ~~*Door wont open? You gotta find yourself one of them magic Sesame Seeds! They're a 1 in 100 drop from the mimics outside but only if you're actively farming!   QUEST:Go get a Sesame Seed so you can play the party dungeon!*~~ => You can enter the dungeon with one of them magic Sesame Seeds! They're a 1 in 100 drop from the mimics outside but only if you're actively farming!   QUEST:Go get a Sesame Seed a rare drop from actively fighting Mimics. |

| Stiltzcho |
| --- |
| **Outta The Way Slimes** |
| ➥ *DialogueText:* ~~*Thay do respawn very quick so you must do it fast! Remember to Forfeit the Quest using the Codex if you run out of time!   QUEST:Kill 12 Slimes before time runs out*~~ => Thay do respawn very quick so you must do it fast! Remember to Forfeit the Quest using the Codex if you run out of time!   QUEST:Kill 10 Slimes before time runs out |
| *Rewards* |
| ➥ *0:* ~~*1000x Class Experience*~~ => 2000x Class Experience |
| *Custom Array* |
| ➥ *0:* ~~*Slimes Defeated > 12*~~ => Slimes Defeated > 10 |
| ➥ *1:* ~~*Time Left: > 1*~~ => Time Left: > 1 |
| **No Stone Unturned** |
| ➥ *DialogueText:* ~~*There must be some sort of clue there. I'll wait here while you go searching that way I can be well rested to investigate your find!   QUEST:Kill Baby Boas until you find a clue*~~ => There must be some sort of clue there. I'll wait here while you go searching that way I can be well rested to investigate your find!   QUEST:Kill Baby Boa Snakes until you find a clue |
| *Item Req* |
| ➥ *0:* ~~*5x [Strange Rock](/wiki/Strange_Rock "Strange Rock")*~~ => 4x [Strange Rock](/wiki/Strange_Rock "Strange Rock") |

## New

| Falloween Pumpkin |
| --- |
| **The Spookyness** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Falloween is meant to be scary and what's scarier than death right? Go kill some monsters!   QUEST:Defeat monsters without having AUTO turned on. |
| ➥ *NextIndex:*  => 5 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 4 |
| *Rewards* |
| ➥ *0:*  => 40x [Gem](/wiki/Gem "Gem") |
| ➥ *1:*  => 4x [Spooky Time Candy](/wiki/Spooky_Time_Candy "Spooky Time Candy") |
| ➥ *Difficulty:*  => 1 |
| ➥ *Name:*  => The Spookyness |
| *Custom Array* |
| ➥ *0:*  => Defeat monsters: > 50 |
| **The Scaryness** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Hmm that may have scared the monsters but you seem unfazed... how about you go play a party dungeon? I heard those things are a true nightmare!   QUEST:Play a party dungeon with a party of 4 or more people. |
| ➥ *NextIndex:*  => 8 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 7 |
| *Rewards* |
| ➥ *0:*  => 50x [Gem](/wiki/Gem "Gem") |
| ➥ *1:*  => 5x [Spooky Time Candy](/wiki/Spooky_Time_Candy "Spooky Time Candy") |
| ➥ *Difficulty:*  => 3 |
| ➥ *Name:*  => The Scaryness |
| *Custom Array* |
| ➥ *0:*  => Play a Party Dungeon: > 1 |
| ➥ *1:*  => Have 4 people in Party: > 1 |
| **The Horroriness** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Hmm still not scared eh? Well let's see if you can stomach the sheer terror of a RECYCLED QUEST!   QUEST:Defeat monsters without having AUTO turned on. |
| ➥ *NextIndex:*  => 11 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 10 |
| *Rewards* |
| ➥ *0:*  => 50x [Gem](/wiki/Gem "Gem") |
| ➥ *1:*  => 5x [Spooky Time Candy](/wiki/Spooky_Time_Candy "Spooky Time Candy") |
| ➥ *Difficulty:*  => 5 |
| ➥ *Name:*  => The Horroriness |
| *Custom Array* |
| ➥ *0:*  => Defeat Monsters: > 300 |
| **The Booeyness** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Ok ok you've got nerves of steel. Let's get back to scaring others then!   QUEST:Say 'boo' to 200 different people without closing the Game. If you do your counter will reset. |
| ➥ *NextIndex:*  => 14 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 13 |
| *Rewards* |
| ➥ *0:*  => 60x [Gem](/wiki/Gem "Gem") |
| ➥ *1:*  => 6x [Spooky Time Candy](/wiki/Spooky_Time_Candy "Spooky Time Candy") |
| ➥ *Difficulty:*  => 7 |
| ➥ *Name:*  => The Booeyness |
| *Custom Array* |
| ➥ *0:*  => Say 'Boo' to People: > 200 |
| **The Afterparty** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Well I've got one last trick for ya... and what a trick it is! After all what's scarier than having to socialize with others??   QUEST: Defeat monsters with other party members around you. |
| ➥ *NextIndex:*  => 17 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 16 |
| *Rewards* |
| ➥ *0:*  => 80x [Gem](/wiki/Gem "Gem") |
| ➥ *1:*  => 6x [Spooky Time Candy](/wiki/Spooky_Time_Candy "Spooky Time Candy") |
| ➥ *Difficulty:*  => 7 |
| ➥ *Name:*  => The Afterparty |
| *Custom Array* |
| ➥ *0:*  => Defeat mobs in Party: > 500 |