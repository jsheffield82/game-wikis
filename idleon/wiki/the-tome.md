---
title: "The Tome"
source: "https://idleon.wiki/wiki/The_Tome"
retrieved: "2026-07-27"
---

[![](/images/5/5f/Tome.gif)](/wiki/File:Tome.gif)

The Tome is a World 4 feature located in the [Outer World Town](/wiki/Worlds#Outer_World_Town "Worlds") that tracks many different account-wide metrics which are progressively unlocked by increasing your account level. Progress in those metrics is converted to points (PTS) and, when totaled, creates your Tome score which is compared to all other players that have opened the Tome.

The Tome displays your percentile rank in the form of a % of the top players. For example, if the Tome displays "Top 10%", this means you are in the top 10% of players. For reaching top 50%, 25%, 10%, 5%, 1%, 0.5% and 0.1%, nametags can be claimed from in the Tome window. Those nametags can be claimed repeatedly every 30 days, ~10 hours and you receive all of the nametags including and below your current rank.

Account-wide bonuses that increase based on your Tome score are unlockable through other mechanics such as [vendors](/wiki/Vendors "Vendors"), [Bubbles](/wiki/Bubbles "Bubbles") and the [Coral Reef](/wiki/Coral_Reef "Coral Reef").

## Contents

* [1 Tome Bonuses](#Tome_Bonuses)
* [2 Tome Metrics](#Tome_Metrics)
  + [2.1 Score Calculation Formula](#Score_Calculation_Formula)
* [3 Current Leaderboard % Thresholds](#Current_Leaderboard_%_Thresholds)

## Tome Bonuses

| Bonus | Effect | Source |
| --- | --- | --- |
| Purple Tome Pages | +% DMG | Unlocked by default |
| Blue Tome Pages | +% Skill efficiency for every 100 Tome Completion Points over 4000 | Purchase 2x from the [Outer World Town Shop](/wiki/Vendors#Outer_World_Town "Vendors") and drop at The Tome to unlock |
| Red Tome Pages | +% Drop rarity for every 100 Tome Completion Points over 4000 | Purchase 7x from the [Magma Rivertown Shop](/wiki/Vendors#Magma_Rivertown "Vendors") and drop at The Tome to unlock |
| Golden Tome | x DMG | Purchase from the [Event Shop](/wiki/Events/Shop "Events/Shop") |
| Singed Tome | x Drop rarity | Purchase from the [Event Shop](/wiki/Events/Shop "Events/Shop") |
| **Tome Bubbles** | | |
| Tome Strength | +% STR for every 2000 Tome Completion Points over 5000. So you'd get one stack of this at 7000 pts, two at 9000, etc | Unlock the 28th [Power Cauldron](/wiki/Alchemy/Power_Cauldron "Alchemy/Power Cauldron") bubble |
| Tome Agility | +% AGI for every 2000 Tome Completion Points over 5000. So you'd get one stack of this at 7000 pts, two at 9000, etc | Unlock the 29th [Quicc Cauldron](/wiki/Alchemy/Quicc_Cauldron "Alchemy/Quicc Cauldron") bubble |
| Tome Wisdom | +% WIS for every 2000 Tome Completion Points over 5000. So you'd get one stack of this at 7000 pts, two at 9000, etc | Unlock the 29th [High-IQ Cauldron](/wiki/Alchemy/High-IQ_Cauldron "Alchemy/High-IQ Cauldron") bubble |
| Crop Chapter | +% Crop Evolution chance for every 2000 Tome Completion Points above 5000. | Unlock the 30th [Power Cauldron](/wiki/Alchemy/Power_Cauldron "Alchemy/Power Cauldron") bubble |
| Stealth Chapter | +% Stealth (the stat that lowers detection rate in Sneaking) for every 2000 Tome Completion Points above 5000. | Unlock the 30th [Quicc Cauldron](/wiki/Alchemy/Quicc_Cauldron "Alchemy/Quicc Cauldron") bubble |
| Essence Chapter | +% All Essence Gain for every 2000 Tome Completion Points above 5000. | Unlock the 30th [High-IQ Cauldron](/wiki/Alchemy/High-IQ_Cauldron "Alchemy/High-IQ Cauldron") bubble |
| **Tome Epilogue** | | |
| Bones | x [Bones](/wiki/Death_Bringer "Death Bringer") | Purchase level 1 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Villager EXP | x [Villager EXP](/wiki/The_Caverns "The Caverns") | Purchase level 2 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Dust | x [Dust](/wiki/Wind_Walker "Wind Walker") | Purchase level 3 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Artifact Find | x [Artifact Find](/wiki/Sailing "Sailing") | Purchase level 4 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Amber | x [Amber](/wiki/Spelunking "Spelunking") | Purchase level 5 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Palette Luck | +% [Palette Luck](/wiki/Gaming "Gaming") | Purchase level 6 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Tachyon | x [Tachyon](/wiki/Arcane_Cultist "Arcane Cultist") | Purchase level 7 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Research XP | +% [Research XP](/wiki/Research "Research") | Purchase level 8 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| Equinox | x [Equinox](/wiki/Equinox "Equinox") | Purchase level 9 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |
| W7 Skill 3 | +% W7 Skill 3 | Purchase level 10 of the [Anemone Coral](/wiki/Coral_Reef#Anemone_Coral "Coral Reef") |

## Tome Metrics

The Tome awards points based on various metrics unlocked at increasingly higher account Levels. It determines these points based on how much compared to a 'Pivot point' for each metric. It will then feed that value into one of several functions depending on the metric and then multiplies that against another Score value to give you your final result. What this means is that the pivot point is not a "max" however, the bar displayed in the Tome window will fill up to that point while still awarding you more Score points. The math for this will be detailed below the metrics table.

Tome Metrics

| Account Level Needed | Metric | Value Pivot Point | Points Multiplier | Function Index | Notes |
| --- | --- | --- | --- | --- | --- |
| 350 | Account LV | 7,000 | 1500 | 0 |  |
| 390 | Account Skills LV | 18,000 | 1200 | 0 |  |
| 430 | Total Talent Max LV | 12,000 | 600 | 0 | For each talent, the tome counts the highest Max LV out of all your players.(This includes [Star Talents](/wiki/Star_Talents "Star Talents")) |
| 470 | [Items Found](/wiki/The_Slab "The Slab") | 1,800 | 1300 | 2 |  |
| 510 | Total [Bubble](/wiki/Alchemy "Alchemy") LV | 1 M | 1750 | 4 |  |
| 550 | [Stamp](/wiki/Stamp "Stamp") Total LV | 10,000 | 1000 | 0 |  |
| 590 | [Cards](/wiki/Cards "Cards") Total LV | 1,344 | 1000 | 2 |  |
| 630 | [Statue](/wiki/Statue "Statue") Total LV | 2,300 | 600 | 0 |  |
| 670 | Total [Achievements](/wiki/Achievements "Achievements") Completed | 266 | 850 | 2 |  |
| 710 | Unique Quests Completed | 323 | 500 | 2 | Doing the same quest on multiple players doesn't count for this. |
| 750 | Total [Tasks](/wiki/Tasks "Tasks") Completed | 470 | 470 | 2 |  |
| 790 | Vault Upgrade bonus LV | 1,200 | 1200 | 2 |
| 830 | Most Money held in Storage | 25 | 500 | 1 |  |
| 870 | Most  [Spore Caps](/wiki/Spore_Cap "Spore Cap") held in Inventory at once | 9 | 200 | 1 |  |
| 910 | Total [Colosseum](/wiki/Colosseum "Colosseum") Score | 10 | 200 | 1 |  |
| 950 | [Trophies](/wiki/Trophies "Trophies") Found | 22 | 700 | 2 |  |
| 990 | [Nametags](/wiki/Nametag "Nametag") Found | 20 | 700 | 2 | This only counts the amount of unique nametags you found...but don't throw away your duplicate nametags! You'll need them for The Gallery in World 7! |
| 1030 | [Premium Hats](/wiki/Premium_Armor#Premium_Helmets "Premium Armor") Found | 75 | 700 | 2 | This metric is based on the total hats you've deposited to the Hat Rack in World 3! |
| 1070 | Best [Spiketrap Surprise](/wiki/Secrets#Spikes_Minigame "Secrets") round | 13 | 100 | 2 |  |
| 1110 | [Tournaments](/index.php?title=Tournament&action=edit&redlink=1 "Tournament (page does not exist)") Registrations | 365 | 365 | 2 | This metric tracks how many days you've registered for a Tournament! It currently caps at 365, so you aren't permanently behind if you miss a day! |
| 1150 | Lava Dev Streams watched | 20 | 250 | 2 | Hey this one's about me! In order to get credit for watching one of my streams, you need to get a gem drop from me while I'm live on twitch at Twitch.tv/lava\_flame2 |
| 1190 | Total Minigame Highscore | 450 | 100 | 2 | This is Choppin game, Mining Cart game, Fishing game, Catching Hoops game, and Trapping game |
| 1230 | Total AFK Hours claimed | 2 M | 350 | 0 |  |
| 1270 | DPS Record on [Shimmer Island](/wiki/Island_Expeditions "Island Expeditions") | 20 | 350 | 1 |  |
| 1310 | Total [Arcade](/wiki/Arcade "Arcade") Gold Ball Shop Upgrade LV | 6,800 | 1200 | 2 |  |
| 1350 | Most Balls earned from [LBoFaF](/wiki/Arcade "Arcade") | 1,000 | 150 | 0 | LBoFaF means Lava's Ballpit of Fire and Fury, the bonus round in Arcade |
| 1390 | Jackpots Hit in [Arcade](/wiki/Arcade "Arcade") | 4 | 80 | 2 |  |
| 1430 | Star Talent Points Owned | 2,500 | 200 | 0 |  |
| 1470 | Average kills for a Crystal Spawn | 30 | 350 | 3 | This tracks your Crystal Mob spawn chance! While this is capped at 1 in 100, you get BONUS Exp and Drops if your Crystal Spawn is better! For example, if your average kills is 20, you're getting 5x Exp and Drops from Crystals! |
| 1510 | [Dungeon](/wiki/Dungeons "Dungeons") Rank | 30 | 250 | 0 |  |
| 1550 | Highest Drop Rarity Multi | 40 | 350 | 0 |  |
| 1590 | [Constellations](/wiki/Constellations "Constellations") Completed | 49 | 300 | 2 |  |
| 1630 | Unique [Obols](/wiki/Obols "Obols") Found | 107 | 250 | 2 |  |
| 1670 | Total [Vial](/wiki/Alchemy/Vials "Alchemy/Vials") LV | 962 | 600 | 2 |  |
| 1710 | Total [Sigil](/wiki/Alchemy#Sigils "Alchemy") LV | 120 | 500 | 2 |  |
| 1750 | [Post Office](/wiki/Post_Office "Post Office") PO Boxes Earned | 20,000 | 300 | 0 |  |
| 1795 | Highest [Killroy](/wiki/Killroy%27s_Slaughterhouse "Killroy's Slaughterhouse") Score on a [Warrior](/wiki/Warrior "Warrior") | 3,000 | 200 | 0 |  |
| 1840 | Highest [Killroy](/wiki/Killroy%27s_Slaughterhouse "Killroy's Slaughterhouse") Score on an [Archer](/wiki/Archer "Archer") | 3,000 | 200 | 0 |  |
| 1885 | Highest [Killroy](/wiki/Killroy%27s_Slaughterhouse "Killroy's Slaughterhouse") Score on a [Mage](/wiki/Mage "Mage") | 3,000 | 200 | 0 |  |
| 1930 | Megafeathers Earned from [Orion](/wiki/Orion_the_Great_Horned_Owl%27s_Feather_Enterprise "Orion the Great Horned Owl's Feather Enterprise") | 12 | 250 | 0 |  |
| 1975 | Megafish Earned from [Poppy](/wiki/Poppy_the_Kangaroo_Mouse%27s_Fish_Pond "Poppy the Kangaroo Mouse's Fish Pond") | 12 | 250 | 0 |  |
| 2020 | Megaflesh Earned from [Bubba](/wiki/Bubba "Bubba") | 12 | 250 | 0 |  |
| 2065 | Fastest Time to kill [Chaotic Efaunt](/wiki/Efaunt "Efaunt") (in Seconds) | 10 | 200 | 3 |  |
| 2110 | Largest  [Oak Logs](/wiki/Oak_Logs "Oak Logs") [3D Printer](/wiki/3D_Printer "3D Printer") Sample | 9 | 400 | 1 |  |
| 2155 | Largest  [Copper Ore](/wiki/Copper_Ore "Copper Ore") [3D Printer](/wiki/3D_Printer "3D Printer") Sample | 9 | 400 | 1 |  |
| 2200 | Largest  [Spore Cap](/wiki/Spore_Cap "Spore Cap") [3D Printer](/wiki/3D_Printer "3D Printer") Sample | 9 | 300 | 1 |  |
| 2245 | Largest  [Goldfish](/wiki/Goldfish "Goldfish") [3D Printer](/wiki/3D_Printer "3D Printer") Sample | 9 | 300 | 1 |  |
| 2290 | Largest  [Fly](/wiki/Fly "Fly") [3D Printer](/wiki/3D_Printer "3D Printer") Sample | 9 | 300 | 1 |  |
| 2335 | Total Best Wave in [Worship](/wiki/Worship "Worship") | 1,000 | 300 | 0 |  |
| 2380 | Best Non Duplicate [Goblin Gorefest](/wiki/Worship "Worship") Wave | 120 | 200 | 0 | Non Duplicate means you can only place 1 of each Wizard Type, 2 or more invalidates the attempt. |
| 2425 | Total [Prayer](/wiki/Worship#Prayers "Worship") Upgrade LV | 673 | 200 | 2 |  |
| 2470 | Total Digits of all [Deathnote](/wiki/Deathnote "Deathnote") Kills | 700 | 600 | 0 | For example, 1,520 kills would be 4 digits, and this is for all monster types. |
| 2515 | Most [Giants](/wiki/Giant_Monsters "Giant Monsters") Killed in a Single Week | 25 | 250 | 0 |  |
| 2560 | Total [Refinery](/wiki/Construction "Construction") Rank | 120 | 450 | 0 |  |
| 2605 | Total [Atom](/wiki/Atom_Collider "Atom Collider") Upgrade LV | 150 | 400 | 0 |  |
| 2650 | Total [Construct](/wiki/Construction "Construction") Buildings LV | 4,000 | 900 | 0 |  |
| 2695 | [Equinox](/wiki/Equinox "Equinox") Clouds Completed | 31 | 750 | 2 |  |
| 2740 | Most Greenstacks in Storage | 150 | 600 | 0 | Greenstack is when you have 10,000,000 or more of a single item in your Storage Chest. |
| 2785 | Total [Cooking](/wiki/Cooking "Cooking") Meals LV | 5,400 | 750 | 0 |  |
| 2830 | Total [Kitchen](/wiki/Cooking "Cooking") Upgrade LV | 8,000 | 200 | 0 |  |
| 2875 | Highest Power [Pet](/wiki/Breeding "Breeding") | 5 | 150 | 1 |  |
| 2930 | Fastest Time reaching Round 100 [Arena](/wiki/Breeding "Breeding") (in Seconds) | 50 | 180 | 3 |  |
| 2985 | Total [Shiny Pet](/wiki/Breeding "Breeding") LV | 750 | 250 | 0 |  |
| 3040 | Total [Pet Breedability](/wiki/Breeding "Breeding") LV | 500 | 200 | 2 |  |
| 3095 | Total [Lab Chips](/wiki/Laboratory "Laboratory") Owned | 100 | 150 | 0 |  |
| 3150 | [Rift](/wiki/Rift "Rift") Levels Completed | 49 | 500 | 2 |  |
| 3205 | Total Onyx [Statues](/wiki/Statues "Statues") | 28 | 450 | 2 |  |
| 3260 | Total [Artifacts](/wiki/Sailing "Sailing") Found | 185 | 1000 | 2 | Rarer versions of an artifact count for more, so Ancient would count as 2 Artifacts. |
| 3315 | Total [Boat](/wiki/Sailing "Sailing") Upgrade LV | 10,000 | 200 | 0 |  |
| 3370 | Gold Bar [Sailing](/wiki/Sailing "Sailing") Treasure Owned | 14 | 200 | 1 |  |
| 3425 | Highest [Captain](/wiki/Sailing "Sailing") LV | 25 | 150 | 0 |  |
| 3480 | Most [Gaming](/wiki/Gaming "Gaming") Bits Owned | 80 | 400 | 1 |  |
| 3535 | Total [Gaming](/wiki/Gaming "Gaming") Plants Evolved | 100 K | 200 | 0 |  |
| 3590 | Best [Gold Nugget](/wiki/Gaming "Gaming") | 9 | 200 | 1 |  |
| 3645 | Highest [Immortal Snail](/wiki/Gaming "Gaming") LV | 50 | 300 | 2 |  |
| 3700 | [Rat King](/wiki/Gaming "Gaming") Crowns Reclaimed | 100 | 400 | 2 | The Rat King is one of the last Import Items you buy in Gaming, and he unlocks the ROYALE sprout mutation, which, when harvested, has a chance to reclaim Crowns! |
| 3755 | God Rank in [Divinity](/wiki/Divinity "Divinity") | 10 | 200 | 0 |  |
| 3810 | Fastest Time to Kill 200 [Tremor Wurms](/wiki/Tremor_Wurm "Tremor Wurm") (in Seconds) | 30 | 150 | 3 |  |
| 3865 | Total [Opals](/wiki/Cavern "Cavern") Found | 500 | 400 | 0 |  |
| 3920 | Total LV of [Cavern](/wiki/Cavern "Cavern") Villagers | 200 | 350 | 0 |  |
| 3975 | Total Digits of all [Cavern](/wiki/Cavern "Cavern") Resources | 500 | 750 | 0 | For example if you had 1273 gravel and 422 gold dust thats 7 Digits. If you then got 23 quaver notes from harp thats another 2 digits making your total 9 Digits. |
| 4040 | Total Resource Layers Destroyed | 150 | 350 | 0 | Destroying Layers includes the following caverns... Motherlode, Eternal Hive, and Evertree Cavern, with more added later! |
| 4105 | Best Dawg Den score | 7 | 250 | 1 | The Dawg Den is the 3rd Cavern in The Hole. The Hole is found in World 5. |
| 4170 | Best [Bravery Monument](/wiki/Bravery_Monument "Bravery Monument") Round | 50 | 250 | 0 | Bravery Monument is the 4th Cavern in The Hole. The Hole is found in World 5. |
| 4235 | Best [Justice Monument](/wiki/Justice_Monument "Justice Monument") Round | 200 | 250 | 0 | Justice Monument is the 10th Cavern in The Hole. 'Best Round' here means your highest Court Case reached in a run. |
| 4300 | Best [Wisdom](/wiki/The_Caverns#tabber-tabpanel-Monument_Of_Wisdom-2 "The Caverns") Monument Round | 18 | 250 | 2 | Wisdom Monument is the 13th Cavern in The Hole. |
| 4365 | Total Gambit Time (in Seconds) | 3,600 | 400 | 0 | Gambit is the 14th Cavern in The Hole. |
| 4430 | Best Pure Memory Round Reached | 13 | 50 | 2 | Yea nah I aint snitchin'. This is a SECRET mode. |
| 4495 | Total [Crops](/wiki/Farming "Farming") Discovered | 120 | 350 | 2 |  |
| 4560 | Total [Golden Food Beanstacks](/wiki/Sneaking "Sneaking") | 30 | 400 | 2 | Supersized Gold Food Beanstacks count as 2 Beanstacks. |
| 4625 | Highest [Crop OG](/wiki/Farming "Farming") | 6 | 200 | 1 |  |
| 4690 | Total [Land Rank](/wiki/Farming "Farming") | 5,000 | 200 | 0 | Land Ranks are from the farming skill, in world 6. Unlocked from the Night Market! |
| 4755 | Largest [Magic Bean](/wiki/Farming "Farming") Trade | 1,000 | 200 | 0 |  |
| 4820 | [Farming Stickers](/wiki/Farming "Farming") Found | 150 | 300 | 0 | You need to unlock the Sticker Depot from Research in World 7, and grow some Megacrops to find Stickers! |
| 4885 | [Ninja Floors](/wiki/Sneaking "Sneaking") Unlocked | 12 | 250 | 2 |  |
| 4950 | [Jade Emporium](/wiki/Sneaking "Sneaking") Upgrades Purchased | 50 | 700 | 2 |  |
| 5015 | Total Ninja Knowledge [Upgrades](/wiki/Sneaking "Sneaking") LV | 5,000 | 500 | 0 | Ninja Knowledge is the upgrade tree accessed within Sneaking. This includes mini knowledge upgrades, but you'll unlock those later... |
| 5080 | Total Career [Summoning](/wiki/Summoning "Summoning") Wins | 160 | 500 | 0 | Rack up those wins! Endless Summoning wins count for this too of course! |
| 5145 | Total [Summoning](/wiki/Summoning "Summoning") Upgrades LV | 10,000 | 200 | 0 |  |
| 5210 | [Familiars](/wiki/Summoning "Summoning") Owned in Summoning | 600 | 150 | 0 | Measured in terms of Grey Slime, so a Vrumbi would count as 3, Bloomy as 12, and so on. |
| 5275 | Total [Summoning](/wiki/Summoning "Summoning") Boss Stone victories | 28 | 300 | 0 | This is the TOTAL wins you have against all Summoning Bosses combined. These are the bossfights from the stones, like the one next to Tribal Shaman NPC! |
| 5355 | Most DMG Dealt to Gravestone in a [Weekly Battle](/wiki/Weekly_Battles "Weekly Battles") | 300 K | 200 | 0 | Gravestone appears when you defeat all weekly bosses. This is the negative number shown after. |
| 5435 | Most  [Tottoise](/wiki/Tottoise "Tottoise") in Storage | 5 | 150 | 1 | Tottoise is the 11th Shiny Critter unlocked from the Jade Emporium in World 6 |
| 5515 | Best Deathbringer Max Damage in Wraith Mode | 10 | 400 | 1 | Deathbringer is the Blood Berserker's Master Class, given by Masterius NPC in World 6. You need to open your grimoire to register damage. |
| 5595 | Best Windwalker Max Damage in Tempest Mode | 10 | 400 | 1 | Windwalker is the Beast Masters's Master Class, given by Masterius NPC in World 6. You need to open your Compass to register damage. |
| 5675 | Best Arcane Cultist Max Damage in Arcanist Mode | 10 | 400 | 1 | Arcane Cultist is the Bubonic Conjuror's Master Class, given by Masterius NPC in World 6. You need to open your Tesseract to register damage. |
| 5755 | Spirited Valley [Emperor](/wiki/Emperor "Emperor") Boss Kills | 100 | 400 | 2 | This counts your current Showdown for the Emperor boss in World 6, not the total amount of kills. |
| 5835 | Total Coral Reef Upgrades | 37 | 400 | 2 | The Coral Reef is a feature in World 7 town, unlocked by rescuing Humble Hugh's missing Fishies! |
| 5915 | Total Spelunk Shop Upgrades LV | 2,000 | 500 | 0 |  |
| 5995 | Total Spelunk Discoveries made | 76 | 300 | 2 | A Discovery is when you destroy a rock for the first time in a cave. It's basically how many unique 'things' you've encountered while spelunking! |
| 6075 | Deepest Depth reached in a single Delve | 100 | 300 | 0 | This is for the Spelunking skill, it's just the deepest you've gone in a single attempt. |
| 6155 | Biggest Haul in a single Delve | 25 | 300 | 1 | This is for the Spelunking skill, it's just the most amount of Amber you've gotten in a single attempt. |
| 6235 | Highest leveled Spelunker | 200 | 200 | 0 | In other words, this is the Spelunking LV of the highest leveled spelunker in your account. |
| 6315 | [Minehead](/wiki/Minehead "Minehead") Opponents Defeated | 40 | 600 | 2 | Haven't heard of Mr Minehead's Depth Charge game yet? It's great, you'll find it deep in World 7! |
| 6395 | Total [Research Grid](/wiki/Research "Research") Upgrades | 109 | 750 | 2 | Research is a World 7 skill, you need to progress past the Ballonfish Map to unlock it! |
| 6475 | Total [Glimbo](/wiki/Glimbo "Glimbo") Trades | 1,500 | 400 | 0 | Glimbo can be found deep in World 7, he increases your Upgrade Vault max LV's in exchange for valuable items! |
| 6555 | Unique [Sushi](/wiki/Sushi_Station "Sushi Station") Created | 54 | 800 | 2 | Basically, the highest Tier of Sushi you've created over at the Sushi Station in World 7! |
| 6635 | [Button](/wiki/The_Button "The Button") Presses | 300 | 500 | 0 | This is referring to THE BUTTON, found in the Mantaray map in World 7! This map is the 12th map away from town, to give you an idea of where this map is. |

### Score Calculation Formula

The formula is as follows:  
ceil(func{0=1.7\*CurrentValueCurrentValue+ValuePivotPoint0.71=2.4\*logeCurrentValue2.3032\*logeCurrentValue2.303+ValuePivotPoint2=min⁡(1,CurrentValueValuePivotPoint)3=CurrentValue>(ValuePivotPoint\*5){true=0false=(1.2\*(6\*ValuePivotPoint−CurrentValue)7\*ValuePivotPoint−CurrentValue)5}4=2\*min(ValuePivotPoint,CurrentValue)min(ValuePivotPoint,CurrentValue)+ValuePivotPoint0.7}\*PointsMultiplier)

To use an example we'll use a Total Stamp level of 3200. This means that the values are as follows:

* CurrentValue = 3200
* ValuePivotPoint = 10000
* PointsMultiplier = 800
* func = 0

Running the calculations we get

ceil(func{0=1.7\*32003200+100000.7}\*800)=ceil(0.537672071006188\*800)=ceil(430.137656804951)=431Points

## Current Leaderboard % Thresholds

Those update automatically every day based on all players ever opening the Tome.

Example as of: 30/11/2025

* 95% - 1,015
* 90% - 1,450
* 80% - 2,535
* 70% - 4,135
* 60% - 7,891
* 50% - 12,738
* 25% - 28,743
* 10% - 37,458
* 5% - 39,663
* 1% - 42,128
* 0.5% - 42,727
* 0.1% - 43,493

| Interval | Approx. Date (UTC) |
| --- | --- |
| 671 | 2025-11-18 |
| 672 | 2025-12-18 |
| 673 | 2026-01-17 |
| 674 | 2026-02-16 |
| 675 | 2026-03-18 |
| 676 | 2026-04-17 |
| 677 | 2026-05-17 |
| 678 | 2026-06-16 |
| 679 | 2026-07-16 |
| 680 | 2026-08-15 |
| 681 | 2026-09-14 |
| 682 | 2026-10-15 |
| 683 | 2026-11-14 |
| 684 | 2026-12-14 |