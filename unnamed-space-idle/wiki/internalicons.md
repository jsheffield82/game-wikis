---
title: "Internal:Icons"
source: "https://spaceidle.game-vault.net/wiki/Internal%3AIcons"
retrieved: "2026-07-27"
---

## Contents

* [1 Icons](#Icons)
  + [1.1 Usage](#Usage)
    - [1.1.1 Simple Icons](#Simple_Icons)
    - [1.1.2 No Backgrounds](#No_Backgrounds)
    - [1.1.3 Color](#Color)
    - [1.1.4 Sizes](#Sizes)
    - [1.1.5 Custom Text](#Custom_Text)
    - [1.1.6 Custom Class](#Custom_Class)
      * [1.1.6.1 Core Icons](#Core_Icons)
      * [1.1.6.2 Modules](#Modules)
      * [1.1.6.3 Base Tiles](#Base_Tiles)
      * [1.1.6.4 Shard Tiers](#Shard_Tiers)
      * [1.1.6.5 Synth Tiers](#Synth_Tiers)
      * [1.1.6.6 Alien Icons](#Alien_Icons)
      * [1.1.6.7 UI](#UI)
    - [1.1.7 Enemies](#Enemies)
  + [1.2 All Icons](#All_Icons)
    - [1.2.1 Shards](#Shards)
    - [1.2.2 Synth Materials](#Synth_Materials)
    - [1.2.3 Achievement Exclusive](#Achievement_Exclusive)
    - [1.2.4 Specimen & Alien Mats](#Specimen_.26_Alien_Mats)
    - [1.2.5 Base Tiles](#Base_Tiles_2)
    - [1.2.6 Enemies](#Enemies_2)
    - [1.2.7 Wiki & UI Icons](#Wiki_.26_UI_Icons)

# Icons

## Usage

```
{{Icon|IconName|NoBG=True|Color=#FFFFFF|Size=large|Class=custom-class|Text=Z}}
```

### Simple Icons

```
{{Icon|MassFocuser}}
```

### No Backgrounds

```
{{Icon|MassFocuser|NoBG=True}}
```

### Color

```
{{Icon|MassFocuser|Color=#FF0000}}
```

### Sizes

```
{{Icon|MassFocuser|Size=inline}}
{{Icon|MassFocuser|Size=tiny}}
{{Icon|MassFocuser|Size=xsmall}}
{{Icon|MassFocuser|Size=small}}
{{Icon|MassFocuser|Size=medium}}
{{Icon|MassFocuser}}
{{Icon|MassFocuser|Size=large}}
{{Icon|MassFocuser|Size=huge}}
```

`inline` is almost the same size as `tiny`, but optimized for displaying it in or next to text. Example:

This is a tiny icon. This is an inline icon.

### Custom Text

Some icons have text on them. By default this renders as an empty box, and the desired value can be set using the `Text` parameter, like so:

```
{{Icon|StatScalingDelay}}
{{Icon|StatScalingDelay|Text=Pri}}
{{Icon|SingleResearch}}
{{Icon|SingleResearch|Text=AF}}
```

This currently applies to the following Icons:

* StatScalingDelay
* Concentrate
* AcclimationRate
* CrewStat
* SingleSpecimenGain
* AspectMastery
* SingleResearch
* SingleOverdrive
* RankPoints
* SpecResearch

### Custom Class

#### Core Icons

```
{{Icon|MassFocuser|Class=core-icon}}
```

Colors it red like core-milestones.

#### Modules

```
{{Icon|OffenseEfficiency|Class=module}}
```

Colors it blue like equipped modules.

#### Base Tiles

```
{{Icon|Materials|Class=base-icon mats}}
{{Icon|Parts|Class=base-icon parts}}
{{Icon|Components|Class=base-icon comps}}
{{Icon|BaseBooster|Class=base-icon booster}}
{{Icon|DoubleBooster|Class=base-icon double-booster}}
{{Icon|DrainReducer|Class=base-icon drain-reducer}}
{{Icon|MatsBooster|Class=base-icon mats-booster}}
{{Icon|PartsBooster|Class=base-icon parts-booster}}
{{Icon|CompsBooster|Class=base-icon comps-booster}}
```

Colors it like a base tile.

#### Shard Tiers

```
{{Icon|BattleShard|Class=shard-tier-1}}
{{Icon|FlexShard|Class=shard-tier-2}}
{{Icon|ResearchShard|Class=shard-tier-3}}
{{Icon|WarpShard|Class=shard-tier-4}}
{{Icon|BaseShard|Class=shard-tier-5}}
{{Icon|CrewShard|Class=shard-tier-6}}
{{Icon|ManifestShard|Class=shard-tier-7}}
{{Icon|OverdriveShard|Class=shard-tier-8}}
{{Icon|CapitalResearchShard|Class=shard-tier-9}}
{{Icon|FighterShard|Class=shard-tier-10}}
{{Icon|SpecimenShard|Class=shard-tier-11}}
{{Icon|CorruptionShard|Class=shard-tier-12}}
{{Icon|CorruptionShard|Class=shard-tier-13}}
{{Icon|CorruptionShard|Class=shard-tier-14}}
{{Icon|ComputeShard|Class=shard-key}}
{{Icon|SalvageShard|Class=shard-key}}
{{Icon|DamageShard|Class=shard-key}}
{{Icon|ResearchShard|Class=shard-key}}
```

Colors it like a shard of the respective tier.

#### Synth Tiers

```
{{Icon|Alloy|Class=synth-tier-1}}
{{Icon|ConductiveAlloy|Class=synth-tier-2}}
{{Icon|Regulator|Class=synth-tier-3}}
{{Icon|Sensor|Class=synth-tier-4}}
{{Icon|Stabilizer|Class=synth-tier-5}}
{{Icon|Relay|Class=synth-tier-6}}
{{Icon|NanoFluid|Class=synth-tier-7}}
{{Icon|SuperAlloy|Class=synth-tier-8}}
{{Icon|Serum|Class=synth-tier-9}}
{{Icon|MicroHousing|Class=synth-tier-10}}
{{Icon|VoidResistor|Class=synth-tier-11}}
{{Icon|ResistantRelay|Class=synth-tier-12}}
{{Icon|VersatileMaterial|Class=synth-tier-13}}
{{Icon|CryogenicModulator|Class=synth-tier-14}}
{{Icon|VoidCulture|Class=synth-tier-15}}
{{Icon|MicroRod|Class=synth-tier-16}}
{{Icon|LiminalTincture|Class=synth-tier-17}}
```

Colors it like a synth material of the respective tier.

#### Alien Icons

```
{{Icon|Zephyrion|Class=specimen}}
{{Icon|YtthyrionAlloy|Class=alien-synth}}
```

Colors it like specimen or alien synth materials.

#### UI

```
{{Icon|ArrowRight|Class=icon-ui}}
```

Colors it blue for various wiki UI elements.

### Enemies

Enemies use their own Template, using the first parameter as the enemy type, and the second as their class (defaulting to Hull). The `Size` parameter works the same as with normal icons.

```
{{Enemy|Skirmisher}}
{{Enemy|Sniper|Hull}}
{{Enemy|Fighter|Shield}}
{{Enemy|Juggernaut|Armor}}
{{Enemy|Frigate|Mixed}}
{{Enemy|Gatling|Phasing}}
{{Enemy|Frigate|MixedPhasing}}
{{Enemy|Missiles|Barrier}}
{{Enemy|Bulwark|Regen}}
```

`MixedPhasing` can only be used for Fighters, Snipers, Juggernauts, Skirmishers, and Frigates.

Capital uses their own set of classes:

```
{{Enemy|Capital}}
{{Enemy|Capital|Hangar}}
{{Enemy|Capital|HighDamage}}
{{Enemy|Capital|HighDamageHangar}}
{{Enemy|Capital|HighHealthDamage}}
{{Enemy|Capital|HighHull}}
{{Enemy|Capital|Reactive}}
```

Veiled enemies can use the `Rare` class as well:

```
{{Enemy|Veiled}}
{{Enemy|Veiled|Rare}}
```

## All Icons

**RapidCharge**`{{Icon|RapidCharge}}`

**PrecisionCollecting**`{{Icon|PrecisionCollecting}}`

**Base5Conversion**`{{Icon|Base5Conversion}}`

**CrewSupremacy**`{{Icon|CrewSupremacy}}`

**PenumFragment**`{{Icon|PenumFragment}}`

**AutoEnergyVoid**`{{Icon|AutoEnergyVoid}}`

**FleetBarrage**`{{Icon|FleetBarrage}}`

**MassFocuser**`{{Icon|MassFocuser}}`

**WeaponPower**`{{Icon|WeaponPower}}`

**SpawnTime**`{{Icon|SpawnTime}}`

**ShiftedFragmentGain**`{{Icon|ShiftedFragmentGain}}`

**Base1**`{{Icon|Base1}}`

**AdvancedManeuveringJets**`{{Icon|AdvancedManeuveringJets}}`

**AdaptiveShields**`{{Icon|AdaptiveShields}}`

**TitanShield**`{{Icon|TitanShield}}`

**OneShotMode**`{{Icon|OneShotMode}}`

**BattleSync**`{{Icon|BattleSync}}`

**LinkedBaseEfficiency**`{{Icon|LinkedBaseEfficiency}}`

**DisciplinePurity**`{{Icon|DisciplinePurity}}`

**ArmorDamageSynergy**`{{Icon|ArmorDamageSynergy}}`

**SynthXPGain**`{{Icon|SynthXPGain}}`

**KeepMastery**`{{Icon|KeepMastery}}`

**HangarBayFocus**`{{Icon|HangarBayFocus}}`

**MassBarrage**`{{Icon|MassBarrage}}`

**ArmorPiercing**`{{Icon|ArmorPiercing}}`

**Resources**`{{Icon|Resources}}`

**VoidLure**`{{Icon|VoidLure}}`

**Prestige**`{{Icon|Prestige}}`

**RapidDevelopment**`{{Icon|RapidDevelopment}}`

**SkeinGain**`{{Icon|SkeinGain}}`

**ExtraBattery**`{{Icon|ExtraBattery}}`

**ResourceTradeoff**`{{Icon|ResourceTradeoff}}`

**SpecPoint**`{{Icon|SpecPoint}}`

**SingleOverdrive**`{{Icon|SingleOverdrive}}`

**Multitasking**`{{Icon|Multitasking}}`

**TitanArrayCapacity**`{{Icon|TitanArrayCapacity}}`

**CrewStat**`{{Icon|CrewStat}}`

**CapitalBattle**`{{Icon|CapitalBattle}}`

**ShieldRegenStart**`{{Icon|ShieldRegenStart}}`

**StatScalingDelay**`{{Icon|StatScalingDelay}}`

**Artifact**`{{Icon|Artifact}}`

**BaseSecurity**`{{Icon|BaseSecurity}}`

**AlienSynth**`{{Icon|AlienSynth}}`

**ShardLink**`{{Icon|ShardLink}}`

**SingleCorruptionCap**`{{Icon|SingleCorruptionCap}}`

**BonusProc**`{{Icon|BonusProc}}`

**Overdrive**`{{Icon|Overdrive}}`

**AutoSalvage**`{{Icon|AutoSalvage}}`

**Adaptium**`{{Icon|Adaptium}}`

**Fixture**`{{Icon|Fixture}}`

**SynthSlot**`{{Icon|SynthSlot}}`

**VeilPiercerRareBonus**`{{Icon|VeilPiercerRareBonus}}`

**Crewmember**`{{Icon|Crewmember}}`

**Fortifium**`{{Icon|Fortifium}}`

**TitanDamage**`{{Icon|TitanDamage}}`

**AntumFragment**`{{Icon|AntumFragment}}`

**KineticVolley**`{{Icon|KineticVolley}}`

**TargetSplitting**`{{Icon|TargetSplitting}}`

**BurstEnlargement**`{{Icon|BurstEnlargement}}`

**SwarmMode**`{{Icon|SwarmMode}}`

**RapidPrep**`{{Icon|RapidPrep}}`

**Bulwark**`{{Icon|Bulwark}}`

**CompletedShardBonus**`{{Icon|CompletedShardBonus}}`

**Crew**`{{Icon|Crew}}`

**TargetAdaptation**`{{Icon|TargetAdaptation}}`

**UncappedPowerBoosts**`{{Icon|UncappedPowerBoosts}}`

**ShieldDamageSynergy**`{{Icon|ShieldDamageSynergy}}`

**LaserBoostPower**`{{Icon|LaserBoostPower}}`

**FighterSpawnAmount**`{{Icon|FighterSpawnAmount}}`

**WarpCore-siphon**`{{Icon|WarpCore-siphon}}`

**HullBomb**`{{Icon|HullBomb}}`

**AcclimationRate**`{{Icon|AcclimationRate}}`

**Duration**`{{Icon|Duration}}`

**NoMod**`{{Icon|NoMod}}`

**CQC**`{{Icon|CQC}}`

**Acclimation**`{{Icon|Acclimation}}`

**ShieldBoost**`{{Icon|ShieldBoost}}`

**LaserBoostCooldown**`{{Icon|LaserBoostCooldown}}`

**EnhancementField**`{{Icon|EnhancementField}}`

**ComputePower**`{{Icon|ComputePower}}`

**Reliability**`{{Icon|Reliability}}`

**VoidBeacon**`{{Icon|VoidBeacon}}`

**MasteryProgressFloor**`{{Icon|MasteryProgressFloor}}`

**Reinforce**`{{Icon|Reinforce}}`

**SplashDamage**`{{Icon|SplashDamage}}`

**ImprovedTracking**`{{Icon|ImprovedTracking}}`

**CrewXP**`{{Icon|CrewXP}}`

**HullDamageElement**`{{Icon|HullDamageElement}}`

**UniversalDatacores**`{{Icon|UniversalDatacores}}`

**CombinedCapitalBattle**`{{Icon|CombinedCapitalBattle}}`

**RetrofitRecycling**`{{Icon|RetrofitRecycling}}`

**DefensivePlatingFocus**`{{Icon|DefensivePlatingFocus}}`

**AdaptationAcclimation**`{{Icon|AdaptationAcclimation}}`

**Base3**`{{Icon|Base3}}`

**AspectMastery**`{{Icon|AspectMastery}}`

**TurretPowerFocus**`{{Icon|TurretPowerFocus}}`

**Retrofit**`{{Icon|Retrofit}}`

**Challenge**`{{Icon|Challenge}}`

**SleeveGen**`{{Icon|SleeveGen}}`

**Fleet**`{{Icon|Fleet}}`

**ComputeCap**`{{Icon|ComputeCap}}`

**AlignmentGain**`{{Icon|AlignmentGain}}`

**Biosleeve**`{{Icon|Biosleeve}}`

**SingleResearch**`{{Icon|SingleResearch}}`

**KineticVolleyPower**`{{Icon|KineticVolleyPower}}`

**ScrapSpawnSpeed**`{{Icon|ScrapSpawnSpeed}}`

**ComputeThroughput**`{{Icon|ComputeThroughput}}`

**Veil**`{{Icon|Veil}}`

**EnemyStrengthReduction**`{{Icon|EnemyStrengthReduction}}`

**FocusedResearch**`{{Icon|FocusedResearch}}`

**RankPoints**`{{Icon|RankPoints}}`

**Research**`{{Icon|Research}}`

**WarpSpeedup**`{{Icon|WarpSpeedup}}`

**VeilFragment**`{{Icon|VeilFragment}}`

**QuickRecovery**`{{Icon|QuickRecovery}}`

**WarpCoefficient**`{{Icon|WarpCoefficient}}`

**RapidApproach**`{{Icon|RapidApproach}}`

**ShieldDurability**`{{Icon|ShieldDurability}}`

**DischargeSpeed**`{{Icon|DischargeSpeed}}`

**Snipe**`{{Icon|Snipe}}`

**Synth-siphon**`{{Icon|Synth-siphon}}`

**Synth**`{{Icon|Synth}}`

**OverkillEngineBoost**`{{Icon|OverkillEngineBoost}}`

**WarpCore**`{{Icon|WarpCore}}`

**MaterialImprovement**`{{Icon|MaterialImprovement}}`

**Versarite**`{{Icon|Versarite}}`

**AblativeShielding**`{{Icon|AblativeShielding}}`

**PowerMode**`{{Icon|PowerMode}}`

**CorvetteShieldMod**`{{Icon|CorvetteShieldMod}}`

**Salvage**`{{Icon|Salvage}}`

**Astrium**`{{Icon|Astrium}}`

**CapitalUtility**`{{Icon|CapitalUtility}}`

**RapidBuild**`{{Icon|RapidBuild}}`

**EmpMode**`{{Icon|EmpMode}}`

**FleetResources**`{{Icon|FleetResources}}`

**Base**`{{Icon|Base}}`

**AdvancedResources**`{{Icon|AdvancedResources}}`

**DatacoreMastery**`{{Icon|DatacoreMastery}}`

**Exploitation**`{{Icon|Exploitation}}`

**TierScalingReduction**`{{Icon|TierScalingReduction}}`

**ShardDropAmount**`{{Icon|ShardDropAmount}}`

**ShardSensor**`{{Icon|ShardSensor}}`

**RareVeil**`{{Icon|RareVeil}}`

**Base6**`{{Icon|Base6}}`

**EmpoweredMissiles**`{{Icon|EmpoweredMissiles}}`

**SingleAlienPotency**`{{Icon|SingleAlienPotency}}`

**ShieldBoostCooldown**`{{Icon|ShieldBoostCooldown}}`

**PriorityDamage**`{{Icon|PriorityDamage}}`

**DisciplinePotency**`{{Icon|DisciplinePotency}}`

**CorruptionCap**`{{Icon|CorruptionCap}}`

**DisciplineScaling**`{{Icon|DisciplineScaling}}`

**CapitalShield**`{{Icon|CapitalShield}}`

**GeneralPurpose**`{{Icon|GeneralPurpose}}`

**LaserBoost**`{{Icon|LaserBoost}}`

**RapidFire**`{{Icon|RapidFire}}`

**VoidPowerPenalty**`{{Icon|VoidPowerPenalty}}`

**PowerGenerator**`{{Icon|PowerGenerator}}`

**VoidRecuperator**`{{Icon|VoidRecuperator}}`

**ComputeLevels**`{{Icon|ComputeLevels}}`

**ScalingScalingDelay**`{{Icon|ScalingScalingDelay}}`

**LaserBoostDuration**`{{Icon|LaserBoostDuration}}`

**Fighter**`{{Icon|Fighter}}`

**SynthOutput**`{{Icon|SynthOutput}}`

**Pulverium**`{{Icon|Pulverium}}`

**Rank**`{{Icon|Rank}}`

**FighterSpeed**`{{Icon|FighterSpeed}}`

**SpecimenResearch**`{{Icon|SpecimenResearch}}`

**Base2**`{{Icon|Base2}}`

**DisciplineMastery**`{{Icon|DisciplineMastery}}`

**VoidMatter**`{{Icon|VoidMatter}}`

**Base-siphon**`{{Icon|Base-siphon}}`

**CondensedShields**`{{Icon|CondensedShields}}`

**VoidPower**`{{Icon|VoidPower}}`

**SpecimenReclamator**`{{Icon|SpecimenReclamator}}`

**TetherWarps**`{{Icon|TetherWarps}}`

**SupportiveRouting**`{{Icon|SupportiveRouting}}`

**CrewSkill**`{{Icon|CrewSkill}}`

**ShieldRegenRate**`{{Icon|ShieldRegenRate}}`

**KineticVolleyCooldown**`{{Icon|KineticVolleyCooldown}}`

**ExtraChain**`{{Icon|ExtraChain}}`

**ExtraCharge**`{{Icon|ExtraCharge}}`

**ArmorDamageElement**`{{Icon|ArmorDamageElement}}`

**FleetScrap**`{{Icon|FleetScrap}}`

**SiphoningBoost**`{{Icon|SiphoningBoost}}`

**ComputeSpeed**`{{Icon|ComputeSpeed}}`

**AutoKineticVolley**`{{Icon|AutoKineticVolley}}`

**Disruption**`{{Icon|Disruption}}`

**WarpSync**`{{Icon|WarpSync}}`

**Module**`{{Icon|Module}}`

**ExtraWarpCore**`{{Icon|ExtraWarpCore}}`

**Splicing**`{{Icon|Splicing}}`

**SpecResearch**`{{Icon|SpecResearch}}`

**Overdrive-siphon**`{{Icon|Overdrive-siphon}}`

**SingleSpecimenGain**`{{Icon|SingleSpecimenGain}}`

**Lock**`{{Icon|Lock}}`

**AlienPotency**`{{Icon|AlienPotency}}`

**Scrap**`{{Icon|Scrap}}`

**Base5**`{{Icon|Base5}}`

**RapidBarrage**`{{Icon|RapidBarrage}}`

**Yearium**`{{Icon|Yearium}}`

**BulkSleeves**`{{Icon|BulkSleeves}}`

**AutoLaserBoost**`{{Icon|AutoLaserBoost}}`

**TitanBattle**`{{Icon|TitanBattle}}`

**AdvancedResources-siphon**`{{Icon|AdvancedResources-siphon}}`

**ImprovedPowerConversion**`{{Icon|ImprovedPowerConversion}}`

**AcclimationCoefficient**`{{Icon|AcclimationCoefficient}}`

**ReactorBoostLevels**`{{Icon|ReactorBoostLevels}}`

**FireRateSynergy**`{{Icon|FireRateSynergy}}`

**Adaptation**`{{Icon|Adaptation}}`

**RapidRamp**`{{Icon|RapidRamp}}`

**StrataExpertiseGain**`{{Icon|StrataExpertiseGain}}`

**RangeSynergy**`{{Icon|RangeSynergy}}`

**DamageTradeoff**`{{Icon|DamageTradeoff}}`

**Specimen**`{{Icon|Specimen}}`

**EnergyVoid**`{{Icon|EnergyVoid}}`

**StrataGrowthMultiplier**`{{Icon|StrataGrowthMultiplier}}`

**Datacore**`{{Icon|Datacore}}`

**BigHitter**`{{Icon|BigHitter}}`

**StrataTickTime**`{{Icon|StrataTickTime}}`

**ShieldBoostDuration**`{{Icon|ShieldBoostDuration}}`

**ExploitationField**`{{Icon|ExploitationField}}`

**WarpEssence**`{{Icon|WarpEssence}}`

**ComputeScaling**`{{Icon|ComputeScaling}}`

**PristineArmor**`{{Icon|PristineArmor}}`

**CombatEnhancer**`{{Icon|CombatEnhancer}}`

**OffenseEfficiency**`{{Icon|OffenseEfficiency}}`

### Shards

**ResourceShard**`{{Icon|ResourceShard}}`

**SalvageShard**`{{Icon|SalvageShard}}`

**CapitalShard**`{{Icon|CapitalShard}}`

**CorruptionShard**`{{Icon|CorruptionShard}}`

**CrewShard**`{{Icon|CrewShard}}`

**SpecimenShard**`{{Icon|SpecimenShard}}`

**BattleShard**`{{Icon|BattleShard}}`

**VersatileShard**`{{Icon|VersatileShard}}`

**CapitalResearchShard**`{{Icon|CapitalResearchShard}}`

**DamageShard**`{{Icon|DamageShard}}`

**TitanShard**`{{Icon|TitanShard}}`

**ManifestShard**`{{Icon|ManifestShard}}`

**FlexShard**`{{Icon|FlexShard}}`

**PowerShard**`{{Icon|PowerShard}}`

**SynthShard**`{{Icon|SynthShard}}`

**MasteryShard**`{{Icon|MasteryShard}}`

**ProductionShard**`{{Icon|ProductionShard}}`

**FighterShard**`{{Icon|FighterShard}}`

**WarpShard**`{{Icon|WarpShard}}`

**ResearchShard**`{{Icon|ResearchShard}}`

**BaseShard**`{{Icon|BaseShard}}`

**OverdriveShard**`{{Icon|OverdriveShard}}`

**ComputeShard**`{{Icon|ComputeShard}}`

**StrataShard**`{{Icon|StrataShard}}`

### Synth Materials

**Booster**`{{Icon|Booster}}`

**GravityPlate**`{{Icon|GravityPlate}}`

**SuperAlloy**`{{Icon|SuperAlloy}}`

**MicroRod**`{{Icon|MicroRod}}`

**MicroHousing**`{{Icon|MicroHousing}}`

**VoidResistor**`{{Icon|VoidResistor}}`

**Regulator**`{{Icon|Regulator}}`

**Alloy**`{{Icon|Alloy}}`

**ReinforcedHousing**`{{Icon|ReinforcedHousing}}`

**NanoFluid**`{{Icon|NanoFluid}}`

**ExperimentalMaterial**`{{Icon|ExperimentalMaterial}}`

**StructuralMaterial**`{{Icon|StructuralMaterial}}`

**LiminalTincture**`{{Icon|LiminalTincture}}`

**CombinationMaterial**`{{Icon|CombinationMaterial}}`

**CombinationAlloy**`{{Icon|CombinationAlloy}}`

**FlexibleRod**`{{Icon|FlexibleRod}}`

**Stabilizer**`{{Icon|Stabilizer}}`

**GrowthPlating**`{{Icon|GrowthPlating}}`

**MachGear**`{{Icon|MachGear}}`

**Sensor**`{{Icon|Sensor}}`

**DenseContainer**`{{Icon|DenseContainer}}`

**ResistantRelay**`{{Icon|ResistantRelay}}`

**VeilRefractor**`{{Icon|VeilRefractor}}`

**VersatileMaterial**`{{Icon|VersatileMaterial}}`

**ConductiveAlloy**`{{Icon|ConductiveAlloy}}`

**Focuser**`{{Icon|Focuser}}`

**HardenedProcessor**`{{Icon|HardenedProcessor}}`

**JointMaterial**`{{Icon|JointMaterial}}`

**PotentSerum**`{{Icon|PotentSerum}}`

**ControlSurface**`{{Icon|ControlSurface}}`

**VoidCulture**`{{Icon|VoidCulture}}`

**CryogenicModulator**`{{Icon|CryogenicModulator}}`

**Circuitry**`{{Icon|Circuitry}}`

**AutomationChip**`{{Icon|AutomationChip}}`

**SuperMaterial**`{{Icon|SuperMaterial}}`

**MassiveStabilizer**`{{Icon|MassiveStabilizer}}`

**Processor**`{{Icon|Processor}}`

**Serum**`{{Icon|Serum}}`

**SuperconductiveRod**`{{Icon|SuperconductiveRod}}`

**Relay**`{{Icon|Relay}}`

### Achievement Exclusive

**DestroyFleetEnemies**`{{Icon|DestroyFleetEnemies}}`

**Speedrun**`{{Icon|Speedrun}}`

**TitanArrayShots**`{{Icon|TitanArrayShots}}`

**CompleteChallenges**`{{Icon|CompleteChallenges}}`

**UTClearStage**`{{Icon|UTClearStage}}`

**TierUpCompute**`{{Icon|TierUpCompute}}`

**BreakCapitalPart**`{{Icon|BreakCapitalPart}}`

**DisableCapital**`{{Icon|DisableCapital}}`

**MaxShards**`{{Icon|MaxShards}}`

**Galaxy**`{{Icon|Galaxy}}`

**SustainPowerLevels**`{{Icon|SustainPowerLevels}}`

**Spaceversary**`{{Icon|Spaceversary}}`

**BasicShip**`{{Icon|BasicShip}}`

**FleetVictories**`{{Icon|FleetVictories}}`

**FinalBattle**`{{Icon|FinalBattle}}`

**EmergencyRetreat**`{{Icon|EmergencyRetreat}}`

**CompleteWarps**`{{Icon|CompleteWarps}}`

**Iterations**`{{Icon|Iterations}}`

**ClearUniqueSectors**`{{Icon|ClearUniqueSectors}}`

**Discharge**`{{Icon|Discharge}}`

**FleetNodes**`{{Icon|FleetNodes}}`

**UTExtreme**`{{Icon|UTExtreme}}`

**MEOResearch**`{{Icon|MEOResearch}}`

**LoseFighter**`{{Icon|LoseFighter}}`

**UTGalaxy**`{{Icon|UTGalaxy}}`

**SynthInfinite**`{{Icon|SynthInfinite}}`

**ReachSector**`{{Icon|ReachSector}}`

**DestroyEnemies**`{{Icon|DestroyEnemies}}`

**Secret**`{{Icon|Secret}}`

**ColossalDestruction**`{{Icon|ColossalDestruction}}`

**CapitalResearch**`{{Icon|CapitalResearch}}`

**Tasks**`{{Icon|Tasks}}`

### Specimen & Alien Mats

**Wraithtex**`{{Icon|Wraithtex}}`

**Cytovault**`{{Icon|Cytovault}}`

**Engenome**`{{Icon|Engenome}}`

**VerdantexOre**`{{Icon|VerdantexOre}}`

**Cryospindle**`{{Icon|Cryospindle}}`

**Neurogelid**`{{Icon|Neurogelid}}`

**Evolucyst**`{{Icon|Evolucyst}}`

**Memnolith**`{{Icon|Memnolith}}`

**Heliogenitor**`{{Icon|Heliogenitor}}`

**PlasmonDistillation**`{{Icon|PlasmonDistillation}}`

**XyltaldarFiber**`{{Icon|XyltaldarFiber}}`

**WraithquantCompound**`{{Icon|WraithquantCompound}}`

**Yttaldar**`{{Icon|Yttaldar}}`

**Zephyrion**`{{Icon|Zephyrion}}`

**Phagemesh**`{{Icon|Phagemesh}}`

**Integrator**`{{Icon|Integrator}}`

**YtthyrionAlloy**`{{Icon|YtthyrionAlloy}}`

**Verdanix**`{{Icon|Verdanix}}`

**Xyloquant**`{{Icon|Xyloquant}}`

**RefinedPlasmon**`{{Icon|RefinedPlasmon}}`

**Spindlecore**`{{Icon|Spindlecore}}`

**Concentrate**`{{Icon|Concentrate}}`

**ZephdanixCrystal**`{{Icon|ZephdanixCrystal}}`

### Base Tiles

**Materials**`{{Icon|Materials}}`

**Parts**`{{Icon|Parts}}`

**Components**`{{Icon|Components}}`

**BaseBooster**`{{Icon|BaseBooster}}`

**DoubleBooster**`{{Icon|DoubleBooster}}`

**DrainReducer**`{{Icon|DrainReducer}}`

**MatsBooster**`{{Icon|MatsBooster}}`

**PartsBooster**`{{Icon|PartsBooster}}`

**CompsBooster**`{{Icon|CompsBooster}}`

### Enemies

**Fighter**`{{Enemy|Fighter}}`

**Skirmisher**`{{Enemy|Skirmisher}}`

**Sniper**`{{Enemy|Sniper}}`

**Juggernaut**`{{Enemy|Juggernaut}}`

**Frigate**`{{Enemy|Frigate}}`

**Gatling**`{{Enemy|Gatling}}`

**Missiles**`{{Enemy|Missiles}}`

**Bulwark**`{{Enemy|Bulwark}}`

**Capital**`{{Enemy|Capital}}`

**Veiled**`{{Enemy|Veiled}}`

**Rare Veiled**`{{Enemy|Veiled|Rare}}`

### Wiki & UI Icons

**ArrowUp**`{{Icon|ArrowUp}}`

**ArrowDown**`{{Icon|ArrowDown}}`

**ArrowRight**`{{Icon|ArrowRight}}`

**ArrowLeft**`{{Icon|ArrowLeft}}`

**UISalvage**`{{Icon|UISalvage}}`

**UIVoidMatter**`{{Icon|UIVoidMatter}}`