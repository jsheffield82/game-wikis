---
title: "Game Mechanics Combat"
source: "https://idleon.wiki/wiki/Game_Mechanics_Combat"
retrieved: "2026-07-27"
---

## Contents

* [1 Combat Mechanics](#Combat_Mechanics)
  + [1.1 Accuracy](#Accuracy)
  + [1.2 Damage](#Damage)
  + [1.3 Health](#Health)
  + [1.4 Mana](#Mana)
  + [1.5 Defence](#Defence)
  + [1.6 DropRate](#DropRate)
  + [1.7 Survivability](#Survivability)
  + [1.8 Mastery](#Mastery)
  + [1.9 Class Exp - Experience multiplier](#Class_Exp_-_Experience_multiplier)

## Combat Mechanics

### Accuracy

Accuracy is the stat that affects how often you hit your enemy. Accuracy is determined by many things, but your secondary stat is one of the most determining factor. Warriors have Wisdom as their secondary, Archers have Strength, and Mages have Agility. Equips also can raise your accuracy via misc stats or just some of your stats. You can see your Accuracy by going in your inventory and looking at the stats page on the left. The number can be translated to a percentage by looking in Menu -> Afk Info when you are in an area with enemies and not skilling. On the top, it will say what you are doing, and what you are doing it to (Choppin Oak Logs, Mining Copper Ore, Fighting Frogs, etc). On the bottom there is a grey bar with a green bar in it under "Accuracy Rating". Every enemy has a number that your accuracy needs to exceed in order to be able to hit, and a number that when your accuracy reaches means you can hit all the time. The green words right above the bar will tell you your percentage; for example, if you are fighting Frogs and have 2 out of the 3 accuracy for 100%, you will hit 50% of the time.

Hit Chance (%) = 142.5 \* YourAcc ÷ AccReq - 42.5. Where "AccReq" is accuracy for 100% chance.

Note: You need at least 5% hit chance to hit, anything lower will equal 0%.

**How to increase your accuracy:**

* Secondary Stat
* Cards: [Wood Mushroom Card](/wiki/Wood_Mushroom_Card "Wood Mushroom Card") *(5/10/15/20/25/30%)*, [Sand Castle Card](/wiki/Sand_Castle_Card "Sand Castle Card") *(4/8/12/16/20/24%)*, [Copper Ore Card](/wiki/Copper_Ore_Card "Copper Ore Card") *(4/8/12/16/20/24)*, [Veiny Logs Card](/wiki/Veiny_Logs_Card "Veiny Logs Card") *(3/6/9/12/15/18%)*, [Neyeptune Card](/wiki/Neyeptune_Card "Neyeptune Card") *(5/10/15/20/25/30%)*
* Stamps: [Target Stamp](/wiki/Target_Stamp "Target Stamp") *(+1 per level)*, [Bullseye Stamp](/wiki/Bullseye_Stamp "Bullseye Stamp") *(+2 per level)*, [Tripleshot Stamp](/wiki/Tripleshot_Stamp "Tripleshot Stamp") *(+3 per level)*
* Statues: [Bullseye Statue](/wiki/Bullseye_Statue "Bullseye Statue") *(+0,8% per level)*
* Golden Food: [Butter Bar](/wiki/Butter_Bar "Butter Bar") *(+1.03 per item)*
* [Star Signs](/wiki/Star_Signs "Star Signs"): Robinhood *(+4%),* Centaurii *(+10%)*
* [Alchemy](/wiki/Alchemy/Quicc_Cauldron "Alchemy/Quicc Cauldron"): Shaquracy *(your secondary stat gives +x% more Accuracy than normal)*
* [Alchemy](/wiki/Alchemy#Vials "Alchemy"): Vial Fly in my Drink *(+3 per level)*
* [Post-Office](/wiki/Post_Office "Post Office"): Box of Unwanted Stat *(+0,25 per box)*
* [Extendo Rangeo](/wiki/Bowman#Extendo_Rangeo "Bowman") Bowman Talent *(+25%)* and [Balanced Spirit](/wiki/Squire#Balanced_Spirit "Squire") Squire Talent *(+16,67%)*

### Damage

Damage is how much health a monster loses when you manage to hit them. This is affected by your main stat (Warriors have Strength, Archers have Agility, and Mages have Wisdom) or the Weapon Power from your equipped weapon. Again, you can see your damage in your inventory on the stats page. You may notice that there is two numbers; the first is your minimum damage and the second your max. When you hit, you deal a random number between those two (inclusive). Once the enemy is at or below 0 health, they die leaving you their treasure.

Damage\_% sources are separately multiplicated factors.

> Example: The Archer has the Talent "Veins of the Infernal" (lvl 60) which gives 25% extra damage at 10 Smithing Levels. From Tab1 he can skill also "Gilded Sword" (lvl 50). So his XX Damage would be increased by: XX\*(1,25)\*(1,50) = XX \* 1,875 and **NOT** ~~XX \* 1,75~~

*Weapon Power has the most effect to your Damage!*

**Max Dmg = [(1/9)\*(WP^2)+Flat\_Dmg\_bonus]\*Damage\_%**

Min Dmg = Mastery \* Max Dmg

**Mastery**

* Base Value *(35%)*
* Critical hit *(35%)*
* [Mastery Up](/wiki/Squire#Mastery_Up "Squire") Squire Talent *(+12%)*
* Chest: [Efaunt Ribcage](/wiki/Efaunt_Ribcage "Efaunt Ribcage") *(+4%)*
* Cards: [Sand Giant Card](/wiki/Sand_Giant_Card "Sand Giant Card") *(2/4/6/8/10/12%)*
* [Alchemy](/wiki/Alchemy#Quicc_Cauldron "Alchemy"): Lil Big Damage (boosted by Archer or Bust for Archer) *(1,82% Mastery at lvl 10)*

**Weapon Power [WP] (global - Account wide)**

* Weaponpower Base Value *(5)*
* [Alchemy](/wiki/Alchemy#Vials "Alchemy"): Vial Tail Time *(+0,5 per level)*

* Family Bonus: [Barbarian](/wiki/Barbarian "Barbarian") *(10,8 at level 105)*

* [Beginner Best Class](/wiki/Special_Talents#Beginner_Best_Class "Special Talents") Special Talent *(+1 per 10 levels of your highest Journeyman (Special Talent must be leveled with every character))*
* [Guilds Bonuses](/wiki/Guilds#Guild_Bonuses "Guilds"): Power of Pow *(5 at level 50)*
* Cards: [Pincermin Card](/wiki/Pincermin_Card "Pincermin Card") *(1/2/3/4/5/6)*
* Cards: [Dedotated Ram Card](/wiki/Dedotated_Ram_Card "Dedotated Ram Card") *(2/4/6/8/10/12)*
* Cards: [Choccie Card](/wiki/Choccie_Card "Choccie Card") *(2.5/5/7.5/10/12.5/15)*

**Weapon Power [WP] (local - Character specific):**

* [Weapon](/wiki/Weapons "Weapons")
* Weapon Upgrade Stones ([Upgrades](/wiki/Upgrades "Upgrades"))
* Pendant: [Sleek Shank](/wiki/Sleek_Shank "Sleek Shank") (1WP) or [Strung Bludgeon](/wiki/Strung_Bludgeon "Strung Bludgeon") (4WP) or [Chaotic Amarok Pendant](/wiki/Chaotic_Amarok_Pendant "Chaotic Amarok Pendant") (WP 2)
* Ring: [Death Wish](/wiki/Death_Wish "Death Wish") (4WP) or [Efaunt Trunculus](/wiki/Efaunt_Trunculus "Efaunt Trunculus") (3WP)
* Helmet: [Efaunt Helmet](/wiki/Efaunt_Helmet "Efaunt Helmet") (1WP)
* Chestplate: [MCR Tshirt](/wiki/MCR_Tshirt "MCR Tshirt") (2WP)
* Armor Upgrade Stone: [Armor Upgrade Stone C](/wiki/Armor_Upgrade_Stone_C "Armor Upgrade Stone C") +1WP (60% success, Source: Guild Giftbox, Meel, Biggie Hours, **Best Source:** **[King Doot](/wiki/King_Doot "King Doot")**)
* Premium Chat Ring (1WP)
* Trophy: [Dice Dynamo](/wiki/Dice_Dynamo "Dice Dynamo") (1WP)
* Trophy: [Blunder Hero](/wiki/Blunder_Hero "Blunder Hero") (2WP)
* Trophy: [King of Food](/wiki/King_of_Food "King of Food") (3WP)
* Trophy: [Trailblazer](/wiki/Trailblazer "Trailblazer") (4WP)
* [Star Sign](/wiki/Star_Signs "Star Signs"): Ned Kelly (2 WP)
* Sharpened Axe [Talent](/wiki/Beginner "Beginner") (up to 25WP)
* Weaponpower Increasing Talents like Carry a Big Stick (+100%), High Polimere Limbs (+100%) or Power Overwhelming (+120%)

*Exception: Sharpened Axe is not affected by the Weaponpower Increasing Talents*

**Damage\_% (Account-wide):**

* [Tomahawk Stamp](/wiki/Tomahawk_Stamp "Tomahawk Stamp")
* [Battleaxe Stamp](/wiki/Battleaxe_Stamp "Battleaxe Stamp")
* [Polearm Stamp](/wiki/Polearm_Stamp "Polearm Stamp")
* [Steve Sword Stamp](/wiki/Steve_Sword "Steve Sword")
* Card [Bloodbone Card](/wiki/Bloodbone_Card "Bloodbone Card") *(3/6/9/12/15/18)*
* Card [Dr Defecaus Card](/wiki/Dr_Defecaus_Card "Dr Defecaus Card") *(5/10/15/20/25/30)*
* Card [Snowman Card](/wiki/Snowman_Card "Snowman Card") *(3/6/9/12/15/18)*
* Cardset Bonus Boss Cards
* Alchemy bubble Brittley Spears
* Alchemy Bow Jack
* Alchemy Matty Stafford

**Damage\_% (Character specific)**

* Talents: A lot of different ones, see the [Talents](/wiki/Classes "Classes") of your corresponding class
* [Star Signs](/wiki/Star_Signs "Star Signs"): The Buff Guy +1%
* Star Signs: Fatty Doodoo +2%
* Golden Kebab
* {Damage\_% from Damage Stat (Warrior=Str, Archer=Agi, Mage=Wis): [1 + (stat^0.7)/100 ]} {Still in testing, should be correct, but I still get false result with the Dmg Stat Percentage influence }

**Flat Damage bonus (Account-wide):**

* [Sword Stamp](/wiki/Sword_Stamp "Sword Stamp")
* [Longsword Stamp](/wiki/Longsword_Stamp "Longsword Stamp")
* [Scimitar Stamp](/wiki/Scimitar_Stamp "Scimitar Stamp")
* [Post Office](/wiki/Post_Office "Post Office") Civil War Memory Box
* Bored Beans Card (7/14/21/28/35/42 dmg)
* Alchemy HP Bubble (Big Meaty Claws)
* Speed Bubble (Quick Slap)
* MP Bubble (Name I Guess)

**Flat Damage bonus (Character specific):**

* [Power Statue](/wiki/Power_Statue "Power Statue")
* Gold Sandwich
* [Bronze Obol of Puny Damage](/wiki/Bronze_Obol_of_Puny_Damage "Bronze Obol of Puny Damage") (5dmg)
* [Silver Obol of Little Damage](/wiki/Silver_Obol_of_Little_Damage "Silver Obol of Little Damage") (20dmg)
* Damage Stat (Warrior=Str, Archer=Agi, Mage=Wis)
* Equipment: Cowbo Galloneer (25dmg)

Values should be correct and everything should be covered. TBD: Formatting/Layout and quicklinks.

*Game Version 1.14 - Credits Xores#1684 and Sonnenlicht (if anything is wrong/outdated/incomplete message Sonnenlicht on Discord)*

### Health

Health is how much damage you can take from enemies, before falling flat on your face and needing to respawn. You can Insta Res once a day, or you can respawn at town for free. Health is always handled by your Strength stat no matter your class. You take damage from monsters depending on your Defence and the monsters attack. You can heal by equipping Food, some foods heal more than others but all have a 30 second cooldown.

**How to increase your HP:**

* STR Stat
* STR Cards ([Wode Board Card](/wiki/Wode_Board_Card "Wode Board Card") and [Tyson Card](/wiki/Tyson_Card "Tyson Card"))
* HP/HP% Cards ([Green Mushroom Card](/wiki/Green_Mushroom_Card "Green Mushroom Card"), [Glublin Card](/wiki/Glublin_Card "Glublin Card") and [Loveulyte Card](/wiki/Loveulyte_Card "Loveulyte Card"))
* [Heart Stamp](/wiki/Heart_Stamp "Heart Stamp")
* [Vitality Stamp](/wiki/Vitality_Stamp "Vitality Stamp")
* [Golden Jam](/wiki/Golden_Jam "Golden Jam") (only use those, if you have enough food equipped)
* [Health Statue](/wiki/Health_Statue "Health Statue") (drop from Glublins, Wooden Boards, Gigafrogs, Poops, Rats, Walking Sticks, Nuttos and Wood Mushrooms)
* [Health Booster](/wiki/Beginner#Health_Booster "Beginner") Beginner Talent
* [Health Overdrive](/wiki/Warrior#Health_Overdrive "Warrior") Warrior Talent
* [Hema Overdrive](/wiki/Archer#Hema_Overdrive "Archer") Archer Talent
* [Strength in Numbers](/wiki/Warrior#Strength_In_Numbers "Warrior") Warrior Talent

40 Def is enough to tank W1 excluding sewer. 180 Def is enough for W2 and sewer. W3 is much harder at 2000 Def.

*Game Version 1.14 - Credits Skorme (if anything is wrong/outdated/incomplete message Sonnenlicht on Discord)*

### Mana

Mana is used for activating abilities; you know, those things you put on that little bar at the bottom of the screen. It regens passively over time at a rate of 1 for every 100 maximum Mana you have. Mana and the rate it regens at is affected by Wisdom, various talents, potions and other shenanigans. Running out of Mana is no big deal, but you will get yelled at if you don't have enough and you try doing something you need more Mana for.

### Defence

Defence determines how much damage you take from enemies. You can check your defence in the stats page and on individual pieces of equipment. When you have more than a monster's attack, you just wont receive damage from that monster. The less you have compared to that attack, the more damage you take.

**All flat-Def Sources:**

* Talent
  + Squire Talent "Bricky Skin" (+*min(floor(level/3),1)*)
* Equips
  + Armor including [rings](/wiki/Rings "Rings") and [pendants](/wiki/Pendants "Pendants")
  + Upgrade Stones
    - Armor: [Easter stone](/wiki/Easter_Armor_Stone "Easter Armor Stone"): +*1*, [stone I](/wiki/Armor_Upgrade_Stone_I "Armor Upgrade Stone I")/[stone II](/wiki/Armor_Upgrade_Stone_II "Armor Upgrade Stone II"): *+2*, [stone III](/wiki/Armor_Upgrade_Stone_III "Armor Upgrade Stone III")/[Summer stone](/wiki/Summer_Armor_Stone "Summer Armor Stone"): *+3*, [stone B](/wiki/Armor_Upgrade_Stone_B "Armor Upgrade Stone B"): *+5*)
    - Other: [Easter Weapon Stone](/wiki/Easter_Weapon_Stone "Easter Weapon Stone"): +*1*, [Summer Weapon Stone](/wiki/Summer_Weapon_Stone "Summer Weapon Stone")/[Summer Tool Stone](/wiki/Summer_Tool_Upgrade_Stone "Summer Tool Upgrade Stone"): +*3*)
  + [Keychains](/wiki/Keychains "Keychains") (+*1/3/10* for each tier and +*1/2/5* on T1 misc)
  + [Trophies](/wiki/Trophies "Trophies")
* [Cards](/wiki/Cards "Cards"):
  + [Oak Logs Card](/wiki/Oak_Logs_Card "Oak Logs Card") (+*3/6/9/12/15/18*)
  + [Plasti Doug Card](/wiki/Plasti_Doug_Card "Plasti Doug Card") (+*2/4/6/8/10/12*)
* [Stamps](/wiki/Stamps "Stamps"):
  + [Shield Stamp](/wiki/Shield_Stamp "Shield Stamp") (*+1 per level)*
  + [Buckler Stamp](/wiki/Buckler_Stamp "Buckler Stamp") (*+1 per level)*
* [Statues](/wiki/Statues "Statues"):
  + [Thicc Skin Statue](/wiki/Thicc_Skin_Statue "Thicc Skin Statue") (from [Sprout](/wiki/Sprout "Sprout") Quests (one time per character) or chopping [Palm Tree](/wiki/Choppin "Choppin"))
* [Alchemy](/wiki/Alchemy "Alchemy"):
  + FMJ bubble (+*1 per class level* up to +(*bubble-lvl/2)*, gives +%-Def as well, affected by "warriors rule" bubble)
* [Arcade](/wiki/Arcade "Arcade")'s gold ball shop (up to *+20* at level 100)
* [Post Office](/wiki/Post_Office "Post Office"):
  + Utility Box (+*0.3 per level* starting from level 26, up to *+112.5* at level 400)
* [Obols](/wiki/Obols "Obols"):
  + Defence Obols (+*1/3/6/15/25* for with different rarity)
  + POP Obols (+*1/2/3/4/5)*
  + [Amarok's Obol](/wiki/Granite_Obol_of_Amarok%27s_Stare "Granite Obol of Amarok's Stare") (+*5*)
  + [Chizoar's Obol](/wiki/Frozen_Obol_of_Chizoar%27s_Rage "Frozen Obol of Chizoar's Rage") (+*2*)

**All %-Def Sources:**

* Talents:
  + Tab 1 Talent "Bucklered Up"
  + Squire Talent "Balanced Spirit" (also +%-Accuracy but -%-Dmg)
* Equips (Misc stat):
  + Armor (e.g. on [Amarok Shoes](/wiki/Amarok_Paws "Amarok Paws"), [Gold Helmet](/wiki/Gold_Helmet "Gold Helmet") or [Rune legs](/wiki/Trimmed_Rune_Platelegs "Trimmed Rune Platelegs"))
  + [Keychain](/wiki/Keychains "Keychains") (+*1/2/4%* on T2, *+3/5/8%* on T3)
* [Cards](/wiki/Cards "Cards"):
  + [Forest Soul Card](/wiki/Forest_Soul_Card "Forest Soul Card") (+*3/6/9/12/15/18%* def on equipment, keychains and obols also counted as equipment)
  + [Heepie Card](/wiki/Sheepie_Card "Sheepie Card") (+*3/6/9/12/15/18% def on equipment*)
  + [Valentslime card](/wiki/Valentslime_Card "Valentslime Card") (+*3/6/9/12/15/18% def on equipment*)
  + [Golden Giftmas Box Card](/wiki/Golden_Giftmas_Box_Card "Golden Giftmas Box Card") (+*3/6/9/12/15/18% def on equipment*)
  + Frostbite Tundra card set bonuses (+*5/10/15/20%*, gives accuracy as well)
* [Food](/wiki/Food "Food"):
  + [Golden Meat Pie](/wiki/Golden_Meat_Pie "Golden Meat Pie")
* [Stamp](/wiki/Stamps "Stamps")
  + Bribe - Firewalled Defence (+2%)
* [Dungeon](/wiki/Dungeons "Dungeons")'s flurbo shop (up to +*50%* at level 100*)*
* [Star Signs](/wiki/Star_Signs "Star Signs")
  + Chronus-8 Fatty Doodoo (+*5%,* also *-3%* Movement Speed*,+2%* Total Damage*)*
  + Chronus-10 Ned Kelly (+*6%,* also *+2* WP*)*
  + Hydron-3 Murmollio (+*10%*)
* [Alchemy](/wiki/Alchemy "Alchemy"):
  + FMJ bubble (+(*bubble-level/2)%*, also +flat-Def, affected by "warriors rule" bubble)
* [Obols](/wiki/Obols "Obols"):
  + [Amarok's Obol](/wiki/Granite_Obol_of_Amarok%27s_Stare "Granite Obol of Amarok's Stare") (+*4%*)
* [Construction](/wiki/Construction "Construction"):
  + Isaccian Shrine (*+(9+3\*(shrine-lvl))%* without [Chaotic Chizoar Card](/wiki/Chaotic_Chizoar_Card "Chaotic Chizoar Card"). Shrine act as independent multiplier)

**General Survival:**

Instead of increasing your defences you can equip food to stay alive or have high max HP, do kills and heal through Hemoglobin Special Talent from the Merit Shop.

*Game Version 1.14 - Credits Skorme (if anything is wrong/outdated/incomplete message Sonnenlicht on Discord)*

### DropRate

**Loot**

When you kill an enemy, it may drop an item. If you have the card for the enemy, you can see their loot tables. The way they work is when you kill it, it rolls for every item on the main table. If it rolls a 1 on any of those, it drops that item. If it rolls a 1 on "Rare Drop", it then rolls for every item on the rare drop table. Then if it rolls a "Mega Rare Drop" It rolls for the items in that table. If it rolls a rare, but fails all the items, it just wont drop anything from the table. It rolls by a random number between 1 and the number it lists.

> Example 1: Spore Cap from Green Spores is a 1 in 5, so it rolls a random number between 1 and 5 inclusive.

Most loot actually has a use, so be careful selling. Every monster has a special drop that only they can drop, so watch out for those. Coins may also drop. Having 100 Bronze coins in your inventory is automatically converted into 1 Silver coin. And when you reach 100 Silver coins they turn into 1 Gold coin automatically. You can still buy something that costs silver if you have some gold, even if you have no silver.

**How drop rarity/chance works!**

Drop Rarity/Rate & Drop chance will all add up to %Total drop chance. As they all work the same way! Lava just named them differently because it's lava. So that being said, do not mistaken any of the names to act differently, they all work the same way, Just different names, for different places.

Drop Chance + Drop Rarity + Drop Rate = **Total Drop Chance!**

The Total Drop Chance increases the chance to roll the rare drop table.

Even when the items within the (mega-)rare drop table aren't getting boosted themselves, you still have a higher chance to get them, because you roll their drop tables more often.

> Example 2: Influence of a increased Droprate (if you want to follow this example, just look at the Green Mushroom Card)
> Lets say you want the bronze obol from the Green Mushroom it has a chance of 1 to 1235 to occur in the rare drop table of the mushrooms. The rare drop rolls 1 in 334. So you have a chance of getting an bronze obol 1 in 412490 (412490 = 334\*1235). Now you increase your Chance of getting an obol by 15% this means you will have a chance of 1,15 in 412490 to get a bronze obol or in other words you increased your chance of gettin one  from 0,000242%  with 15% increase to 0,000279%

**Bonuses to increase your Droprate**

* Alchemy Perk: Droppin Loads Perk from yellow cauldron (+10.8%DR - Lv10)
* Post office: Box of Drop - Yellow box +13%DR/+11.3LUK (at Lv70)
* Obols: Obol of POP +LUK+1/DEF+1/+2%DR
* Obles: Silver Double Sixes LUK+3/+10%DR
* Guild: Bonus "Gold Charm" +11%DR - Lv19/50
* Star Sign: Pirate Booty Nr6 +5%DR
* Trophies: Lucky Lad +7LUK/+7%DR
* Trophies: Ultra Unboxer +3All stat/+3%DR
* Card: Crystal Carrot +5%/10%/15%/20%/25%/30%DR
* Card: Mimic +2%/4%/6%/8%/10%/12%DR
* Card: King Doot +6%/12%/18%/24%/30%/36%DR
* Card: EventGiftmas Blobulyte +3%/6%/9%/12%/15%/18%DR
* Stats: Luck stats from gear/talents/etc will boosts your drop rate. Too much stuff that gives you +LUK, that i wont list them all (One good source: "Quest Chungus" Star talent book < +1LUK each quest competed). The Luck Stat give diminishing returns to EXP and DR. (Level 100 -> 0,11 | Level 200 -> 0,15 | Level 300 -> 0,18 | Level 400 ->0,20)
* Talent: "Robbing Hood" talent from archer +20%DR - Lv65
* Journeyman: "Rares Everywhere!" only class that can give you **%chance of getting Rare drops!**
* Journeyman: "Curse of MR Looty Booty" Tab2 talent < +%DR but -x% Total Damage

*Game Version 1.14 - Credits Aisek, Skorme and Sonnenlicht (if anything is wrong/outdated/incomplete message Sonnenlicht on Discord)*

### Survivability

This only matters when you go Offline to get Afk Gains. It's the combined number of your Defence, Foods, and Health, and represents how fast you die when Afk. The lower your Survivability, the less gains you get, so you want to make sure you're ready to grind there before you leave for 6 hours. If you have enough Defence that you don't take damage, your Survivability will always be 100%, and it will be harder to change the number the more health you have.

### Mastery

Mastery determines your minimum damage, base mastery is 35% and it caps at 80%. You can have more mastery through [Alchemy](/wiki/Alchemy "Alchemy"), [cards](/wiki/Cards "Cards"), [talents](/wiki/Classes "Classes") and [Armor](/wiki/Armor "Armor").

The calculation is as follows:

**minDmg** = mastery \* maxDmg

You'll have 35 minimum damage if your max damage is 100 and your mastery is 35%.

### Class Exp - Experience multiplier

When you fight and earn Exp, these EXP (Experience Points) go to your level progression. The Class EXP factor found at the bottom of the Inventory Stat page is multiplied with the Base value of the killed monster. There are various ways to increase this multiplier:

Some Exp multiplier are not integrated into this shown stat, but increase the EXP Gain anyways ( to be precise all the active exp bonuses are not shown in this number)

**Afk-EXP**

* Luck Stat - (Level 100 -> 0,11 | Level 200 -> 0,15 | Level 300 -> 0,18 | Level 400 ->0,20)
* Post office utility Box: At level 200 -> 10,7% | At level 400 ->18,5%
* Star Talent: Just EXP (+3,33% at lvl 25| +5% at 50 |+6% at 75| +6,67% at 100)
* EXP Book Statue - +0,1% exp per Lvl (increased by the Stupendous Statues Talent for Shaman only)
* Card: Crystal Crabal: (2/4/6/8/10/10% exp)
* Card: Efaunt (5/10/15/20/25/30% exp)
* Cardset: Blunder Hills if Below Level 50 (8/16/24/32/40/48% exp)
* Cardset: Bosses: (6/12/18/24/30/36% exp)
* Alchemy: Grind Time Bubble (+58% at lvl 161 | +68% at lvl 193)
* Alchemy: Mimic Tooth Vial (+1% per lvl)
* Trophys: Club Member +3%
* Trophys: Trailbalzer +20%
* Trophys: OG Gamer +2%
* Armor: Helmet Event Helmets
* Armor: Grandma Hat 7%
* Armor: Party Hat 5%
* Premium Hats: with +10% and +11%
* Merit Shop: +48% exp for your lowest character

**Active-EXP**

* All AFK-EXP - Boni
* Family bonus: Bowmen +15,9% active exp at level 101
* Card: Fly (4/8/12/16/20/24% exp)
* Card: Moonmoon (8/16/24/32/40/48% exp)
* Card: Ghost (3/6/9/12/15/18% exp)

*Game Version 1.14 - Credits Bandit Bob and Sonnenlicht (if anything is wrong/outdated/incomplete message Sonnenlicht on Discord)*