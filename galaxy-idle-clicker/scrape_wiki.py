"""
Galaxy Idle Clicker Wiki -> Markdown mirror.

Mirrors https://gic.game-vault.net/ (self-hosted MediaWiki) into local
Markdown files under personal/games/galaxy-idle-clicker/wiki/, for use as
an offline reference.

Dependencies: pip install requests markdownify

Usage: python scrape_wiki.py
"""
import datetime
import json
import sys
import time
from pathlib import Path
from urllib.parse import quote

from markdownify import markdownify as md

# wiki_common.py lives one directory up (the repo root), not inside this
# site's own folder, so it isn't found by a plain `import wiki_common`.
# Adding that parent directory to sys.path is how you tell Python "also
# look here" for modules.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import wiki_common as wc

API_URL = "https://gic.game-vault.net/w/api.php"
OUTPUT_DIR = Path(__file__).parent / "wiki"
STRIP_SELECTORS = ["mw-editsection", "navbox", "mw-empty-elt"]

session = wc.make_session()


def api_get(params):
    resp = wc.get_with_retry(session, API_URL, params=params)
    return resp.json()


def verify_mediawiki():
    data = api_get({"action": "query", "meta": "siteinfo", "format": "json"})
    general = data.get("query", {}).get("general", {})
    if "generator" not in general:
        print("ERROR: Galaxy Idle Clicker Wiki does not appear to expose a MediaWiki siteinfo API.")
        print(json.dumps(data, indent=2)[:1000])
        sys.exit(1)
    print(f"Verified MediaWiki: {general.get('generator')} at {general.get('server')}")


def enumerate_pages():
    titles = []
    apcontinue = None
    while True:
        params = {
            "action": "query",
            "list": "allpages",
            "apnamespace": 0,
            "aplimit": "max",
            "format": "json",
        }
        if apcontinue:
            params["apcontinue"] = apcontinue
        data = api_get(params)
        pages = data.get("query", {}).get("allpages", [])
        titles.extend(p["title"] for p in pages)
        cont = data.get("continue", {})
        apcontinue = cont.get("apcontinue")
        if not apcontinue:
            break
        time.sleep(wc.REQUEST_DELAY)
    return titles


def strip_clutter(html):
    from bs4 import BeautifulSoup

    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["style", "script"]):
        tag.decompose()
    for cls in STRIP_SELECTORS:
        for el in soup.select(f".{cls}"):
            el.decompose()
    return str(soup)


def fetch_page_markdown(title):
    data = api_get({
        "action": "parse",
        "page": title,
        "prop": "text",
        "format": "json",
    })
    if "error" in data:
        raise RuntimeError(data["error"].get("info", "unknown error"))
    html = data["parse"]["text"]["*"]
    cleaned = strip_clutter(html)
    return md(cleaned, heading_style="ATX")


def main():
    verify_mediawiki()

    print("Enumerating pages...")
    titles = enumerate_pages()
    print(f"Found {len(titles)} pages.")

    used_slugs = set()
    entries = []
    written = 0
    skipped = 0
    failed = []
    today = datetime.date.today().isoformat()

    for i, title in enumerate(titles, 1):
        slug = wc.unique_slug(title, used_slugs)
        path = OUTPUT_DIR / f"{slug}.md"
        entries.append((title, slug))

        if path.exists():
            skipped += 1
        else:
            try:
                body = fetch_page_markdown(title)
                source_url = f"https://gic.game-vault.net/wiki/{quote(title.replace(' ', '_'))}"
                wc.write_page(OUTPUT_DIR, slug, title, source_url, today, body)
                written += 1
                time.sleep(wc.REQUEST_DELAY)
            except Exception as exc:
                print(f"  FAILED: {title!r}: {exc}")
                failed.append(title)

        if i % 25 == 0 or i == len(titles):
            print(f"Progress: {i}/{len(titles)} (written={written} skipped={skipped} failed={len(failed)})")

    header = [
        "# Galaxy Idle Clicker Wiki Mirror",
        "",
        f"Auto-generated mirror of [Galaxy Idle Clicker Wiki](https://gic.game-vault.net/), retrieved {today}.",
    ]
    wc.write_index(OUTPUT_DIR, header, entries)

    print("\n--- Summary ---")
    print(f"Pages found:   {len(titles)}")
    print(f"Written:       {written}")
    print(f"Skipped:       {skipped}")
    print(f"Failed:        {len(failed)}")
    if failed:
        print("Failed titles:")
        for t in failed:
            print(f"  - {t}")


if __name__ == "__main__":
    main()
