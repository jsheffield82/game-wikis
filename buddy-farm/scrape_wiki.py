"""
buddy.farm -> Markdown mirror.

buddy.farm is a Gatsby (static-generated React) companion site for FarmRPG,
not a wiki -- individual item/quest pages (/i/<slug>/, /q/<slug>/) ARE
present in the raw server-rendered HTML, but the big browsable catalog
tables (on pages like /exploring/, /fishing/) are populated client-side by
JavaScript after load, so a plain HTTP crawl can't see everything in them.

This scraper does a link-graph BFS from the homepage + known category pages,
following any statically-present /i/ or /q/ links (including the ones found
*inside* quest pages, which do list their required items). It will NOT
capture pages that are only reachable through a JS-rendered table -- see the
coverage note this script prints at the end.

Dependencies: pip install requests markdownify beautifulsoup4

Usage: python scrape_wiki.py
"""
import datetime
import re
import sys
import time
from collections import deque
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from markdownify import markdownify as md

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import wiki_common as wc

BASE_URL = "https://buddy.farm"
OUTPUT_DIR = Path(__file__).parent / "wiki"
SEED_PATHS = [
    "/", "/backgrounds/", "/calculators/", "/cards/", "/exchange-center/",
    "/exploring/", "/fishing/", "/level-rewards/", "/passwords/",
    "/quizzes/", "/tower/", "/townsfolk/",
]
LINK_RE = re.compile(r'href="(/[a-zA-Z0-9/_-]*/?)"')
SKIP_PATHS = {"/settings/", "/random/"}
ASSET_EXTENSIONS = (".css", ".js", ".png", ".svg", ".ico", ".xml", ".json", ".webmanifest")

session = wc.make_session()


def path_to_slug(path):
    slug = path.strip("/")
    return wc.slugify(slug.replace("/", "-")) if slug else "home"


def fetch(path):
    resp = wc.get_with_retry(session, urljoin(BASE_URL, path))
    return resp.text


def extract_links(html):
    links = set()
    for path in LINK_RE.findall(html):
        if path in SKIP_PATHS or path.endswith(ASSET_EXTENSIONS):
            continue
        links.add(path)
    return links


def extract_title_and_markdown(html):
    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.select_one("title")
    title = title_tag.text.strip() if title_tag else "Untitled"
    main = soup.select_one("main")
    if main is None:
        raise RuntimeError("no <main> found")
    return title, md(str(main), heading_style="ATX")


def crawl():
    seen = set(SEED_PATHS)
    queue = deque(SEED_PATHS)
    html_cache = {}

    while queue:
        path = queue.popleft()
        html_cache[path] = fetch(path)
        for linked in extract_links(html_cache[path]):
            if linked not in seen:
                seen.add(linked)
                queue.append(linked)
        time.sleep(wc.REQUEST_DELAY)
        if len(seen) % 25 == 0:
            print(f"  ...discovered {len(seen)} pages so far (queue: {len(queue)})")

    return seen, html_cache


def main():
    print("Crawling buddy.farm link graph from seed pages...")
    paths, html_cache = crawl()
    print(f"Found {len(paths)} pages via static links.")

    used_slugs = set()
    entries = []
    written = 0
    skipped = 0
    failed = []
    today = datetime.date.today().isoformat()

    for i, path in enumerate(sorted(paths), 1):
        slug = wc.unique_slug(path_to_slug(path), used_slugs)
        out_path = OUTPUT_DIR / f"{slug}.md"

        if out_path.exists():
            skipped += 1
            entries.append((path, slug))
        else:
            try:
                html = html_cache.get(path) or fetch(path)
                title, body = extract_title_and_markdown(html)
                source_url = urljoin(BASE_URL, path)
                wc.write_page(OUTPUT_DIR, slug, title, source_url, today, body)
                entries.append((title, slug))
                written += 1
                if path not in html_cache:
                    time.sleep(wc.REQUEST_DELAY)
            except Exception as exc:
                print(f"  FAILED: {path!r}: {exc}")
                failed.append(path)

        if i % 25 == 0 or i == len(paths):
            print(f"Progress: {i}/{len(paths)} (written={written} skipped={skipped} failed={len(failed)})")

    header = [
        "# buddy.farm Mirror",
        "",
        f"Auto-generated mirror of [buddy.farm]({BASE_URL}), retrieved {today}.",
        "",
        "**Coverage note:** buddy.farm's full item/quest catalog is loaded by "
        "JavaScript into browsable tables (e.g. /exploring/, /fishing/) that a "
        "plain HTTP crawl can't see. This mirror only has pages reachable via "
        "links that are actually present in the server-rendered HTML "
        "(individual item/quest pages cross-link each other, so coverage is "
        "partial, not exhaustive). A headless-browser crawl would be needed "
        "for full coverage.",
    ]
    wc.write_index(OUTPUT_DIR, header, entries)

    print("\n--- Summary ---")
    print(f"Pages found:   {len(paths)}")
    print(f"Written:       {written}")
    print(f"Skipped:       {skipped}")
    print(f"Failed:        {len(failed)}")
    if failed:
        print("Failed paths:")
        for p in failed:
            print(f"  - {p}")


if __name__ == "__main__":
    main()
