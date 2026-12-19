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

The scrapers live here since 2026-12-19: `<game>/scrape_wiki.py`, shared helpers in
`wiki_common.py`, dependencies in `requirements.txt`. Each writes to `wiki/` next to itself:

```bash
pip install -r requirements.txt
```

```bash
python idleon/scrape_wiki.py
```

## Other raw data (moved 2026-12-19)

- `scapewatch/`: Scapewatch JSON from the game's own data endpoints, `build_md.py` and the built `scapewatch-data.md`.
- `idle-mmo/idle-mmo-data.md`: IdleMMO wiki reference data.
- `idleon/saved-pages/`, `unnamed-space-idle/saved-pages/`: saved wiki pages (HTML).

## Rules

- Notes, trackers, guides and save data about the games stay in
  [neon-cog-games `played/`](https://github.com/jsheffield82/neon-cog-games/tree/main/played) (private).
  This repo is **public**: scraped game data and scrapers only, no account or personal info.
- One folder per game, dump under `<game>/wiki/`.
