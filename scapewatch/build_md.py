#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build scapewatch-data.md from the scraped JSON data files."""
import json, os, collections

BASE = os.path.dirname(os.path.abspath(__file__))

def load(name):
    with open(os.path.join(BASE, name), encoding='utf-8') as f:
        return json.load(f)

skills_d = load('skills.json')
xp_d = load('xp-table.json')
items_d = load('items.json')['items']
mobs_d = load('mobs.json')
nodes_d = load('nodes.json')['nodes']
quests_d = load('quests.json')['quests']

ACT_SKILLS = ['fish', 'cook', 'mine', 'smith', 'forage', 'craft', 'invoke', 'imbue', 'farm', 'brew', 'plunder', 'barter', 'bard', 'discover', 'vigor']
activities = {}
for sid in ACT_SKILLS:
    path = os.path.join(BASE, 'activities', sid + '.json')
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            activities[sid] = json.load(f)

out = []
def w(line=''):
    out.append(line)

def item_name(item_id):
    it = items_d.get(item_id)
    if not it:
        return item_id or '(nothing)'
    return it['name']

def md_escape(s):
    if s is None:
        return ''
    return str(s).replace('|', '\\|').replace('\n', ' ')

# ═══════════════════════════════════════════════════════════════
w('# Scapewatch — Raw Reference Data')
w('')
w('Verbatim/near-verbatim capture of the structured JSON data behind the official')
w('player guide at [scapewatch.com/guide](https://scapewatch.com/guide/) (Item')
w('Glossary, Bestiary, World Map, Quest Browser, Skills & Activities). Scraped')
w('2026-08-01 directly from the game\'s own `/shared/data/*.json` endpoints (not')
w('OCR\'d from rendered pages), so field names/values are exact. No strategy or')
w('commentary here — this is the lookup reference.')
w('')
w('Scapewatch is an OSRS-style browser idle/skilling game: 30 skills (10 combat,')
w('15 gathering/processing in 7 paired lines, 5 field/support), tiered gear and')
w('resources T0\u2013T10ish, a slay-task system, treasure-scroll (Bard/Discover) loop,')
w('raid content (Delve = combat dungeons, Fortify = skilling fortress raids), and')
w('a 180-quest catalog.')
w('')
w('---')
w('')
w('## Contents')
w('')
w('- [Skills](#skills)')
w('- [XP Table](#xp-table)')
w('- [Gathering / Processing Activities](#gathering--processing-activities)')
w('- [Bestiary](#bestiary)')
w('- [Items](#items)')
w('- [Quests](#quests)')
w('- [World Map](#world-map)')
w('')
w('---')
w('')

# ═══════════════════════════════════════════════════════════════
# SKILLS
# ═══════════════════════════════════════════════════════════════
w('## Skills')
w('')
w('30 skills total. `rollable` = eligible for slay-task/scroll rolls.')
w('')
cats = collections.OrderedDict()
for s in skills_d['skills']:
    cats.setdefault(s['category'], []).append(s)

cat_order = ['combat', 'gathering', 'processing', 'field', 'raid']
for cat in cat_order:
    if cat not in cats:
        continue
    w(f'### {cat.capitalize()}')
    w('')
    w('| Skill | Rollable | Paired With | Role/Description |')
    w('|---|---|---|---|')
    for s in cats[cat]:
        role = s.get('role') or s.get('description', '')
        desc = s.get('description', '')
        text = role
        if role != desc and desc:
            text = f"{role} — {desc}" if role else desc
        paired = s.get('pairedWith', '')
        w(f"| **{s['name']}** | {s['rollable']} | {paired} | {md_escape(text)} |")
    w('')

# ═══════════════════════════════════════════════════════════════
# XP TABLE
# ═══════════════════════════════════════════════════════════════
w('## XP Table')
w('')
w(f"_{xp_d.get('_comment','')}_")
w('')
w('| Level | Total XP | XP for this level |')
w('|---|---|---|')
xp_for = xp_d['xpForLevel']
per_level = xp_d.get('perLevel', [])
w('| 1 | 0 | — |')
for lvl in range(2, 100):
    total = xp_for.get(str(lvl), '')
    pl = per_level[lvl - 2] if lvl - 2 < len(per_level) else ''
    w(f"| {lvl} | {total} | {pl} |")
