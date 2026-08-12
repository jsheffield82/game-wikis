---
title: "Bazaar"
source: "https://www.voidmud.com/wiki/bazaar.html"
retrieved: "2026-07-27"
---

Items & Economy

# Bazaar

In-game equivalent: `help bazaar`

BAZAAR

The bazaar lets players list items for sale and buy items listed by other players. You can search and buy from anywhere, but purchased items and sale proceeds must be collected at the bazaar booth in the Void.

Usage: baz baz list <item> baz search baz search <term> baz search <term> type:armor baz search <term> type:weapon baz search <term> type:aug baz inspect <number> baz buy <number> collect

Commands:

baz list <item>

```
    Lists an unworn inventory item for sale. You will confirm the item,
    enter platinum, gold, silver, and copper separately, then confirm
    the final price. The total price must be greater than zero.
```

baz search

```
    Shows all current bazaar listings in pages.
```

baz search <term>

```
    Searches item names in current bazaar listings.
```

baz search <term> type:armor

```
    Filters search results by item type. Current type filters are
    armor, weapon, aug, jewelry, and container.
```

baz inspect <number>

```
    Shows full item details for a bazaar listing.
```

baz buy <number>

```
    Buys a listing if you have enough money. Armor and weapons warn you
    if your current classes may not be able to equip the item. Bought
    items must be collected at the bazaar booth in the Void.
```

collect

```
    Claims purchased items and sale funds at the bazaar booth in the
    Void. Use run bazaar while in the Void to find the booth.
```

Notes:

* No rent, no drop, and no trade items cannot be listed.
* Equipped items cannot be listed.
* Containers cannot be listed if they hold an item that cannot be traded.
* Listing IDs are unique and are not reused.