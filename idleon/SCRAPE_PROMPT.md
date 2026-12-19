# idleon.wiki → Markdown mirror — execution prompt

**Purpose:** Mirror the whole IdleOn wiki (`https://idleon.wiki/`) into local
Markdown files, as an offline reference for future Claude Code sessions.

**⚠️ Must run in a LOCAL session.** This will NOT work in a cloud/web Claude
Code sandbox — those firewall outbound traffic and return `403` for
`idleon.wiki`. Open your local clone of COG-FOUNDRY as a project in the Claude
Code desktop app (a session on a local folder, not a resumed web session).
Sanity check first: `curl -sI https://idleon.wiki` should return an HTTP status,
not a block. Then paste the prompt below.

---

**Task:** Build and run a Python scraper that mirrors the MediaWiki site
`https://idleon.wiki/` into local Markdown files, for use as an offline reference
by future Claude Code sessions. Save the scraper and its output into this repo.

**Environment note:** This must run in a *local* session (your machine's
network) — it will not work in a cloud/web sandbox, which firewalls outbound
traffic.

**Files to create:**
- Scraper script: `idleon/scrape_wiki.py`
- Output folder: `personal/gaming/idleon/wiki/` (one `.md` per page, plus a
  generated `README.md` index)

**Approach — use the MediaWiki API only (do NOT scrape rendered HTML pages
directly):**
1. Verify the site is MediaWiki:
   `GET https://idleon.wiki/api.php?action=query&meta=siteinfo&format=json`.
   If it does not return JSON siteinfo, stop and report — the assumption is wrong.
2. Set this User-Agent on every request:
   `IdleonWikiMirror/1.0 (personal offline reference; contact: https://github.com/jsheffield82/game-wikis)`.
3. **Enumerate all content pages:**
   `action=query&list=allpages&apnamespace=0&aplimit=max&format=json`, following
   the `continue`/`apcontinue` token until no more results. Namespace 0 only
   (skip Talk, User, File, Template, Category namespaces).
4. **For each page, fetch rendered HTML:**
   `action=parse&page=<TITLE>&prop=text&format=json`. Before converting, strip:
   elements with class `mw-editsection`, `.navbox`, `.mw-empty-elt`,
   `<style>`/`<script>` tags, and reference/edit clutter. Convert the cleaned
   HTML to Markdown with the `markdownify` library.
5. **Rate-limit politely:** `time.sleep(0.75)` between requests. On HTTP
   429/500/502/503, retry with exponential backoff (2s, 4s, 8s), max 4 attempts,
   then log the page as failed and continue.

**Output format — each page file:**
- Path: `personal/gaming/idleon/wiki/<slug>.md`, where `<slug>` = title
  lowercased, spaces → hyphens, all non-alphanumeric/hyphen characters removed.
  Guard against empty/duplicate slugs.
- Begins with YAML front matter, then the Markdown body:
  ```
  ---
  title: "<original page title>"
  source: "https://idleon.wiki/wiki/<url-encoded title>"
  retrieved: "<ISO 8601 date>"
  ---

  <converted markdown content>
  ```

**Robustness / behavior:**
- **Idempotent resume:** if a page's target `.md` already exists, skip it (so an
  interrupted run can be re-run to completion).
- Handle titles with slashes, colons, and unicode safely in filenames.
- Print a running progress line every ~25 pages.

**After the crawl, generate `personal/gaming/idleon/wiki/README.md`:**
- A one-line header noting this is an auto-generated mirror of idleon.wiki and
  the retrieval date.
- An alphabetical index: every page title as a Markdown link to its local
  `<slug>.md` file.

**Dependencies:** `pip install requests markdownify` (add a top-of-file comment
listing them).

**Acceptance criteria:**
- Script runs to completion against the live site and produces one valid `.md`
  per content page (each with correct front matter and readable body).
- Re-running the script skips already-downloaded pages with no crashes or
  duplicates.
- `README.md` index links to every downloaded page.
- Final console summary prints: pages found, written, skipped, failed (with the
  titles of any failures).

**Commit** the script and the generated `wiki/` folder to the repo when done.

---

## Notes before running

- **Long run:** 1,000+ pages at ~0.75s each is roughly 15–25 minutes of wall
  time plus conversion. This is intentional — hammering a community wiki faster
  is rude and risks a temporary IP block. The resume feature means you can stop
  and restart anytime.
- **If `idleon.wiki` turns out to be Fandom-hosted rather than self-hosted
  MediaWiki:** `/api.php` still exists on Fandom, so this should still work. If
  step 1's verification fails, have the session report it rather than producing
  garbage.
