"""
farmrpg.com in-game "Library" -> Markdown mirror.

FarmRPG has no page-list API (it's a custom PHP game, not MediaWiki). Instead
wiki.php?page=<Title> returns a clean HTML fragment directly, and the home
page (wiki.php with no params) links to every other page by
wiki.php?page=<Title>. So discovery is a link-graph crawl (BFS): start at
Home, extract every wiki.php?page=... link found in the page body, queue up
any titles not seen yet, repeat until no new pages turn up.

Dependencies: pip install requests markdownify beautifulsoup4

Usage: python scrape_wiki.py
"""
import datetime
import re
import sys
import time
from collections import deque
from pathlib import Path
from urllib.parse import parse_qs, urlencode, urlparse

from bs4 import BeautifulSoup
from markdownify import markdownify as md

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import wiki_common as wc

WIKI_URL = "https://farmrpg.com/wiki.php"
ROOT_TITLE = "Home"  # the Library's internal title for wiki.php with no ?page= at all
OUTPUT_DIR = Path(__file__).parent / "wiki"
PAGE_LINK_RE = re.compile(r"wiki\.php\?page=([^\"'&]+)")

session = wc.make_session()
# Without a Referer matching the app shell, the server assumes this is a
# direct browser navigation (not the in-app AJAX fetch it actually is under
# normal play) and 302-redirects to index.php instead of returning the page
# fragment.
session.headers.update({"Referer": "https://farmrpg.com/index.php"})


def fetch_page_html(title):
    # The root Library page isn't reached via ?page=Home (that's a different,
    # unrelated in-game page) -- it's wiki.php with no query string at all.
    params = None if title == ROOT_TITLE else {"page": title}
    resp = wc.get_with_retry(session, WIKI_URL, params=params)
    return resp.text


def extract_page_links(html):
    """Find every wiki.php?page=<Title> link inside the page body."""
    from urllib.parse import unquote_plus

    titles = set()
    for match in PAGE_LINK_RE.finditer(html):
        titles.add(unquote_plus(match.group(1)))
    return titles


def extract_content_markdown(html):
    soup = BeautifulSoup(html, "html.parser")
    card = soup.select_one(".card-content-inner")
    if card is None:
        raise RuntimeError("no .card-content-inner found")
    return md(str(card), heading_style="ATX")


def crawl_all_titles():
    """BFS over the wiki.php?page=X link graph, starting from Home."""
    seen = {ROOT_TITLE}
    queue = deque([ROOT_TITLE])
    html_cache = {}

    while queue:
        title = queue.popleft()
        html = fetch_page_html(title)
        html_cache[title] = html
        for linked_title in extract_page_links(html):
            if linked_title not in seen:
                seen.add(linked_title)
                queue.append(linked_title)
        time.sleep(wc.REQUEST_DELAY)
        if len(seen) % 25 == 0:
            print(f"  ...discovered {len(seen)} pages so far (queue: {len(queue)})")

    return seen, html_cache


def main():
    print("Crawling wiki.php link graph from Home...")
    titles, html_cache = crawl_all_titles()
    print(f"Found {len(titles)} pages.")

    used_slugs = set()
    entries = []
    written = 0
    skipped = 0
    failed = []
    today = datetime.date.today().isoformat()

    for i, title in enumerate(sorted(titles), 1):
        slug = wc.unique_slug(title, used_slugs)
        path = OUTPUT_DIR / f"{slug}.md"
        entries.append((title, slug))

        if path.exists():
            skipped += 1
        else:
            try:
                html = html_cache.get(title) or fetch_page_html(title)
                body = extract_content_markdown(html)
                source_url = WIKI_URL if title == ROOT_TITLE else f"{WIKI_URL}?{urlencode({'page': title})}"
                wc.write_page(OUTPUT_DIR, slug, title, source_url, today, body)
                written += 1
                if title not in html_cache:
                    time.sleep(wc.REQUEST_DELAY)
            except Exception as exc:
                print(f"  FAILED: {title!r}: {exc}")
                failed.append(title)

        if i % 25 == 0 or i == len(titles):
            print(f"Progress: {i}/{len(titles)} (written={written} skipped={skipped} failed={len(failed)})")

    header = [
        "# FarmRPG Library (Wiki) Mirror",
        "",
        f"Auto-generated mirror of the FarmRPG in-game Library, retrieved {today}.",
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
