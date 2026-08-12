# game-wikis

Scraped game wiki dumps, moved out of `COG-FOUNDRY` on 2026-08-12 so they
stop taxing every session's file searches there. **Reference data only —
attach this repo per gaming session, only when the session needs wiki
lookups for that game.**

## Layout

Paths mirror where each dump lived in COG-FOUNDRY
(`personal/gaming/<game>/wiki/`):

| Folder | Source wiki | ~pages |
|---|---|---|
| `idleon/wiki/` | idleon.wiki (Legends of IdleOn) | 4,558 |
| `buddy-farm/wiki/` | buddy.farm (Farm RPG data site) | 3,730 |
| `idle-obelisk-miner/wiki/` | Idle Obelisk Miner wiki | 1,025 |
| `farmrpg/wiki/` | Farm RPG wiki | 533 |
| `ultima-online/uo-forever/wiki/` | UO Forever wiki | 410 |
| `voidmud/wiki/` | VoidMUD wiki | 113 |
| `unnamed-space-idle/wiki/` | Unnamed Space Idle wiki | 84 |
| `galaxy-idle-clicker/wiki/` | Galaxy Idle Clicker wiki | 27 |

## Refreshing a dump

The scraper scripts stayed with the game notes in COG-FOUNDRY
(`personal/gaming/<game>/scrape_wiki.py`, shared helpers in
`personal/gaming/wiki_common.py`). They write to `wiki/` next to
themselves; COG-FOUNDRY's `.gitignore` now blocks re-committing those —
copy or push a refreshed dump here instead.

## Rules

- Notes, trackers, and guides about the games stay in COG-FOUNDRY
  (`personal/gaming/`). This repo is scraped third-party content only.
- One folder per game, dump under `<game>/wiki/`.
