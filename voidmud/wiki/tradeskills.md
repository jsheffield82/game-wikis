---
title: "Tradeskills"
source: "https://www.voidmud.com/wiki/tradeskills.html"
retrieved: "2026-07-27"
---

Crafting & Progression

# Tradeskills

In-game equivalent: `help tradeskills`

Tradeskills

Let's use the research tradeskill example for creating Spell: Chill Bones. This recipe has 4 ingredients which go inside a proper research container such as the Book of Dark Bindings:

```
 1. Piece of Parchment (magic)
 2. Words of Intent
 3. Quill (magic)
 4. Words of Agony
```

First move the ingredients to your tradeskill container:

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108 > i
```

```
 [0.1] Piece of Parchment (magic)
 [  0] Words of Intent
 [0.1] Quill (magic)
 [  4] Book of Dark Bindings
 [  0] Words of Agony
```

You carry [0.42 stones]

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108 > move words to book
```

You move Words of Intent to Book of Dark Bindings.

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108 > move parchment to book
```

You move Piece of Parchment to Book of Dark Bindings.

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108 > move quill to book
```

You move Quill to Book of Dark Bindings.

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108 > move words to book
```

You move Words of Agony to Book of Dark Bindings.

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108 > l at book
```

Book of Dark Bindings contains: Words of Agony Quill (magic) Piece of Parchment (magic) Words of Intent

Combine the ingredients using the combine command:

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108 > combine book
```

Your skill in Research has improved. You have learned the recipe Spell: Chill Bones! You have fashioned the items together to create something new!

```
Level: 5 (0.0%) HP: 143/143 MP: 108/108> i
```

```
 [  4] Book of Dark Bindings
 [0.1] Spell: Chill Bones (magic)
```

You carry [0.41 stones]

Additional notes:

* `combine <container>` works with tradeskill containers in inventory and on the ground.
* `combine <container> repeat` refills the container from your inventory after the

```
   combine so you can repeat the same recipe back-to-back (see `help combine`).
```

* Container matching supports both specific container IDs and container bagtype recipes (for example, a forge bagtype).
* If you omit quantity for stackables when moving into a tradeskill container, `move` defaults to 1 item.
* Stackable ingredients do not merge inside tradeskill containers, so recipes can count each ingredient separately.