w('')

# ═══════════════════════════════════════════════════════════════
# ACTIVITIES
# ═══════════════════════════════════════════════════════════════
w('## Gathering / Processing Activities')
w('')
w('One table per skill. `Lvl` = level required. `XP` = success XP (fail XP in')
w('parens where nonzero). `Loot` = item names appearing in that tier\'s loot')
w('table (weights omitted for brevity — see `items.json`/`activities/*.json` for')
w('exact drop weights and quantities).')
w('')
skill_names = {s['id']: s['name'] for s in skills_d['skills']}
for sid in ACT_SKILLS:
    if sid not in activities:
        continue
    a = activities[sid]
    w(f"### {skill_names.get(sid, sid)}")
    w('')
    w(f"_{a.get('_comment','')}_")
    w('')
    w('| Tier | Activity | Lvl | XP | Loot / Notes |')
    w('|---|---|---|---|---|')
    for act in a['activities']:
        tier = act.get('tier', '')
        name = act.get('name', act.get('activityId', ''))
        lvl = act.get('levelRequired', '')
        sxp = act.get('successXP', '')
        fxp = act.get('failXP', 0)
        xp_str = f"{sxp}" + (f" ({fxp} fail)" if fxp else '')
        notes = []
        if act.get('input'):
            notes.append(f"in: {item_name(act['input'])}")
        if act.get('output'):
            notes.append(f"out: {item_name(act['output'])}")
        if act.get('_note'):
            notes.append(act['_note'])
        loot = act.get('lootTable')
        if loot:
            names = []
            for l in loot:
                iid = l.get('itemId')
                nm = item_name(iid) if iid else (l.get('_note') or 'Nothing')
                if nm not in names:
                    names.append(nm)
            notes.append('loot: ' + ', '.join(names))
        w(f"| T{tier} | {md_escape(name)} | {lvl} | {xp_str} | {md_escape('; '.join(notes))} |")
    w('')

