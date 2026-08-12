---
title: "Changelog/0.1.30/Quests"
source: "https://idleon.wiki/wiki/Changelog/0.1.30/Quests"
retrieved: "2026-07-27"
---

## Changes

| Lord of the Hunt |
| --- |
| **To Trap Or Not To Trap** |
| ➥ *ConsumeItems:* ~~*True*~~ => False |

| Snake Jar |
| --- |
| **A Noob, Served Medium Rare!** |
| ➥ *DialogueText:* ~~*Go get me ssssomeone else to eat and make ssssure they're a total noob ssso I can ssswallow them whole!   QUEST:Lure another player to Snakejar's platform and have them say 'Im a total noob'.*~~ => Go get me ssssomeone else to eat and make ssssure they're a total noob ssso I can ssswallow them whole!   QUEST:Lure another player to Snakejar's platform and have them say 'Hi'. |

| Hoggindaz |
| --- |
| **Monke Tower Time!** |
| ➥ *DialogueText:* ~~*Go to the totem in the Goblin Forest. You probably know it as 'that thing that I don't know what it does'.   QUEST:Start a round of Tower Defence by going to the Goblin Map in World 1. Also equip that wax skull!*~~ => Go to the totem in the Glublin Forest. You probably know it as 'that totem thing that I don't know what it is'.   QUEST:Start a round of Tower Defence by going to the Goblin Map in World 1. Also equip that wax skull! |

## New

| Gangster Gus |
| --- |
| **Plunderin Down Yonder** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Ya see that there crypt down yonder? Got mad loot in there but I don't have a walking animation so I'm stuck here... go get me somma that good stuff yea?   QUEST:Play through Snakenhotep's dungeon! |
| ➥ *NextIndex:*  => 4 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 3 |
| *Rewards* |
| ➥ *0:*  => 2x [Dungeon Loot Dice](/wiki/Dungeon_Loot_Dice "Dungeon Loot Dice") |
| ➥ *1:*  => 15x [Dungeon Credits](/wiki/Dungeon_Credits "Dungeon Credits") |
| ➥ *Difficulty:*  => 1 |
| ➥ *Name:*  => Plunderin Down Yonder |
| *Custom Array* |
| ➥ *0:*  => Dungeon Attempted: > 1 |
| **Perfect Progress Score** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => If you get 100% Progress by passing them rooms you'll awaken the boss... and you KNOW he finna have that loot on 'im! QUEST:Defeat Snakenhotep who will come out of hiding if you get 100% Progress. |
| ➥ *NextIndex:*  => 7 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 6 |
| *Rewards* |
| ➥ *0:*  => 3x [Dungeon Loot Dice](/wiki/Dungeon_Loot_Dice "Dungeon Loot Dice") |
| ➥ *1:*  => 25x [Dungeon Credits](/wiki/Dungeon_Credits "Dungeon Credits") |
| ➥ *Difficulty:*  => 1 |
| ➥ *Name:*  => Perfect Progress Score |
| *Custom Array* |
| ➥ *0:*  => Defeat Snakenhotep: > 1 |

| Toadstall |
| --- |
| **Creating A Party!** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => First create a party! Open your inventory and press the red button up top! Then to invite someone else double click on them and press the red party button in the popup! Badabing it's party time!   QUEST:Do as the toad says. |
| ➥ *NextIndex:*  => 6 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 1 |
| ➥ *NoSpaceIndex:*  => 5 |
| *Rewards* |
| ➥ *0:*  => 10x [Dungeon Credits](/wiki/Dungeon_Credits "Dungeon Credits") |
| ➥ *Difficulty:*  => 1 |
| ➥ *Name:*  => Creating a Party! |
| *Custom Array* |
| ➥ *0:*  => Create a Party: > 1 |
| ➥ *1:*  => Invite someone: > 1 |
| **Bigger Party Better Party!** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Why don't you invite a few more people to your party? Or join someone elses party!   QUEST:Be in a party of 3. You can request to join someone elses party by doing what you do to invite while not being in a party yourself! |
| ➥ *NextIndex:*  => 9 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 8 |
| *Rewards* |
| ➥ *0:*  => 2x [Dungeon Loot Dice](/wiki/Dungeon_Loot_Dice "Dungeon Loot Dice") |
| ➥ *1:*  => 15x [Dungeon Credits](/wiki/Dungeon_Credits "Dungeon Credits") |
| ➥ *Difficulty:*  => 1 |
| ➥ *Name:*  => Bigger Party Better Party! |
| *Custom Array* |
| ➥ *0:*  => Be in Party of 3: > 1 |
| **Bother The Frogger!** |
| ➥ *Type:*  => QuestType.Custom |
| ➥ *DialogueText:*  => Ignore the trespassing signs the frog that lives there is just cranky... but a nice soup meal will cheer him up!   QUEST:Go 'serve' Grandfrogger some Soup... |
| ➥ *NextIndex:*  => 12 |
| ➥ *ConsumeItems:*  => False |
| ➥ *InventorySpacesNeeded:*  => 2 |
| ➥ *NoSpaceIndex:*  => 11 |
| *Rewards* |
| ➥ *0:*  => 2x [Dungeon Loot Dice](/wiki/Dungeon_Loot_Dice "Dungeon Loot Dice") |
| ➥ *1:*  => 20x [Dungeon Credits](/wiki/Dungeon_Credits "Dungeon Credits") |
| ➥ *Difficulty:*  => 1 |
| ➥ *Name:*  => Bother the Frogger! |
| *Custom Array* |
| ➥ *0:*  => Defeat Grandfrogger: > 1 |