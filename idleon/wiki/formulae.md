---
title: "Formulae"
source: "https://idleon.wiki/wiki/Formulae"
retrieved: "2026-07-27"
---

Note: Page under construction. Feel free to add any additional information.

**If the formula seems broken try purging the page's cache. There is a quick link for that under Assorted in the side bar.**

## Contents

* [1 XP required per level](#XP_required_per_level)
* [2 Skilling](#Skilling)
  + [2.1 Mining](#Mining)
  + [2.2 Choppin](#Choppin)
  + [2.3 Fishing](#Fishing)
  + [2.4 Catching](#Catching)
  + [2.5 Cooking](#Cooking)
  + [2.6 Gaming](#Gaming)
* [3 Fighting formula](#Fighting_formula)
  + [3.1 Damage done](#Damage_done)
  + [3.2 Crit Chance](#Crit_Chance)
  + [3.3 Crit Damage](#Crit_Damage)
  + [3.4 Boss Damage](#Boss_Damage)
  + [3.5 Attack Speed](#Attack_Speed)
  + [3.6 Food Consumption](#Food_Consumption)
    - [3.6.1 Healing Food](#Healing_Food)
    - [3.6.2 Movement Speed Food (doesn't work afk)](#Movement_Speed_Food_(doesn't_work_afk))
    - [3.6.3 Skilling Food](#Skilling_Food)
  + [3.7 Damage taken per hit](#Damage_taken_per_hit)
* [4 Alchemy](#Alchemy)
  + [4.1 P2W Tab](#P2W_Tab)
    - [4.1.1 Cauldrons](#Cauldrons)
    - [4.1.2 Liquid](#Liquid)
    - [4.1.3 Vials](#Vials)
    - [4.1.4 Player](#Player)
  + [4.2 Liquid](#Liquid_2)
  + [4.3 Active Alchemy XP/Hr](#Active_Alchemy_XP/Hr)
* [5 Hole](#Hole)
  + [5.1 Bolaia](#Bolaia)
* [6 Misc](#Misc)
  + [6.1 Drop Rate](#Drop_Rate)
  + [6.2 Teleportation cap](#Teleportation_cap)
  + [6.3 Statues](#Statues)
  + [6.4 Stamps](#Stamps)
  + [6.5 Post Office](#Post_Office)
  + [6.6 Worship](#Worship)
  + [6.7 Gaming](#Gaming_2)
  + [6.8 Functions](#Functions)

## XP required per level

XPClass=⌊(15+lvl1.9+11×lvl)×(1.208−min⁡{0.164,0.215×lvllvl+100})lvl−15⌉

XPOtherSkills=⌊(15+lvl2+15×lvl)×(1.225−min⁡{0.18,0.135×lvllvl+50})lvl−30⌋  
other skills include: Chopping, Mining, Alchemy, Catching, Fishing, Trapping, Cooking  
XPSmithing=⌊(15+lvl2+13×lvl)×(1.225−min⁡{0.164,0.135×lvllvl+50})lvl−26⌋

XPConstruction(Lv<71)=((10+lvl2.81+4∗lvl)∗1.117−(0.135∗lvl)lvl+5lvl−6)∗1+lvl1.72300

XPConstruction(Lv>71)=((10+lvl2.81+4∗lvl)∗1.0032.35lvl−6)∗1+lvl1.72300

XPWorship=(15+lvl1.3+6∗lvl)∗(1.17−Min{0.07,0.135\*lvllvl+50})lvl−26

XPBreeding=(10+lvl1.9+10∗lvl)∗1.11lvl

XPLaboratory(Lv<5)=6.4∗lvl∗1.6lvl

XPLaboratory(Lv>5)=(10+lvl1.3+24∗lvl)∗1.024lvl−9∗lvl

XPSailing=(10+lvl1.6+5∗lvl)∗1.08lvl

XPDivinity=(9+lvl1.4+3∗lvl)∗(1.1−0.08\*lvllvl+20)lvl

XPGaming=(10+lvl1.6+3∗lvl)∗1.13lvl+1.13Max(0,lvl−20)

XPSneaking=(15+lvl2+13⋅lvl)(1.245−min⁡(0.114,0.135⋅lvlLv+50))lvl−10

XPSummoning=(15+lvl1.7+7⋅lvl)(1.175−min⁡(0.150,0.115⋅lvlLv+50))lvl−25

XPFarming=(12+2⋅lvl)⋅(1+lvl30)⋅2lvl30⋅1.25lvl8⋅(1.075lvl+2⋅lvl)⋅(1+0.3⋅floor(lvl10))−100

## Skilling

### Mining

MiningSpeed3>MiningSpeed=Max((5.7+(4−MiningSpeed)2.2−(0.9\*MiningLv0.5MiningLv0.5+250+0.6\*MiningLvMiningLv+40))1+MineSpdFood+MineSpdCards+ActionFrenzyTalent+MineSpdEquip+Round(EmeraldNavetteJewel20)100,0.57)

MiningSpeed3<MiningSpeed=Max((5.7−0.2\*MiningSpeed1.3+(0.9\*MiningLv0.5MiningLv0.5+250+0.6\*MiningLvMiningLv+40))1+MineSpdFood+MineSpdCards+ActionFrenzyTalent+MineSpdEquip+Round(EmeraldNavetteJewel20)100,0.57)

### Choppin

ChoppinSpeed3>ChoppinSpeed=Max((5.7+(4−ChoppinSpeed)2.2−(0.9\*ChoppinLv0.5ChoppinLv0.5+250+0.6\*ChoppinLvChoppinLv+40))1+ChopSpdFood+ChopSpdFood+ActionFrenzyTalent+ChopSpdEquip+Round(EmeraldNavetteJewel20)100,0.57)

ChoppinSpeed3<ChoppinSpeed=Max((5.7−0.2\*ChoppinSpeed1.3+(0.9\*ChoppinLv0.5ChoppinLv0.5+250+0.6\*ChoppinLvChoppinLv+40))1+ChopSpdFood+ChopSpdCards+ActionFrenzyTalent+ChopSpdEquip+Round(EmeraldNavetteJewel20)100,0.57)

### Fishing

FishingSPD3>FishingSpeed=5.7−(Min((FishingEfficiencyFishingEfficiency+300)∗1.7,0.8)+Min((FishingEfficiencyFishingEfficiency+1000)∗2,1.7))

FishingSpeed3>FishingSpeed=Max(FishingSPD+(4−FishingSpeed)2.2−(0.9\*FishingLv0.5FishingLv0.5+250+0.6\*FishingLvFishingLv+40),0.57)∗
(151+FishSpdFood+ToolkitSpd+FishSpdCards+ActionFrenzyTalent+FishSpdEquip+Round(EmeraldNavetteJewel20)100)

FishingSpeed3<FishingSpeed=Max(FishingSPD−0.2∗FishingSpeed1.3+(0.9\*FishingLv0.5FishingLv0.5+250+0.6\*FishingLvFishingLv+40),0.57)∗
(151+FishSpdFood+ToolkitSpd+FishSpdCards+ActionFrenzyTalent+FishSpdEquip+Round(EmeraldNavetteJewel20)100)

### Catching

CatchingSpeed3>CatchingSpeed=Max(5.7+(4−CatchingSpeed)2.2−(0.9\*CatchingLv0.5CatchingLv0.5+250+0.6\*CatchingLvCatchingLv+40),0.57)∗
(21+CatchSpdFood+CatchSpdCards+ActionFrenzyTalent+Min(5,FruitSaladAchieve)+CatchSpdEquip+Round(EmeraldNavetteJewel20)100)

### Cooking

luckVAL = [1, 0.2, 0.1, 0.05, 0.02, 0.01, 0.004, 0.001, 0.0005, 0.0003]NewMealChance=EachFromtheRight(Owned=luckVALNew=luckVAL\*(1+5\*StationLuckVal0.85100)\*1.5FireLevel)  
luckVAL is accessed by the index of the meal in the list. Example: The 5th meal has a base luckVAL of 0.02.

Actual luck depends on the previous (to the right) meal's failure. So the second in a list of 5 would need meals 3, 4, and 5 to all fail and then it's own to succeed. Without fire level or luck factoring in that would be:

```
(1-0.02) * (1-0.05) * (1-0.1) * 0.2 = 16.758%
```

MealCost=(10+lvl+lvl2)⋅(1.2+0.05⋅lvl)lvl

RibbonBonus(rank)=1+floor(5⋅rank+floor(rank2)⋅(4+6.5⋅floor(rank5))+floor(rank4)⋅EmperorSetBonus4)100

### Gaming

PongMultiplier=(1+HighScore100)

Speed=2.3+min⁡(15,9+0.5⋅Goals)⋅(20+PaddleReturn)PaddleReturn+100

## Fighting formula

### Damage done

Damagemax=‴<big>[(1/9)\*(WP2)+FlatDmgbonus]\*Damage%</big>‴

Damagemin=Damagemax×Mastery

Mastery=Min{0.8,0.35−MasteryUpTalent100+CriticalHitMastery+LilBigDamageBubble+SandGiantCard+MasteryUpTalent+EfauntRibcageShirt+ChizoarBodyplateShirt+ChizoarScaledLeggingsPants+ChizoarWalkersShoes}

### Crit Chance

AgilityCritChance1000>AGI=(AGI+1)0.37−140

AgilityCritChance1000<AGI=(AGI−1000AGI+2500)∗0.5+0.255

CritChance
=5+HyperionNebulaCardset+RatCard+XyloboneCard+
FlombeigeCard+MegaCritTalent+EfauntTrunculusRing+
FrozenTartChainKeychain+MegalodonTrophy+EclecticOrdealFisticuffs+
CircularCriticalsPrayer+MuttonMeal+BeholderStatue+
TheFallenTitanStarSign+ISeeYouTalent+MegaCritTalent+DungeonWallopAchievement+
CivilWarShipment+OveraccurateCritTalent+((AgilityCritChance2.3)∗100+CheapShotBubble)

### Crit Damage

StrengthCritDamage1000>STR=(STR+1)0.37−140

StrengthCritDamage1000<STR=(STR−1000STR+2500)∗0.5+0.255

CritDamage
=1.2+KnucklebusterTalent+KachowStatue+FarsightTalent+KapowStamp+
100\*StrengthCritDamage1.8+BappityBoopityBubble+MashedPotatoCard+
ThermisterCard+EggCapsuleCard−CircularCriticalsPrayer+CritikillTalent+
AdornmentoftheHighPriestHelmet+TheIceBreakerSpear+DeuscytheSpear+BlizzardBow+
BlackholeBow+SprigglyStormWand+GreyGatsbyWand+DivineInterventionTalent

### Boss Damage

WisdomBossDamageMulti1000>WIS=(WIS+1)0.37−140

WisdomBossDamageMulti1000<WIS=(STR−1000STR+2500)∗0.5+0.255

### Attack Speed

WaitTimeSpeed{Fired Up Buff=Min(13,2+Weapon Speed)ClassLevel<25=Min(13,(75−Level25)\*1.8+Weapon Speed)ClassLevel>25=Weapon Speed}

Fisticuffs and Spear=(0.6+(10−WaitTimeSpeed5)+0.35)(BasicATKSpeedBonuses+CauliflowerMeal+PotatoChip+HyperSwiftBubble+DeathsStorageUnitShipment)100+1

Bow=0.7+(10−WaitTimeSpeed5)+0.1BasicATKSpeedBonuses+CauliflowerMeal+PotatoChip+HyperSwiftBubble+DeathsStorageUnitShipment100+1

Wand=0.16+(1.2+10−WaitTimeSpeed5)SpeedyBookTalentBuff+BasicATKSpeedBonuses+CauliflowerMeal+PotatoChip+HyperSwiftBubble+DeathsStorageUnitShipment100+1

AFKAttackSpeed=Max(0.1,1+(10−WaitTimeSpeed5)SpeedyBookTalentBuff+MidnightStopwatchRing+BalloonDogChain+CauliflowerMeal+PotatoChip+HyperSwiftBubble+DeathsStorageUnitShipment100+1)

### Food Consumption

#### Healing Food

(Formula provided by Deerjump)  
dmgtaken refers to the damage you take when an enemy hits you. (So defenses reduce it).  
  
ConsumptionGrassland=(dmgtaken\*300)/min(foodHeal,maxhp)

ConsumptionDesert=(dmgtaken\*500)/min(foodHeal,maxhp)

ConsumptionTundra=

#### Movement Speed Food (doesn't work afk)

#### Skilling Food

### Damage taken per hit

Damage=⌈attackenemy−2.5×defense0.8max⁡{1,1+defense1.5100×defensemax⁡{1,attackenemy}}⌉

## Alchemy

### P2W Tab

#### Cauldrons

regen%=16+0.5×(regenLvl−1)15×regenLvl×3

newBubble=1+newBubbleLvl×2.5newBubbleLvl+100

boostReqLow%=70×boostLvl100+boostLvl

Charge Req =
BubblesUnlockedValue to unlock next bubble0=0.011=0.152=0.753=54+=1+(3\*(BubblesUnlocked−3))2.2\*1.3BubblesUnlocked−3

#### Liquid

regen%=400×regenLvl100+regenLvl  
cap=capLvl

#### Vials

cap=capLvl

rng=250×rngLvl100+rngLvl

#### Player

AlchSpeed%=35×AlchSpeedLvl100+AlchSpeedLvl

ExtraXP%=11+0.5×(ExtraXPLvl−1)10×ExtraXPLvl

### Liquid

liquid/hour=(1+decant%+RLP2W%+vial%100)×(1+stamp%+∑((alchLvl\*2+4)0.65)100)

* RLP2W% is P2W Liquid Regen

Multiply this by 1.5 if you have the corresponding gem upgrade.

liquid required for decants:  
LiquidRequired=Floor(1.6+(1.25\*lvl)1.8)

### Active Alchemy XP/Hr

brewSpeed and alchExpMultiplier are the values from the skill tab in the inventory.   
Brewing:15\*brewSpeed\*alchExpMultiplier  
Liquid:30\*brewSpeed\*alchExpMultiplier

## Hole

### Bolaia

StudyRequirement=4000⋅1.25StudyLevel⋅1.5CavernSet−1

## Misc

### Drop Rate

DropRateLuck1000>LUK=(LUK+1)0.37−140

DropRateLuck1000<LUK=(LUK−1000LUK+2500)∗0.5+0.297

DropRate=IslandExplorerPack1.2∗CottonCandyCharm1.15∗(1.4\*DropRateLuck+FlatDropRateSources+BossBattleSpilloverTalent\*WeeklyBossesDefeated+5\*FauxJewelsDreamLevels100+1)
∗(1+(ArchlordOfThePiratesTalentLevel\*6ArchlordOfThePiratesTalentLevel+150)\*LOG10(PlunderousMobKills100))

DropRateGroundedProcessorNanochip=Min(5,DropRate+60100)

### Teleportation cap

TPcap=21(1+n)

Where 'n' is the number of teleports you get daily.

### Statues

Cost=⌊lvl1.17×1.35lvl10+1⌉

Bonus=⌊Base×lvl⌉

### Stamps

baseCostCoin=Pricebase×(1−bribe100)

As of v1.14, the bribe effect is 8%, not 5%.

CostCoin=(1−vial%100)×⌊baseCostCoin×(i10−(lvllvl+5\*lvlRange×0.25))lvl×10lvlRange⌋

CostMaterial=⌊baseCostMaterial×i8⌊lvllvlRange−10.8⌉⌋×max⁡{0.1,1−vial%100}

* vial% is the Blue Flav vial effect.
* lvlRange is the number of time you can lvl up a stamp before having to pay using materials.
* i8 and i10 are value you can find in the code or in the wiki, look for data-i in the .stampdiv of the stamp you want to know about.

### Post Office

Resource Cost=ROUNDED⟨BaseValue\*(ScaleValue−(ScaleValue−1)\*OrdersCompleted(min0max100)OrdersCompleted(min0max100)+35)\*Rand(min1max1.4)⟩

### Worship

w = ((5+highest wave)/10)^2.6

f= Food bonus

Souls from Totem = 5(1+Bonus souls on map)\*w\*f

### Gaming

AmountOfMails=1+Floor(1+random(0,1)+SnailLvl100)

### Functions

addLower=t+i∗(n+l)

decay=(t∗n)(n+i)

decayLower=(t∗(n+l))(n+l+i)−(t∗n)(n+i)

decayMulti=l+(t∗n)(n+i)

addLower=t+i∗(n+l)