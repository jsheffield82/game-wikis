---
title: "Game Mechanics"
source: "https://idleon.wiki/wiki/Game_Mechanics"
retrieved: "2026-07-27"
---

## Contents

* [1 Stats](#Stats)
  + [1.1 Main Stats](#Main_Stats)
  + [1.2 Secondary Stats](#Secondary_Stats)
  + [1.3 Skill Stats](#Skill_Stats)
* [2 Combat Mechanics](#Combat_Mechanics)
  + [2.1 Accuracy](#Accuracy)
  + [2.2 Damage](#Damage)
  + [2.3 Health](#Health)
  + [2.4 Mana](#Mana)
  + [2.5 Defence](#Defence)
  + [2.6 Survivability](#Survivability)
  + [2.7 Class Exp - Experience Multiplier](#Class_Exp_-_Experience_Multiplier)
  + [2.8 Multikill](#Multikill)
* [3 Loot](#Loot)
  + [3.1 Drop Rarity](#Drop_Rarity)
  + [3.2 Loot and Multikill](#Loot_and_Multikill)
* [4 AFK Mechanics](#AFK_Mechanics)
  + [4.1 Fighting AFK gains](#Fighting_AFK_gains)
  + [4.2 Kill Caps](#Kill_Caps)
  + [4.3 Food Consumption](#Food_Consumption)
  + [4.4 Active Alchemy XP/Hr](#Active_Alchemy_XP/Hr)
* [5 Steam/Web Specific](#Steam/Web_Specific)
  + [5.1 Hotkeys](#Hotkeys)

## Stats

*For a more detailed overview of Stats and their functions, please visit the [Stats](/wiki/Game_Mechanics_Stats "Game Mechanics Stats") page.*

### Main Stats

The game features 4 primary stats that affect the characters

* **Strength** - damage stat for warriors, accuracy stat for archers. Increases max health and crit damage
* **Agility** - damage stat for archers, accuracy stat for mages. Increases movement speed and crit chance
* **Wisdom** - damage stat for mages, accuracy stat for warriors. Increases max mana and boss damage
* **Luck** - damage and accuracy stat for beginners. Increases drop rate and Class EXP gain

### Secondary Stats

Alongside the above main stats, the game features many other stats that affect the game in various ways.

* Health Points
* Mana Points
* Damage
* Accuracy
* Mastery
* Defence
* Critical Chance
* Critical Damage
* Movement Speed
* Drop Rate
* Class EXP Multiplier
* AFK Gains

### Skill Stats

*For a more detailed overview of Skilling and its functions, please visit the [Skilling](/index.php?title=Game_Mechanics_Skilling&action=edit&redlink=1 "Game Mechanics Skilling (page does not exist)") page.*

There are also stats that relate only to skills

* Mining Efficiency
* Choppin Efficiency
* Smithing Production Speed
* Fishing Efficiency
* Catching Efficiency
* Alchemy Brew Speed
* Trapping Efficiency
* Worship Efficiency
* Construction Build Speed
* Prowess
* Skill EXP Multiplier
* Skill AFK Gains

## Combat Mechanics

*For a more detailed overview of Combat Mechanics and their function, please visit the [Combat Mechanics](/wiki/Game_Mechanics_Combat "Game Mechanics Combat") page.*

### Accuracy

Accuracy is the stat that affects how often the character hits the enemy. Accuracy is determined by many things, but the characters secondary stat is one of the most determining factor. Warriors have Wisdom as their secondary, Archers have Strength, and Mages have Agility.

Hit Chance (%) = 142.5 \* YourAcc ÷ AccReq - 42.5. Where "AccReq" is accuracy for 100% chance.

Note: the character needs at least 5% hit chance to hit, anything lower will equal 0%.

### Damage

Damage is how much health a monster loses when successfully hit. This is affected by the characters main stat (Warriors have Strength, Archers have Agility, and Mages have Wisdom) or the Weapon Power from the characters equipped weapon. The characters damage is listed in the player info in Items. There are two numbers after Damage; the first is the characters minimum damage and the second is the characters max damage. When a character hits a mob, the damage dealt is a random number between those two (inclusive). Once the enemy is at or below 0 health, they die and drop their treasure.

### Health

Health is how much damage the character can take from enemies, before the character falls flat on their face and needs to respawn. Insta Res is once a day, Town Respawn is free. Health is always handled by the characters Strength stat no matter their class. Defence is what reduces the damage taken from a monsters attack. Characters can heal by equipping Food; some foods heal more than others.

### Mana

Mana is used for activating abilities. It regens passively over time at a rate of 1% per second. Mana and the rate it regens at is affected by various talents, potions and other shenanigans. Max mana is affected by Wisdom and mana boosting talents. Running out of Mana is no big deal, but the character will get yelled at if they don't have enough and try doing something Mana is needed for.

### Defence

Defence determines how much damage the character takes from enemies. The characters total defence is in the stats page (listed in Items or Talents, click Player Stats) Equipment also shows the Defense. The easiest ways to see if the character will take no damage is to check the [Bestiary](/wiki/Bestiary "Bestiary")  
For example: To take zero damage from a [GigaFrog](/wiki/Gigafrog "Gigafrog"), the character needs a defense of 35 or more.  
On the AFK Info screen, when you are on that map, it will show NO DMG REQ: (number) and a little shield with DEF under it. If there is no NO DMG REQ listed there then the character has **way** more defence than what's needed.

Damage Taken = floor(0.6 + (Attack - 2.5 \* Defense ^ 0.8) / (1 + Defense ^ 2.5 / Attack / 100)), where Attack is the monster's base hit (the number on the card), and Defence is the characters defence. The "floor" function means to round down. Bricky Skin and No Pain No Gain change this, so adjust accordingly.

### Survivability

This is located in the AFK screen. This only matters when the account is AFK. It's the combined number of the characters Defence, Foods, and Health. It represents how fast the character dies when Afk. The lower the Survivability, the less gains the character gets. This means the character should be equipped with the weapons and armor needed as well as the cards that are best for AFK. If the character has enough Defence that they don't take damage, the Survivability will always be 100%, and it will be harder to change the number the more health the character has. Though more health can also help the character have more survivability with certain talents.

### Class Exp - Experience Multiplier

When fighting and earning Exp, it goes to the characters level progression. The Class EXP factor found at the bottom of the Inventory Stat page is multiplied with the Base value of the killed monster. There are various ways to increase this multiplier:

Some Exp multiplier are not integrated into this shown stat, but increase the EXP Gain anyways (to be precise all the active exp bonuses are not shown in this number)

### Multikill

Characters that have unlocked the [Death Note](/wiki/Death_Note "Death Note"), have 100% accuracy against an monster type, and whose damage exceeds twice the health of a monster will start multikilling them. Multikills grant additional mob materials and will count as additional kills. The more damage the character inflicts, the higher the Multikill Tier becomes - with each new tier requiring twice the damage from the previous tier. The current multikill tier will be displayed by the purple bar in the AFK Info. Multikill tiers will not affect special Monster drops.

## Loot

*For a more detailed overview of Loot and its methodology, please visit the [Looting](/wiki/Game_Mechanics_Looting "Game Mechanics Looting") page.*

When a monster is killed, it has a chance to drop [coins](/wiki/Coins "Coins"), and any items in its drop table and its [card](/wiki/Cards "Cards"). If you own at least one of the monster's cards, their drop tables are in the Cards screen, with the exact chances rounded up. If it rolls successfully on "Rare Drop", it then rolls for every item on that rare drop table. If it then rolls a "Mega-Rare 😎" it also rolls for the items in that table. If it rolls a Rare Drop, but fails all the item rolls in the table, nothing will drop.

Rare drop tables are different for various groups of monsters - for example [DropTable1](/wiki/DropTable1 "DropTable1") is the rare drop table of World 1 monsters from [Green Mushrooms](/wiki/Green_Mushroom "Green Mushroom") to [Bored Beans](/wiki/Bored_Bean "Bored Bean") and everything in between - this table is also the only way to obtain [![](/images/thumb/9/9b/White_Headband.png/36px-White_Headband.png)](/wiki/White_Headband "White Headband") [White Headband](/wiki/White_Headband "White Headband") and [![](/images/thumb/9/9d/Give_Up_On_Life_Pants.png/36px-Give_Up_On_Life_Pants.png)](/wiki/Give_Up_On_Life_Pants "Give Up On Life Pants") [Give Up On Life Pants](/wiki/Give_Up_On_Life_Pants "Give Up On Life Pants"). Crystal monsters and Bosses are notable for rolling multiple rare drop tables at a high chance. See each monster's page for their precise drop tables.

Mega Rare drop tables are unique to each World and contain extremely rare and valuable items, such as [![](/images/thumb/9/93/Lucky_Lad.png/36px-Lucky_Lad.png)](/wiki/Lucky_Lad "Lucky Lad") [Lucky Lad](/wiki/Lucky_Lad "Lucky Lad") and [![](/images/thumb/d/dc/Silver_Pen.png/36px-Silver_Pen.png)](/wiki/Silver_Pen "Silver Pen") [Silver Pen](/wiki/Silver_Pen "Silver Pen").

Skilling can also drop rare items and resource cards, this table is rolled on each successful skilling action. Rare skilling drops **cannot roll while active** - you can only get resource cards and rare items while AFK skilling.

Items on the ground despawn after **60** minutes. Coins despawn after **20** minutes.
Or when changing area. The game also counts building town upgrades and some other stuff, like opening the gem shop, as changing area, which can despawn quest/achievement rewards!

### Drop Rarity

Drop Rarity/Rate & Drop chance from various sources will all add up to the Drop Rarity multiplier as seen in the Player Info tab. Drop Rarity increases the chance to roll all drops on every loot table, including coins, cards and rare drop tables, with the following exceptions:

* Event items such as [![](/images/thumb/c/c5/Summer_Cooler.png/36px-Summer_Cooler.png)](/wiki/Summer_Cooler "Summer Cooler") [Summer Cooler](/wiki/Summer_Cooler "Summer Cooler").
* Items with fixed drop rates such as gems and time candy, boss keys from bosses and rewards from [Random Events](/wiki/Random_Events "Random Events").

The odds to roll onto Rare Drop and Mega Rare tables themselves are unaffected, to prevent Drop Rarity from counting multiple times for items in these tables.

### Loot and Multikill

Drops can also be increased by certain mechanics that multiply monster kills. This works as follows:

* Kill per Kill (from sources such as [![](/images/thumb/a/ab/GreenBubble19.png/36px-GreenBubble19.png)](/wiki/Alchemy/Quicc_Cauldron#Kill_Per_Kill "Alchemy/Quicc Cauldron") [Kill Per Kill](/wiki/Alchemy/Quicc_Cauldron#Kill_Per_Kill "Alchemy/Quicc Cauldron"), [![Monster Decimator](/images/thumb/5/57/Monster_Decimator.png/36px-Monster_Decimator.png)](/wiki/Barbarian#Monster_Decimator "Monster Decimator") [Monster Decimator](/wiki/Barbarian#Monster_Decimator "Barbarian") and [![Charred Skulls](/images/thumb/6/61/Charred_Skulls.png/36px-Charred_Skulls.png)](/wiki/Blood_Berserker#Charred_Skulls "Charred Skulls") [Charred Skulls](/wiki/Blood_Berserker#Charred_Skulls "Blood Berserker") ) **do not** give drops from extra kills.
* Multikill (from [Death Note](/wiki/Construction#Death_Note-0 "Construction")) only increases drops for **first item in the drop table**, such as[![](/images/thumb/7/7c/Spore_Cap.png/36px-Spore_Cap.png)](/wiki/Spore_Cap "Spore Cap") [Spore Cap](/wiki/Spore_Cap "Spore Cap") from [Green Mushroom](/wiki/Green_Mushroom "Green Mushroom"). It does not affect special drops, such as [![](/images/thumb/f/f0/Bolt_Cutters.png/36px-Bolt_Cutters.png)](/wiki/Bolt_Cutters "Bolt Cutters") [Bolt Cutters](/wiki/Bolt_Cutters "Bolt Cutters") from [Green Mushroom](/wiki/Green_Mushroom "Green Mushroom").
* Journeyman's [![Gimme Gimme](/images/thumb/8/84/Gimme_Gimme.png/36px-Gimme_Gimme.png)](/wiki/Journeyman#Gimme_Gimme "Gimme Gimme") [Gimme Gimme](/wiki/Journeyman#Gimme_Gimme "Journeyman") and Divine Knight's [![Orb Of Remembrance](/images/thumb/5/5b/Orb_Of_Remembrance.png/36px-Orb_Of_Remembrance.png)](/wiki/Divine_Knight#Orb_Of_Remembrance "Orb Of Remembrance") [Orb Of Remembrance](/wiki/Divine_Knight#Orb_Of_Remembrance "Divine Knight") cause a monster to roll its drop table multiple times, effectively multiplying Drop Rarity. These skills only work on active players.

## AFK Mechanics

*For a more detailed overview of AFK Mechanics and its functions, please visit the [AFK](/wiki/Game_Mechanics_AFK "Game Mechanics AFK") page.*

### Fighting AFK gains

Things that affect fighting AFK gains:

* Active attack talents (equipped)
* Damage numbers (min damage) in the character sheet
* Weapon speed
* Movement speed
* Active buffs ([Extendo Rangeo](/wiki/Archer#Extendo_Rangeo "Archer"), [Firmly Grasp It](/wiki/Warrior#Firmly_Grasp_It "Warrior") etc)
* Fighting AFK% bonuses (from cards, alchemy, talents, bribes, PO Fighting box)
* Chance to hit
* Health Food (if not at 100% survivability)/[Hemoglobin](/wiki/Special_Talents#Goblet_Of_Hemoglobin "Special Talents")
* Crit Chance/Crit Dmg
* Spawn Rate [Merits](/wiki/Tasks "Tasks") up to 20%
* Spawn Rate [Star Sign](/wiki/Star_Signs "Star Signs") Grim Reaper 16 with 2%
* Attack moves boost your Afk gains more - [Attacks on Simmer](/wiki/Special_Talents#Attacks_On_Simmer "Special Talents") Special Talent
* Higher bonuses to offline Gains "All for Kill" - Alchemy
* Triggered talents (such as double hit, you're next etc)

Things that do not affect fighting AFK gains:

* Mana
* Cooldown reduction

### Kill Caps

This is the theoretical max amount of enemies a character can kill per hour when AFK, with the spawn rate merit maxed out (20%) and assuming 100% afk gains, based on Cyrns calculations:

Kill Caps

| Img | Monster | Hourly Kills Cap |
| --- | --- | --- |
|  | [Green Mushroom](/wiki/Green_Mushroom "Green Mushroom") | 1862 |
|  | [Frog](/wiki/Frog "Frog") | 3709 |
|  | [Bored Bean](/wiki/Bored_Bean "Bored Bean") | 1932 |
|  | [Slime](/wiki/Slime "Slime") | 2601 |
|  | [Baby Boa](/wiki/Baby_Boa "Baby Boa") | 1654 |
|  | [Carrotman](/wiki/Carrotman "Carrotman") | 1405 |
|  | [Glublin](/wiki/Glublin "Glublin") | 1775 |
|  | [Giga Frog](/wiki/Giga_Frog "Giga Frog") | 1280 |
|  | [Poop](/wiki/Poop "Poop") | 2057 |
|  | [Rat](/wiki/Rat "Rat") | 1837 |
|  | [Walking Stick](/wiki/Walking_Stick "Walking Stick") | 1837 |
|  | [Nutto](/wiki/Nutto "Nutto") | 1837 |
|  | [Sandy Pot](/wiki/Sandy_Pot "Sandy Pot") | 1493 |
|  | [Mimic](/wiki/Mimic "Mimic") | 1493 |
|  | [Crabcake](/wiki/Crabcake "Crabcake") | 1964 |
|  | [Mafioso](/wiki/Mafioso "Mafioso") | 1636 |
|  | [Sand Castle](/wiki/Sand_Castle "Sand Castle") | 1964 |
|  | [Pincermin](/wiki/Pincermin "Pincermin") | 1229 |
|  | [Mashed Potato](/wiki/Mashed_Potato "Mashed Potato") | 1855 |
|  | [Tyson](/wiki/Tyson "Tyson") | 1855 |
|  | [Moonmoon](/wiki/Moonmoon "Moonmoon") | 1636 |
|  | [Sand Giant](/wiki/Sand_Giant "Sand Giant") | 2945 |
|  | [Snelbie](/wiki/Snelbie "Snelbie") | 1418 |

### Food Consumption

Food Consumed per hour (Formula provided by Deerjump):  
**Grasslands:** (dmg per hit \* 300)/min(foodHeal, maxhp)  
**Desert:** (dmg per hit \* 500)/min(foodHeal, maxhp)  
**Tundra:** (dmg per hit \* 600)/min(foodHeal, maxhp)

### Active Alchemy XP/Hr

**Cauldron:** 15 \* brewSpeed \* alchExpMultiplier  
**Liquid:** 30 \* brewSpeed \* alchExpMultiplier

## Steam/Web Specific

### Hotkeys

* Q: Displays the Attack Bar
* R & Control: Attack nearby enemy (if in range)
* 1-6: Activates equipped active abilities
* 7: Switches to next Attack Bar
* 8: Switches to previous Attack Bar
* C: Codex
* I: Inventory
* M: Map
* T: Talents
* Esc: Menu