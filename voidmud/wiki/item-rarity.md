---
title: "Item Rarity"
source: "https://www.voidmud.com/wiki/item-rarity.html"
retrieved: "2026-07-27"
---

Items & Economy

# Item Rarity

In-game equivalent: `help item rarity`

ITEM RARITY ----------------------------

Some items drop with a special quality that upgrades their power. Players will see one of these tiers on the item:

* Epic
* Legendary

We keep the rules simple so you know what to expect without a laundry list.

WHAT QUALITY DOES ----------------------------------

Epic

* Weapon base damage: +1 to item damage.
* Core stats are doubled: HP, Mana, Endurance, AC,

```
    STR/STA/DEX/AGI/INT/WIS/CHA, and all resists (MR/FR/CR/PR/DR).
```

* Weapon bonus damage: +10% to calculated weapon damage bonus.
* Haste becomes 125% of the item's original haste.
* Proc Rate: +10 to the item's proc rate.
* Spell bonuses: Heal Amount = HWIS/2, Spell Damage = HINT/2.
* Behind the scenes: many stackables stack to 100; reasonable sell values applied.

Legendary (quality 2)

* Includes all Epic baselines, then adds:
* Weapon base damage: +2 total to item damage (vs normal).
* Weapon bonus damage: +25% to calculated weapon damage bonus.
* Heroics: +25% of the item's base stats as heroics

```
    (HSTR/HSTA/HDEX/HAGI/HINT/HWIS/HCHA and HMR/HFR/HCR/HPR/HDR).
```

* Haste becomes 150% of the item's original haste.
* Proc Rate: an additional +10 (total +20 vs. normal).
* Spell bonuses remain: Heal Amount = HWIS/2, Spell Damage = HINT/2.

CONTAINERS (BAGS) ----------------------------------

* Epic: 150% bag space
* Legendary: 200% bag space

```
  Example: Bag of Sewn Evil-Eye is normally an 8-slot bag.
  Legendary version is 16 slots (8*200%).
```

```
  Bag of Sewn Evil-Eye *Legendary* {junk}
  This container has room for 16 more items.
```

RADIANCE (UPGRADING ITEMS) ----------------------------------

Items below Legendary quality can gain radiance to eventually upgrade to the next tier. When you look at an item, you'll see:

```
  Radiance: 45%% toward Epic
```

At 100%% radiance, the item automatically upgrades:

* Normal â Epic
* Epic â Legendary

You can manually upgrade items using Small Radiant Shards:

* Each shard adds 5%% radiance
* Use the upgrade <item> command
* Shards drop from rare spawn NPCs

See [help radiance and help upgrade for more information](#).

NOTES ----------------------

* Haste scaling uses the item's original haste (1.25Ã for Epic, 1.50Ã for Legendary).
* Legendary does not re-double base stats; it builds on Epic by adding heroics,

```
    higher haste, and more proc rate.
```

* If an item lacks a field (e.g., no haste), that part simply has no effect.
* Vendor pricing and stack sizes may be adjusted automatically for consistency.