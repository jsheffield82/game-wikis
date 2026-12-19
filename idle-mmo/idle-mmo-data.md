# IdleMMO — Raw Reference Data

Scraped from [wiki.idle-mmo.com](https://wiki.idle-mmo.com/) 2026-08-02, page by
page via WebFetch (no JSON data endpoint exists for this game, unlike
Scapewatch). Content below is condensed/paraphrased by the fetch tool's
summarizer, not always verbatim quotes — treat specific numbers as
accurate but re-check the live wiki page (linked per section) before
relying on anything financially/time-critical, since patch versions are
cited inline where the wiki gave one (e.g. "as of 0.42.0-PB").

Lore (Civilizations, Bestiary, Artifacts, Concepts, NPCs, World) was
skipped — flavor text, not mechanically relevant. See
[/lore/overview](https://wiki.idle-mmo.com/lore/overview) if wanted later.

---

## Getting Started

[wiki.idle-mmo.com/getting-started/introduction](https://wiki.idle-mmo.com/getting-started/introduction)

- Core loop: start an idle action (mining, fishing, crafting, battling) →
  runs passively while you're away.
- Idle window: **6h default**, **8h with membership** (main character; alts
  get less, see Membership below).
- 5-step new-player tutorial: mine coal → sell half for starter gold → buy
  bait, fish cod → cook raw fish (using coal) → battle rabbits with
  healing food.
- Progression path: world exploration → alt characters → dungeons → world
  bosses → membership → tool upgrades → guilds.

---

## Character

### Classes — [/character/classes](https://wiki.idle-mmo.com/character/classes)

Change class via **Metamorphite** item; class change locked to **once per
14 days**. Only **3 characters with market access** can idle simultaneously
per account (Cursed/Banished don't count toward this limit since they
lack market access).

**Combat classes:**
| Class | Effects |
|---|---|
| Warrior | +10% Strength EXP, +5% Battle EXP, +5% Hunting Efficiency; talents @ Combat Lv 10/35/70 |
| Shadowblade | +5% Speed EXP, +10% Hunting Efficiency, +5% Battle EXP; crit/agility talents |
| Ranger | +7% Dexterity EXP, +8% Hunting Efficiency, +5% Battle EXP; ranged talents |
| Beastmaster | +10% Pet Mastery EXP, +10% Pet EXP (pet-dependent fighter) |

**Skill classes** (Miner, Angler, Chef, Lumberjack, Smelter): +10%
Efficiency and +10% EXP for their respective skill, no battle talents.

**Locked/challenge classes:**
- **Banished** — no market access; 50% discount on teleport costs
- **Forsaken** — -50% Skill/Battle/Dungeon EXP
- **Cursed** — Banished + Forsaken combined (hardest mode)

### Stats — [/character/stats](https://wiki.idle-mmo.com/character/stats)

Primary stats each add **2.4 per level** to a derived stat:
| Primary | Derived |
|---|---|
| Strength | Attack Power |
| Defence | Protection |
| Speed | Agility |
| Dexterity | Accuracy |

Other combat stats: Critical Chance (crit probability), Critical Damage
(bonus crit dmg), Movement Speed (travel/hunt speed, boosted by pet
leveling + equipment), Damage (flat bonus added post-formula — e.g. 54
base dmg + 15 Damage stat = 69 final).

### Effects — [/character/effects](https://wiki.idle-mmo.com/character/effects)

Permanent (membership/class) vs Temporary (potions, fatigue) modifiers.
Effects **sum** (+80% + -20% = +60% net); opposing effects can fully
cancel (+50% + -50% = 0%).

**Efficiency formula:** `Final Value = Initial Value / ((Efficiency% + 100) / 100)`
- 100% efficiency = 2x speed (half duration)
- 300% efficiency = 4x speed

**Magic Find**: raises item-quality odds; if summed drop rates exceed
100%, the system trims starting with the most common items first
(doesn't show in the loot-chance UI).

Exhaustion system was **removed as of v0.38.0-PB**.

### Membership — [/character/membership](https://wiki.idle-mmo.com/character/membership)

| Benefit | Value |
|---|---|
| Idle time | 180min → 240min base; main char up to 8h, alts up to 4h |
| Tokens | 200 on first sub, 100/month on the 15th |
| EXP boost | +15% (excludes Village Mastery) |
| Efficiency boost | +10% on skills |
| Ascension points | 10 (vs 8), regen every 6h (vs 10h) |
| Inventory | +7 slots |
| Friends list | 2x capacity |
| Badges equipped | 3 (vs 1) |
| Bio limit | 2,500 chars (vs 1,000) |
| Market tax | reduced |
| Trade fee | 10% (vs 13%) |
| Mail cost | -30% |
| Market listings/orders | 25 (vs 10) each |
| Pet slots | +7 |
| Streak magic find cap | 10% at 100-day streak (vs 5% cap for f2p) |

### Daily Reward — [/character/daily-reward](https://wiki.idle-mmo.com/character/daily-reward)

- Resets **12:00 UTC** daily; 60-day reward cycle, escalating value.
- **Streak** ≠ cycle day — miss a day, streak resets to 0, but cycle day
  keeps advancing.
- Streak magic find (battles/dungeons/world bosses), **not stacking**
  (newest milestone replaces prior):
  | Streak days | Bonus |
  |---|---|
  | 10 | 1% |
  | 20 | 2% |
  | 30 | 3% |
  | 40 | 4% |
  | 50 | 5% |
  | 60–100 (members only) | 6–10% |
- Lost streak recoverable within **48h** for **300 tokens**; after that,
  gone for good.

---

## Skills

### Overview — [/skills/overview](https://wiki.idle-mmo.com/skills/overview)

**Core gathering/crafting skills**: Woodcutting, Mining, Fishing, Alchemy,
Smelting, Cooking, Forge.

**Mastery skills** (level via engagement, not direct action): Hunting
Mastery, Guild Mastery, Combat, Dungeoneering, Bartering, Pet Mastery,
Shadow Mastery, plus campaign-specific (Yule/Springtide/Lunar Mastery).

**Ascension**: past level 100, every **1,000,000 XP** = +1 Ascension
Level, up to Lv 500. Ascension Points (max 8, or 10 w/ membership) regen
every 6–10h, spent to activate temporary passive perks — max **5 perks
active simultaneously** across eligible skills.

### Construction (Houses) — [/skills/construction](https://wiki.idle-mmo.com/skills/construction)

- Foundation: **25,000 gold**, **6h** build time, permanently tied to its
  location.
- Bonuses apply only at the house's location, unless you build a **Remote
  Conduit** component (makes them global).
- Component decay: **45 days** (f2p) / **60 days** (members) to 0%
  condition; degraded/repairing components give no bonus.
- **Guest Quarters** (I/II/III = 1/2/3 guest slots) let other characters
  use your house's bonuses without building their own — full bonus, but
  no access to components under repair. Cursed/Banished can't be guests
  (no market/trade access).
- Materials scale Clay/Sand (Lv 1) → Strong Beam (Lv 75).
- Components: skill-specific idle-time boosters (Lumber Store, Ore
  Cellar, Training Grounds, etc. — +30min to +4h per tier) plus Remote
  Conduit and Pet Quarters.

### Meditation — [/skills/meditation](https://wiki.idle-mmo.com/skills/meditation)

- Passive time-based skill: **0.8 XP/sec** while meditating.
- **Guidance Scrolls** (unlock Lv 35): needs a "Blank Scroll" consumable,
  60min to write, generates 0.1 XP/sec while writing. Can't write for
  yourself/alts; Banished/Cursed can't write them.
- Scroll bonus scales 1–15% (exponential: normalize level 0–1, exponent
  3.5, scale to 1–15%) — either (a) EXP boost for primary skills/combat/
  hunting/guild mastery, or (b) magic find for battles/dungeons/world
  bosses.
- Lv 100 ("Enlightenment") = cosmetic ethereal aura on profile.
- Optional ambient sounds (rain/snow/fire/thunder).

### Village Mastery — [/skills/village-mastery](https://wiki.idle-mmo.com/skills/village-mastery)

Build/run a personal village producing **Village Resources (VR)**, spent
on construction, repairs, warfare, and gold conversion.

**Loop**: build dwellings → food buildings (keep happiness up) → staff
gathering houses with citizens → collect passive VR → reinvest.

**VR sources**:
- Manual gather: 25 VR/click, 5s cooldown (upgradeable)
- Gathering buildings: 125–4,000 VR/min by tier
- Citizen Tax: 0–30% rate, scales with happiness
- Trade Depot: converts logs/ores/bars/materials → VR
- Warfare: win = VR gain, loss = VR cost

**XP**: manual gather = 1 XP/10 VR; passive/tax collection = 1 XP/25 VR.
Village Mastery XP is **not** affected by EXP boosts.

**Upgrade cap**: 7 slots at Lv 1 → 30 slots at Lv 99 (Foundation/base
buildings excluded from the cap).

**Buildings**:
| Category | Function | Notes |
|---|---|---|
| Gathering Houses | passive VR | 125–4,000 VR/min |
| Storehouses | VR cap | 625,000 base → 135M+ upgraded |
| Dwellings | citizen housing | 2–32 citizens/building |
| Food Buildings | citizen support (1:1) | no decay |
| Attack Buildings | warfare offense | cost VR + citizens |
| Defence Buildings | warfare defense | reduce attacker gains |
| Scout / Anti-Scout | intel / counter-intel | affects attack/defence effectiveness |

**Citizens**: 1 food/citizen; building output scales 0–100% with staffing
%. Happiness recovery +2/hr under target, -4/hr over.

**Happiness**: target set by food ratio + tax rate (10%→90, 20%→70,
30%→25 target happiness); floor 25 happiness, buildings floor at 25%
efficiency. War start -5, victory +12, defeat -5.

**Condition/repair**: 45-day (f2p) / 60-day (member) decay cycle; <80%
condition = output penalty; food/dwellings/upgrades exempt.

**VR → gold**: 1g/1,350 VR (standard), 1g/1,150 VR (member); large recent
sales tank the rate (worst tier 1g/40,500 VR); sales total halves every
~36h.

**Trade Depot**: base value ≈ item gold value × 513, multiplier 25–100%
based on recent trading; daily cap 5,000–15,000 gold value/character
(scales with Village Mastery level); max 100,000 items/request.

**Warfare**: min 30 days in a village before leaving; 1 active war/village
at a time; war lasts 3–12h; up to 5 NPC targets (24h expiry, 4 difficulty
tiers) or PvP villages. Protected reserve = 2.5% of defender storage.
Weak-target penalty floors loot at 25%. Scout reports expire in 30min.

**Priority order** (per wiki): food → happiness → storage → gathering
buildings → manual-gather upgrade → repairs → scout/anti-scout → attack/
defence (only if affordable long-term).

---

## Combat

### Battling — [/combat/battling](https://wiki.idle-mmo.com/combat/battling)

- Stack up to **6 enemies** per battle; runs until you're defeated, all
  enemies defeated, or idle time cap hit.
- Effective HP = base HP + (food qty × HP/item); weakest food consumed
  first (not guaranteed); unused food returns to inventory if battle ends
  early.
- **Stances** (locked in at battle start): Balanced (even XP split),
  Offensive/Defensive/Agile/Dexterous (single-stat focus).
- **Enemy scaling** (experimental, members only, Combat Lv 80+): Lv 80–99
  = toggle to current level; Lv 100+ = slider up to Lv 150. Magic find
  +0–40% based on level-difference scaled.
- Hard floors: min 3s/enemy, min 1 damage taken/battle.

### Dungeons — [/combat/dungeons](https://wiki.idle-mmo.com/combat/dungeons)

- Entry requires combat stats ≥ **70% of dungeon difficulty** (e.g. 1,500
  difficulty needs 1,050 combat stats = Attack Power+Protection+Agility+
  Accuracy).
- Difficulty also scales health loss and (if stats exceed difficulty by
  >30%) grants bonus magic find.
- Completion = permanent magic find bonus (e.g. +1%/dungeon), stacks
  across all completed dungeons.
- **Chaining**: can auto-repeat up to idle-time cap, but only if a single
  run doesn't cost too much HP (a 60%-HP-cost run can't chain — 2nd run
  would be fatal).
- Dungeons past Lv 70 drop shards → Dragon Soul Stones, Essence Crystals,
  Potions.

### Hunting — [/combat/hunting](https://wiki.idle-mmo.com/combat/hunting)

- Finds enemies before you can battle them. Driven by **Hunting Mastery**
  (max duration + discovery rate) and **Movement Speed** (discovery
  rate).
- Max hunt duration = idle time cap (8h for membership mains).
- Spawn formula: `Enemies/sec = 0.03 (base) × scaling factor(level, movement speed)`.
- Weather can help or hurt hunt speed (see Weather below).
- Cancel early = prorated rewards (e.g. 200 enemies over 100min, cancel
  at 50min = credit for 100 enemies).
- Resuming continues from prior progress.
- **Enemy decay**: undiscovered enemies flee over time — 10% (Lv 1) down
  to 2.5% (Lv 100) every 4h.
- **Power Hunting**: optional bonus mode, 2–5min, 4–25 XP, 12h cooldown
  (10h members).
- Restrictions: can only hunt enemies at your combat level; pets no
  longer hunt for you (removed v0.23.0); no hard enemy-count cap, decay
  replaces it (v0.23.5+).

### Weather — [/combat/weather](https://wiki.idle-mmo.com/combat/weather)

Affects hunting, fishing, woodcutting, mining, construction, battles,
dungeons, world bosses. General pattern: **efficiency loss trades for XP
gain** (harsher weather = bigger penalty + bigger XP bonus).

| Weather | Effect |
|---|---|
| Clear | +10% hunt/fishing/woodcutting, +5% mining/construction |
| Overcast | none listed |
| Rain | -5% hunt/woodcutting/mining/construction; +10% mastery/woodcutting/fishing/mining/construction XP |
| Fog | -10% hunt/fishing/woodcutting; +25% hunting mastery XP, +20% fishing/woodcutting XP |
| Storm | -15% to -20% efficiency; +35–40% gathering XP |
| Magic Storm | +25% battle magic find, +20% dungeon/world boss magic find (no efficiency effect) |
| Windy | +15% hunting; fishing/woodcutting penalty offset by XP |
| Snow / Heatwave | same penalty↔XP tradeoff pattern; Heatwave hits mining hardest (-15%) |

### World Bosses — [/combat/world-bosses](https://wiki.idle-mmo.com/combat/world-bosses)

- Collaborative fights across Solaris Isle. Queue opens **2h before
  start**, closes once the fight begins.
- Main reward = **Pet Eggs** (primary way to get pets).
- 11 standard bosses, Lv 1 ("Isadora", 800 XP, 600s fight, 8h respawn)
  through Lv 95 ("Thal'guth", 12,000 XP, 1,700s fight, 18h respawn).
  Respawn cooldown scales with difficulty.
- All standard bosses drop a Chest of Upgrades + 2 unique pet eggs;
  Thal'guth (top tier) also drops a Dragon Soulstone.
- 7 seasonal bosses (Yule Fest, Springtide Fair, Moonlit Festival, Eve of
  Shadows): Lv 10 variant = 500 XP, Lv 60 variant = 3,000 XP.

---

## Pets

### Overview — [/pets/overview](https://wiki.idle-mmo.com/pets/overview)

- Only **1 pet equipped at a time**; equipping adds all its current stats
  to your character (attack, protection, agility, accuracy, movement
  speed, health, stamina).
- Pet Mastery adds up to +20% pet stats at Lv 100 (starts at Lv 44 = +1%).
- 3 pet activities: Battling, Hunting, Sleeping.
- **Evolution**: up to 5 stages, +5%/stage to a chosen stat (stacks to
  +25% at stage 5); resets pet to level 1 but keeps evolution bonuses.
- Stamina only regens while **sleeping** — no passive regen during combat
  or idle activity. Higher pet quality = more stamina-efficient; rotate
  multiple pets to keep something always active.
- Pets stay at their activity location — teleporting a pet costs 1/10th
  of your own teleport cost to that location.

### Pet Battling — [/pets/battling](https://wiki.idle-mmo.com/pets/battling)

Location gated by pet level:
| Pet Lv | Location |
|---|---|
| 1 | Bluebell Forest |
| 8 | Whispering Woods |
| 18 | Eldoria |
| 32 | Crystal Caverns |
| 48 | Skyreach Peak |
| 60 | Enchanted Oasis |
| 70 | Floating Gardens of Aetheria |
| 78 | Celestial Observatory |
| 92 | Isle of Whispers |

- Pets return to their fight location — plan travel to retrieve them.
- XP rate by enemy level (not pet level): Lv 1 = 0.3 XP/s, Lv 50 ≈
  1.15 XP/s, Lv 100 = 2.5 XP/s.
- **Pet Mastery scaling**: loot chance 2.5% (Lv 1) → 10% (Lv 100);
  concurrent battles 2 (Lv 1) → 10 (Lv 100), +1 per level; pet stat bonus
  0% → 20%.
- Stamina drain/sec by quality: Standard 0.0065, Refined 0.00475, Premium
  0.004, Epic 0.00375, Legendary 0.003375, Mythic 0.0025.
- Difficulty ratio = avg enemy level ÷ pet level, clamped 0.75–3.3,
  multiplier 0.75x–2.5x.
- Battle duration: `base_sec = (5.65 × current health) + [15 × (total power - 3.9 × avg enemy level)]`;
  `battle_ms = 8000 + base_sec × 1000`; `stamina used = ceil(base_sec × drain/sec)`.
- Time/enemy by pet level: Lv 1 = 75s, Lv 25 = 72s, Lv 50 = 69s, Lv 75 =
  67s, Lv 100 = 65s.

### Pet Hunting — [/pets/hunting](https://wiki.idle-mmo.com/pets/hunting)

- Hands-off pet XP + enemy stacks; needs pet awake/hatched, not busy,
  same location as you, area has enemies, HP+stamina > 0, enemies ≤ pet
  level.
- Hunt slot cap: 2 → 10, scales with Pet Mastery level (same curve as
  battling).
- Stamina drain/sec by quality: Standard 0.025 → Mythic 0.010. Difficulty
  multiplier: 60% (much weaker enemy) to 220% (much stronger).
- Duration = stamina ÷ drain rate, min 10s.
- Discovery speed = 70% weight agility (normalized, boundary 120) + 30%
  weight movement speed (boundary 100); theoretical range 86s (maxed) to
  240s (minimal) per encounter.
- XP: 0.3–2.0 XP/s based on enemy level. Ending early forfeits unprocessed
  loot.

### Pet Sleeping — [/pets/sleeping](https://wiki.idle-mmo.com/pets/sleeping)

- Requires: not battling/hunting/incubating/listed, unequipped,
  happiness+hunger above danger threshold.
- Recovery/sec scales with Pet Mastery level (Lv1 → Lv100 range shown):
  | Quality | HP/s | Stamina/s |
  |---|---|---|
  | Standard | 0.01→0.04 | 0.005→0.008 |
  | Refined | 0.02→0.05 | 0.006→0.009 |
  | Premium | 0.03→0.06 | 0.007→0.011 |
  | Epic | 0.04→0.07 | 0.0075→0.012 |
  | Legendary | 0.045→0.08 | 0.008→0.013 |
  | Mythic | 0.05→0.09 | 0.0085→0.0145 |
- Sleep ends when the **longer** of (HP recovery time, stamina recovery
  time) finishes. Waking early keeps partial progress.

### Companion Exchange — [/pets/companion-exchange](https://wiki.idle-mmo.com/pets/companion-exchange)

- Player-to-player pet market (gold). Max **20 active listings**/character.
- Listing requires: hatched, awake, idle (not battling/hunting/sleeping),
  unequipped, not incubating, at your current location. Account-bound
  pets can't be listed.
- Min price scales with level+evolution, up to **5x base price** at max
  level + evolution stage 5.
- Listing/delisting free. Seller tax: 15% (f2p) / 12% (member) — i.e.
  85%/88% payout. Buyer pays full listed price; gold reserved from buyer
  on purchase confirmation.
- Bought pets transfer instantly, full stats intact, but spawn at the
  **seller's** location.
- Listings expire after **90 days** unsold.

---

## Items

### Equipment — [/items/equipment](https://wiki.idle-mmo.com/items/equipment)

- Only way to boost character stats. Type-specific gear (e.g. pickaxes
  for mining, swords for combat).
- Power = quality × level. Upgrade via **Upgrade Stones**; upgrade time
  increases per tier; Mythic gear additionally needs **Dragon
  Soulstones**.
- Not enemy drops — crafted from recipes (earned via dungeons, or bought/
  sold on market as recipes or finished items).
- Upgrade tier limits: Standard/Refined = 5, Premium/Epic = 10,
  Legendary = 12–16 (item-dependent), Mythic = 17–35 (item-dependent).

### Item Types — [/items/item-types](https://wiki.idle-mmo.com/items/item-types)

31 categories total. Highlights:
- **Weapons**: Swords/Daggers (Attack Power, Agility, Accuracy, Crit
  Damage); Bows (same + Hunting Efficiency, unique to bows).
- **Armor**: Helmets/Chestplates/Gauntlets/Shields/Greaves/Boots — all
  give Protection/Agility/Accuracy; Chestplates add Crit Chance; Boots
  add Movement Speed.
- **Gatherables**: Logs (Woodcutting→Forge), Fish (Fishing→food), Ore
  (Mining→Smelting→bars), Crafting Materials (enemy loot).
- **Consumables**: Food (HP for character+pet); Potions (time-limited,
  e.g. Battle Potion = +hunt efficiency for 30min); Essence Crystals
  (use-based not time-based — persists until an action completes).
- **Other**: Pet Eggs (world boss drops, incubate), Recipes (unlock
  forging, some limited-use), Upgrade Stones, Campaign Items (seasonal
  currency), Chests, Tokens (skins/backgrounds/shrine), Membership,
  Skins.

### Qualities — [/items/qualities](https://wiki.idle-mmo.com/items/qualities)

Tier order (low→high): **Standard < Refined < Premium < Epic < Legendary
< Mythic**, plus a separate **Unique** tier (event/achievement-only,
outside the normal progression — not obtainable through regular
gameplay).

Quality ≠ rarity — rarity also depends on item type/abundance (a Refined
Pet Egg can be rarer than an Epic Sword). Check an item's "circulation"
on its inspection page for actual rarity.

---

## Economy & Trading

### Market — [/economy-and-trading/market](https://wiki.idle-mmo.com/economy-and-trading/market)

- **Listings**: direct sell, expire after 90 days unsold.
- **Purchase Orders**: request an item; system auto-matches new listings
  to open orders. As of **v0.42.0-PB**, players can no longer manually
  fulfill orders directly — matching is automatic only.
- Order fees: base 15% (f2p) / 12% (member), **not refunded** if the
  order expires unfulfilled, plus a duration-based fee (f2p: 12–48h
  durations, 0–2% extra; member: 12h–14d durations, 0–8% extra).
- Combined listing+order cap: 10 (f2p) / 25 (member). Alt characters need
  **level 150+** to access the market at all.

### Merchants — [/economy-and-trading/merchants](https://wiki.idle-mmo.com/economy-and-trading/merchants)

**Shards** currency (from high-level dungeons etc., not purchasable)
spend at Legacy Vault + Celestial Exchange only.

| Merchant | NPC | Sells |
|---|---|---|
| Mirror & Mantle | Ella | Character Skins |
| Backdrop Bazaar | Elfina | Background Skins |
| Satchel & Co | Feron | Character/Inventory/Pet/Bank slots |
| General Goods | Melriel | Bait, Metamorphite, Namestone, Blank Scroll, skill tools, empty vials/crystals |
| Crest Forge | Ankhotep | Guild Icons (leader-only; reset on leadership transfer) |
| Celestial Exchange | Sapphire | Dragon Soulstones, Potions, Essence Crystals (Shards) |
| Legacy Vault | Lilith Vane | Pets, Character/Background Skins, campaign items >12mo old (Shards) |

### Trading — [/economy-and-trading/trading](https://wiki.idle-mmo.com/economy-and-trading/trading)

- Direct P2P item/gold transfer via a character's profile → Trades → New
  Trade.
- Fee: 13% (f2p) / 10% (member) + flat 10 gold base, charged only on what
  *you* add to the offer (recipient adding nothing pays no fee).
- Pets need minimum-value coverage on the receiving side (anti-Companion-
  Exchange-bypass measure). Untradeable pets: Unique quality, currently
  battling/hunting/sleeping, active companion, listed on Exchange, or
  incubating.
- Trades are **irreversible**. Max 10 unique items/trade. Max 10 pending
  trades before you must resolve one. Alts need level 150+ total. Trade
  history inaccessible after 3 months.

---

## Guilds

### Overview — [/guilds/overview](https://wiki.idle-mmo.com/guilds/overview)

- Currency: **Marks**, earned via challenges (1/challenge; 4 to refresh
  one).
- Member cap scales with guild level: Lv 1 = 20, Lv 35 = 21, ..., Lv 100
  = 25.
- 5 ranks (Recruit → Leader); Recruits can't use Armoury/Conquest; only
  Leader can disband/banish.
- **Stockpile**: one-way resource pool funding guild hall upkeep;
  trade-locked characters (Banished/Cursed) can't contribute.
- **Banished guild**: leader can irreversibly restrict membership to
  trade-locked classes only.
- 24h cooldown between guild joins.

### Guild Hall — [/guilds/guild-hall](https://wiki.idle-mmo.com/guilds/guild-hall)

Requires guild **Lv 10+** to build. 1 free component slot on creation;
more slots cost resources. Components decay 100%→0% over **80 days**;
repairable at ≤80% condition; inaccessible while repairing.

| Component | Guild Lv | Marks | Feature |
|---|---|---|---|
| Foundation | 10 | 10 | base, no repairs |
| Slot | — | 10 | +1 component capacity, no repairs |
| Unity Seal | 15 | 10 | custom 3-letter guild tag |
| Mission Table | 25 | 10 | auto-generates challenges |
| Raid Planner | 40 | 10 | schedule ≤10 raids, 1mo ahead |
| Conquest Banner | 50 | 10 | required for Conquest |
| Teleportation Beacon | 60 | 10 | reduced/free teleport by mastery |
| Energizing Pool | 70 | 15 | 3h boost, 1–15% by mastery, 5 Marks/activation |

Resources: various logs (Oak/Birch/Spruce/Maple/Yew/Banyan/Mahogany/
Mystical/Willow) + bars (Copper/Steel/Iron/Lead/Chromite/Mercury/Uranium/
Mystic) in varying quantities per component.

### Armoury — [/guilds/armoury](https://wiki.idle-mmo.com/guilds/armoury)

Build: guild **Lv 60**, **10 Marks**, 10,000 each of Birch/Willow/Copper/
Mercury/Uranium logs+bars, 12,500 Mystical Logs, 7,500 Mystic Bars.

| Item | Cost | Effect | Duration |
|---|---|---|---|
| Trebuchet | 1 Mark | +10% Combat XP | 3h |
| Battering Ram | 1 Mark | +10 Combat XP/enemy | 3h |
| Explosive Keg | 1 Mark | +10% Attack Power | 3h |
| Scorpion | 1 Mark | +50 flat Attack Power | 3h |
| Medical Kit | 1 Mark | +10% Defence XP | 3h |
| Medical Tent | 1 Mark | +50 flat Protection | 3h |

Each item type has its own 1h cooldown after purchase; can't reuse the
*same* weapon until it expires, but different weapons stack.

### Challenges — [/guilds/challenges](https://wiki.idle-mmo.com/guilds/challenges)

- 24h duration; e.g. "contribute N of item X."
- Reward: 2 XP per item contributed (per contributor, regardless of full
  completion).
- Max active challenges scales with guild level: Lv 1 = 5, Lv 25 = 6, Lv
  40 = 7, Lv 60 = 8, Lv 85 = 9, Lv 100 = 10.
- Higher-rank members can refresh a too-hard challenge free; refreshes
  available scale 1 (Lv 1) → 4 (Lv 100).

### Conquest — [/guilds/conquest](https://wiki.idle-mmo.com/guilds/conquest)

- Needs Conquest Banner component. Guild EXP = **5% of player EXP** from
  kills (e.g. 150,000 player XP from 1,200 goblins → 7,500 guild XP),
  calculated per-enemy and rounded down. Player buffs/potions still boost
  guild EXP; negative class effects don't reduce the guild's minimum
  share.
- Assaults run in **1h waves**, 1 Mark/wave.
- Season ranking: **top 10 guilds** per location become that location's
  rulers next season, earning tiered bonuses (+15% primary skill EXP for
  1st, down to +2% for 8th–10th) across skill/dungeon/world boss/combat/
  hunting EXP.
- Individual rewards: Shards by leaderboard rank (separate EXP-contrib and
  kill-count boards), 20,000 Shards (1st EXP) down to 250 Shards (11th–
  25th kills).

### Raids — [/guilds/raids](https://wiki.idle-mmo.com/guilds/raids)

- Leader/high-rank sets up a lobby; raid auto-starts when the timer
  expires. Guild XP scales with participant count.
- Participants earn Combat XP + Guild Mastery XP on completion.
- Higher-tier raids take longer but pay more (per participant and per
  second).
- Leaving early **forfeits your reward** and reduces the guild's total
  take too.

### Seasons — [/guilds/seasons](https://wiki.idle-mmo.com/guilds/seasons)

- 60-day guild competition, ranked purely by EXP earned in the window.
- Top 25 all get the **same** reward: 20 Marks (flat, as of v0.35.2-PB —
  previously tiered). 26th+ gets nothing. Rewards can take up to 6h to
  distribute after season end. Future seasons planned to add more reward
  types.

---

## Fandom Wiki Supplement

Additional data from the community-run
[idlemmo.fandom.com](https://idlemmo.fandom.com/wiki/IdleMMO_Wiki)
(2026-08-02) — fills gaps the official wiki's mechanics pages don't cover
(concrete numbers/tables instead of formulas). The fandom wiki is mostly a
stub (Skills/Enemies/Campaigns pages are empty placeholders or bare name
lists — not scraped), but four pages had real, useful tables:

### Class Talent Trees — [/wiki/Classes](https://idlemmo.fandom.com/wiki/Classes)

Fills in the specific talents the official wiki only summarized as
"talents unlock at Combat Lv 10/35/70":

| Class | Lv 10 Talent | Lv 35 Talent | Lv 70 Talent |
|---|---|---|---|
| Warrior | Mighty Strike: +2 damage | Rampage: +10 crit attack | Shield Wall: +40 protection |
| Shadowblade | Backstab: +2% crit chance | Shadow Piercer: +10% crit damage | Shadow's Veil: +40 agility |
| Ranger | Piercing Shot: +2 base damage | Eagle's Eye: +3% crit chance | Nature's Aid: +10% crit damage |

Forsaken/Cursed have **no battle talents** at all (confirms official
wiki). Miner/Angler/Chef/Lumberjack are flat +10%/+10% efficiency/EXP,
no talent tree, as previously documented.

### Dungeon List — [/wiki/Dungeons](https://idlemmo.fandom.com/wiki/Dungeons)

Concrete cost/time/location the official wiki didn't list (only the
difficulty-threshold formula):

| Dungeon | Level Req. | Location | Cost (gold) | Time |
|---|---|---|---|---|
| Millstone Mines | 3 | Bluebell Hollow | 300 | 15m |
| Vineyard Labyrinth | 10 | Bluebell Hollow | 1,200 | 15m |
| Verdant Veil | 25 | Whispering Woods | 2,400 | 15m |
| Sylvan Sanctum | 40 | Whispering Woods | 3,600 | 15m |
| Whispering Catacombs | 60 | Whispering Woods | 4,800 | 15m |
| Cursed Asylum | 62 | Eldoria | 6,000 | 22m |
| Forgotten Archives | 65 | Eldoria | 9,000 | 30m |
| Crystal Forge | 70 | Crystal Caverns | 15,000 | 39m |
| Frostbite Spire | 74 | Skyreach Peak | 18,000 | 48m |
| Zenith's Sanctum | 76 | Skyreach Peak | 21,000 | 59m |
| Mirage Citadel | 78 | Enchanted Oasis | 24,000 | 70m |
| Eden's Embrace | 82 | Floating Gardens of Aetheria | 27,000 | 83m |
| Arboreal Labyrinth | 84 | Floating Gardens of Aetheria | 30,000 | 96m |
| Bloodmoon Manor | 86 | Celestial Observatory | 33,000 | 111m |
| Ruins of Old Ranhor | 88 | Isle of Whispers | 36,000 | 126m |
| Volcanic Depths | 90 | Isle of Whispers | 39,000 | 142m |
| Celestial Enclave | 92 | The Citadel | 42,000 | 160m |
| The Nexus | 95 | The Citadel | 45,000 | 179m |
| Winter Wonderland (seasonal) | 25 | Yulewood Glades | 960 | 25m |

Drop tables exist per-dungeon on the fandom page (recipes, mostly ~5%
chance at low tiers down to <1% at high tiers) — not reproduced here in
full, check the live page for a specific dungeon's recipe list when gear
shopping.

### Map & Zones — [/wiki/Map](https://idlemmo.fandom.com/wiki/Map)

10 zones, each with recommended level and a full resource/enemy/dungeon/
boss breakdown by unlock level. This is the single most useful fandom
page for route-planning — tells you exactly where to go for a given
level range instead of discovering it live.

| Zone | Rec. Lv | Logs | Ores | Fish | Enemies (top) | Dungeons | World Boss | Shrine | Bank |
|---|---|---|---|---|---|---|---|---|---|
| Bluebell Hollow | 1 | Oak(1), Yew(5) | Coal(1), Tin(1) | Cod(1), Salmon(3), Tuna(5) | Rabbit(1)→Goblin King(6) | Millstone Mines(3), Vineyard Labyrinth(10) | Isadora(1) | Yes | No |
| Whispering Woods | 10 | Oak(1), Yew(5), Spruce(15) | Copper(5) | Cod→Perch(11) | Boar(8)→Djinn(16) | Verdant Veil(25), Sylvan Sanctum(40), Whispering Catacombs(60) | Malgazar(10) | No | No |
| Eldoria | 20 | Spruce(10) | Iron(10), Lead(15) | Cod→Herring(15) | Spectre(18)→Skeleton Warrior(28) | Cursed Asylum(62), Forgotten Archives(65) | Obsidoanus(20) | Yes | Yes |
| Crystal Caverns | 33 | Birch(15), Banyan(25) | Coal, Tin, Lead(15), Steel(25) | Cod→Sardines(25) | Zombie(32)→Siren(42) | Crystal Forge(70) | Shadowmire(30) | No | No |
| Skyreach Peak | 50 | Birch, Banyan, Maple(40) | Iron, Lead, Steel, Mercury(40) | Herring→Lobster(30) | Lion(48)→Golem(58) | Frostbite Spire(74), Zenith's Sanctum(76) | Rogoth(40) | Yes | No |
| Enchanted Oasis | 60 | Yew, Banyan, Maple | Copper, Steel, Mercury | Lobster, Turtle(50) | Polar Bear(60)→Wolf(69) | Mirage Citadel(78) | Petrok the Guardian(50) | No | No |
| Floating Gardens of Aetheria | 72 | Maple(40), Willow(60) | Coal, Lead, Mercury, Chromite(60) | Perch→Stingray(60) | Black Bear(70)→Harpy(76) | Eden's Embrace(82), Arboreal Labyrinth(84) | Lurka Stonefist(60) | Yes | Yes |
| Celestial Observatory | 80 | Willow, Mahogany(70) | Tin, Chromite | Crab(40)→Stingray(60) | Undead Knight(78)→Fire Elemental(89) | Bloodmoon Manor(86) | Nethrax(70) | No | No |
| Isle of Whispers | 92 | Willow, Mahogany | Copper, Chromite, Uranium(70) | Cod→Lantern Fish(80) | Earth Elemental(98)→Werewolf(99) | Ruins of Old Ranhor(88), Volcanic Depths(90) | Skarn the Dreadwake(80) | Yes | No |
| The Citadel | 93 | Mahogany, Mystical(90) | Iron, Uranium, Mystic(90) | Great White Shark(90) | — | Celestial Enclave(92), The Nexus(95) | Voragor(90), Thal'guth(95) | Yes | Yes |

Only 5 zones have a **Shrine**, and only 4 have a **Bank** — Bluebell
Hollow, Eldoria, Floating Gardens of Aetheria, and The Citadel are the
only zones with both, worth knowing when planning base-of-operations for
mid/late game.

### Pet Stat Table — [/wiki/Pets](https://idlemmo.fandom.com/wiki/Pets)

Per-pet base stats + per-level increase (format: `base (increase/level)`)
and starting location (tied to a specific world boss drop). ~28 pets
documented across quality tiers 1–5. Full table is large — see the live
page for exact numbers per pet; key takeaway is that **quality tier
strongly predicts starting stats** (tier 1 pets: ~50 HP/4 ATK, tier 5:
~85 HP/7 ATK) and each pet is tied to a specific world boss + zone, so
your pet options are gated by which world bosses you can reach, not
random loot.

---

## Lore (brief)

[/lore/overview](https://wiki.idle-mmo.com/lore/overview) — in-universe
"Chronicles of Valaron," narrated by fictional historian Edric
(Arvendorian, self-acknowledged biased POV, pen name for in-fiction
safety). Covers civilizations (Arvendor, Eldorian, Mokthar, Oakenra,
Ombric, others), world regions (Valaron, Solaris Isle, The Citadel,
Celestial System), concepts (gods, cults, the Colossal Serpent), bestiary,
and NPCs. Not scraped further — pure flavor, no mechanical content found
on the overview page.