# ═══════════════════════════════════════════════════════════════
# BESTIARY
# ═══════════════════════════════════════════════════════════════
w('## Bestiary')
w('')
w(f"{len(mobs_d['mobTypes'])} mob types, each with a matching combat encounter")
w('(slay task) of the same id. Combat stats are flat values (not levels) —')
w('atk/def columns are per attack style.')
w('')
w('### Mob Combat Stats')
w('')
w('| Mob | Slay Lvl | Category | Life | Style | Speed | Stab A/D | Slash A/D | Crush A/D | Range A/D | Magic A/D | Melee/Range/Magic Str | Spirit XP | Slay XP |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
mob_types = mobs_d['mobTypes']
mob_ids = list(mob_types.keys()) if isinstance(mob_types, dict) else [m['id'] for m in mob_types]
def get_mob(mid):
    return mob_types[mid] if isinstance(mob_types, dict) else next(m for m in mob_types if m['id'] == mid)

for mid in mob_ids:
    m = get_mob(mid)
    w(
        f"| {m['name']} | {m.get('slayLevel','')} | {m.get('slayCategory','')} | {m.get('life','')} | "
        f"{m.get('attackStyle','')} | {m.get('attackSpeed','')} | "
        f"{m.get('stabAttack',0)}/{m.get('stabDefense',0)} | "
        f"{m.get('slashAttack',0)}/{m.get('slashDefense',0)} | "
        f"{m.get('crushAttack',0)}/{m.get('crushDefense',0)} | "
        f"{m.get('rangeAttack',0)}/{m.get('rangeDefense',0)} | "
        f"{m.get('magicAttack',0)}/{m.get('magicDefense',0)} | "
        f"{m.get('meleeStrength',0)}/{m.get('rangeStrength',0)}/{m.get('magicStrength',0)} | "
        f"{m.get('spiritXPOnKill','')} | {m.get('slayXPOnKill','')} |"
    )
w('')

w('### Mob Loot Tables')
w('')
w('`1/N` = rare drop chance. Common loot table weights omitted (relative only) —')
w('item names listed in table order (highest weight first).')
w('')
w('| Mob | Rare Drops (1/N) | Common Loot |')
w('|---|---|---|')
encounters = mobs_d['encounters']
enc_ids = list(encounters.keys()) if isinstance(encounters, dict) else [e.get('taskId') for e in encounters]
def get_enc(eid):
    return encounters[eid] if isinstance(encounters, dict) else next(e for e in encounters if e.get('taskId') == eid)

for mid in mob_ids:
    try:
        e = get_enc(mid)
    except StopIteration:
        continue
    rares = e.get('rareDrops', [])
    rare_str = ', '.join(f"{item_name(r['itemId'])} (1/{r['oneInChance']}" + (f", x{r['quantity']}" if r.get('quantity') else '') + ')' for r in rares)
    loot = e.get('lootTable', [])
    loot_sorted = sorted(loot, key=lambda x: -x.get('weight', 0))
    loot_str = ', '.join(item_name(l['itemId']) if l.get('itemId') else (l.get('_note') or 'Nothing') for l in loot_sorted)
    name = get_mob(mid)['name']
    w(f"| {name} | {md_escape(rare_str)} | {md_escape(loot_str)} |")
w('')

# ═══════════════════════════════════════════════════════════════
# ITEMS
# ═══════════════════════════════════════════════════════════════
w('## Items')
w('')
w(f"{len(items_d)} items total. Split by type below.")
w('')

type_counts = collections.Counter(v.get('type', '?') for v in items_d.values())
w('| Type | Count |')
w('|---|---|')
for t, c in sorted(type_counts.items(), key=lambda x: -x[1]):
    w(f"| {t} | {c} |")
w('')

def is_weapon(v):
    return v.get('type') == 'equipment' and (v.get('attackStyle') is not None or v.get('slot') in ('mainhand', 'offhand', 'ammo'))

equip = {k: v for k, v in items_d.items() if v.get('type') == 'equipment'}
weapons = {k: v for k, v in equip.items() if is_weapon(v)}
armor = {k: v for k, v in equip.items() if not is_weapon(v)}

w('### Equipment — Weapons & Ammo')
w('')
w(f"{len(weapons)} items. `2H` = two-handed.")
w('')
w('| Name | Tier | Slot | Style | Speed | 2H | Stab | Slash | Crush | Range | Magic | Melee Str | Range Str | Magic Str | Special |')
w('|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for k, v in sorted(weapons.items(), key=lambda x: (x[1].get('tier', 0), x[1].get('slot', ''), x[1]['name'])):
    w(
        f"| {v['name']} | {v.get('tier','')} | {v.get('slot','')} | {v.get('attackStyle','')} | {v.get('attackSpeed','')} | "
        f"{'Y' if v.get('twoHanded') else ''} | {v.get('stabAttack',0)} | {v.get('slashAttack',0)} | {v.get('crushAttack',0)} | "
        f"{v.get('rangeAttack',0)} | {v.get('magicAttack',0)} | {v.get('meleeStrength',0)} | {v.get('rangeStrength',0)} | "
        f"{v.get('magicStrength',0)} | {md_escape(v.get('special',''))} |"
    )
w('')

w('### Equipment — Armor & Accessories')
w('')
w(f"{len(armor)} items.")
w('')
w('| Name | Tier | Slot | Stab Def | Slash Def | Crush Def | Range Def | Magic Def | Dodge | Vampiric | Notes |')
w('|---|---|---|---|---|---|---|---|---|---|---|')
for k, v in sorted(armor.items(), key=lambda x: (x[1].get('tier', 0), x[1].get('slot', ''), x[1]['name'])):
    notes = []
    if v.get('meleeOnly'):
        notes.append('melee-only')
    if v.get('allowedStyles'):
        notes.append('styles: ' + ','.join(v['allowedStyles']))
    if v.get('gemTier') is not None:
        notes.append(f"gemTier {v['gemTier']}")
    w(
        f"| {v['name']} | {v.get('tier','')} | {v.get('slot','')} | {v.get('stabDefense',0)} | {v.get('slashDefense',0)} | "
        f"{v.get('crushDefense',0)} | {v.get('rangeDefense',0)} | {v.get('magicDefense',0)} | {v.get('dodge',0)} | "
        f"{v.get('vampiricHeal',0)} | {md_escape('; '.join(notes))} |"
    )
w('')

w('### Unlocks')
w('')
unlocks = {k: v for k, v in items_d.items() if v.get('type') == 'unlock'}
w(f"{len(unlocks)} items — tools, blueprints, relics, and other permanent unlocks.")
w('')
w('| Name | Unlock Type | Tier | Skill |')
w('|---|---|---|---|')
for k, v in sorted(unlocks.items(), key=lambda x: (x[1].get('unlockType', ''), x[1].get('tier', 0), x[1]['name'])):
    w(f"| {v['name']} | {v.get('unlockType','')} | {v.get('tier','')} | {v.get('unlockSkill','')} |")
w('')

other_types = ['raw', 'processed', 'potion', 'potion_unfinished', 'consumable', 'gem', 'chest', 'currency', 'misc', 'virtual']
type_labels = {
    'raw': 'Raw Materials', 'processed': 'Processed Materials', 'potion': 'Potions',
    'potion_unfinished': 'Unfinished Potions', 'consumable': 'Consumables', 'gem': 'Gems',
    'chest': 'Chests', 'currency': 'Currency', 'misc': 'Misc', 'virtual': 'Virtual (scrap/internal)'
}
for t in other_types:
    grp = {k: v for k, v in items_d.items() if v.get('type') == t}
    if not grp:
        continue
    w(f"### {type_labels.get(t, t.capitalize())}")
    w('')
    w(f"{len(grp)} items.")
    w('')
    w('| Name | Tier | Skill | Value | Stackable | Notes |')
    w('|---|---|---|---|---|---|')
    for k, v in sorted(grp.items(), key=lambda x: (x[1].get('tier', 0), x[1]['name'])):
        notes = []
        for f in ['potionStyle', 'consumableType', 'xpMultiplier', 'healHP']:
            if v.get(f) is not None:
                notes.append(f"{f}: {v[f]}")
        w(f"| {v['name']} | {v.get('tier','')} | {v.get('skill','')} | {v.get('value','')} | {v.get('stackable','')} | {md_escape('; '.join(notes))} |")
    w('')

# ═══════════════════════════════════════════════════════════════
# QUESTS
# ═══════════════════════════════════════════════════════════════
w('## Quests')
w('')
w(f"{len(quests_d)} quests. Step dialogue/flavor text omitted for brevity — step")
w('`type` + target node covers the mechanical requirement. Full text lives at')
w('`https://scapewatch.com/shared/data/quests.json` if ever needed verbatim.')
w('')
w('| Quest | Level Reqs | Quest Reqs | Steps | XP Rewards | Item Rewards |')
w('|---|---|---|---|---|---|')
for q in quests_d:
    lvl_reqs = ', '.join(f"{skill_names.get(k,k)} {v}" for k, v in q.get('levelRequirements', {}).items())
    q_reqs = ', '.join(q.get('questRequirements', []))
    steps = q.get('steps', [])
    step_types = collections.Counter(s.get('type', '?') for s in steps)
    step_str = ', '.join(f"{v}x {k}" for k, v in step_types.items())
    rewards = q.get('rewards', {})
    xp_str = ', '.join(f"{skill_names.get(k,k)} +{v}" for k, v in rewards.get('xp', {}).items())
    item_str = ', '.join(f"{item_name(i['itemId'])} x{i['quantity']}" for i in rewards.get('items', []))
    if rewards.get('rerollCredits'):
        item_str += (', ' if item_str else '') + f"{rewards['rerollCredits']} reroll credits"
    w(f"| {md_escape(q['name'])} | {md_escape(lvl_reqs)} | {md_escape(q_reqs)} | {md_escape(step_str)} | {md_escape(xp_str)} | {md_escape(item_str)} |")
w('')

w('### Quest Steps (detail)')
w('')
w('Collapsed by quest — visit/kill/collect targets only, no dialogue.')
w('')
for q in quests_d:
    w(f"**{q['name']}** (`{q['id']}`)")
    for i, s in enumerate(q.get('steps', []), 1):
        target = s.get('nodeId') or s.get('mobId') or s.get('itemId') or ''
        w(f"{i}. [{s.get('type','?')}] {md_escape(s.get('text',''))} {'(' + target + ')' if target else ''}")
    w('')

# ═══════════════════════════════════════════════════════════════
# WORLD MAP
# ═══════════════════════════════════════════════════════════════
w('## World Map')
w('')
w(f"{len(nodes_d)} nodes total. Raw x/y coordinates and pathfinding data omitted")
w('(meaningless without the in-game map image) — this lists node names, types,')
w('and what\'s available at each, grouped by nearest bank hub where applicable.')
w('')
type_counts_n = collections.Counter(n['type'] for n in nodes_d)
w('| Node Type | Count |')
w('|---|---|')
for t, c in sorted(type_counts_n.items(), key=lambda x: -x[1]):
    w(f"| {t} | {c} |")
w('')

w('### Bank Hubs')
w('')
banks = [n for n in nodes_d if n['type'] == 'bank']
w(f"{len(banks)} banks.")
w('')
w(', '.join(sorted(n['name'] for n in banks)))
w('')

w('### Skill Nodes (by nearest bank)')
w('')
skill_nodes = [n for n in nodes_d if n['type'] == 'skill']
w(f"{len(skill_nodes)} gathering nodes.")
w('')
by_bank = collections.OrderedDict()
for n in sorted(skill_nodes, key=lambda x: (x.get('nearestBankId', ''), x['name'])):
    by_bank.setdefault(n.get('nearestBankId', 'unknown'), []).append(n)

for bank_id, ns in by_bank.items():
    bank_name = next((b['name'] for b in banks if b['id'] == bank_id), bank_id)
    w(f"**{bank_name}**")
    for n in ns:
        acts = n.get('activities', [])
        if acts:
            skills_here = collections.OrderedDict()
            for a in acts:
                skills_here.setdefault(a['skill'], []).append(a)
            act_str = '; '.join(
                f"{skill_names.get(sk, sk)} T{min(a['tier'] for a in al)}\u2013T{max(a['tier'] for a in al)}"
                for sk, al in skills_here.items()
            )
        else:
            act_str = '(no activities listed)'
        w(f"- {n['name']} — {act_str}")
    w('')

w('### Combat Nodes')
w('')
combat_nodes = [n for n in nodes_d if n['type'] == 'combat']
w(f"{len(combat_nodes)} named mob spawns. Nearest bank in parens.")
w('')
for n in sorted(combat_nodes, key=lambda x: x['name']):
    bank_name = next((b['name'] for b in banks if b['id'] == n.get('nearestBankId')), n.get('nearestBankId', ''))
    w(f"- {n['name']} (near {bank_name})")
w('')

w('### Raid & Gauntlet Nodes')
w('')
for t, label in [('raid', 'Raid Entrances (Delve/Fortify)'), ('gauntlet', 'Gauntlet Nodes')]:
    ns = [n for n in nodes_d if n['type'] == t]
    w(f"**{label}** ({len(ns)})")
    for n in sorted(ns, key=lambda x: x['name']):
        w(f"- {n['name']}" + (f" (`{n['raidId']}`)" if n.get('raidId') else ''))
    w('')

result = '\n'.join(out)
outpath = os.path.join(BASE, 'scapewatch-data.md')
with open(outpath, 'w', encoding='utf-8') as f:
    f.write(result)
print('wrote', outpath, len(result), 'chars', result.count(chr(10)), 'lines')
