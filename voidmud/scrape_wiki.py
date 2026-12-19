"""
voidmud.com/wiki/ -> Markdown mirror.

Mirrors the "Beyond the Void" static HTML wiki into local Markdown files
under personal/games/voidmud/wiki/. Unlike idleon (MediaWiki API), this
site is plain hand-authored HTML with no API: page discovery comes from
the shared sidebar nav, and content comes from <main class="content">.

Dependencies: pip install requests markdownify beautifulsoup4

Usage: python scrape_wiki.py
"""
import datetime
import sys
import time
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from markdownify import markdownify as md

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import wiki_common as wc

BASE_URL = "https://www.voidmud.com/wiki/"
OUTPUT_DIR = Path(__file__).parent / "wiki"

session = wc.make_session()


def enumerate_pages():
    """The sidebar on any page lists every page, so we only need to fetch one."""
    resp = wc.get_with_retry(session, BASE_URL)
    soup = BeautifulSoup(resp.text, "html.parser")
    links = soup.select("#topic-menu a")

    pages = {}  # href -> title, deduped (some links repeat, e.g. "aliases" & "alias")
    for link in links:
        href = link.get("href")
        if not href or href.startswith("http") or href.startswith("../"):
            continue  # skip external links and the "Main site" link
        pages[href] = link.text.strip()
    return pages


def fetch_page_markdown(href):
    url = urljoin(BASE_URL, href)
    resp = wc.get_with_retry(session, url)
    soup = BeautifulSoup(resp.text, "html.parser")
    main = soup.select_one("main.content")
    if main is None:
        raise RuntimeError("no <main class='content'> found")
    return md(str(main), heading_style="ATX"), url


def main():
    print("Enumerating pages from sidebar...")
    pages = enumerate_pages()
    print(f"Found {len(pages)} pages.")

    used_slugs = set()
    entries = []
    written = 0
    skipped = 0
    failed = []
    today = datetime.date.today().isoformat()

    for i, (href, title) in enumerate(pages.items(), 1):
        slug = wc.unique_slug(title, used_slugs)
        path = OUTPUT_DIR / f"{slug}.md"
        entries.append((title, slug))

        if path.exists():
            skipped += 1
        else:
            try:
                body, source_url = fetch_page_markdown(href)
                wc.write_page(OUTPUT_DIR, slug, title, source_url, today, body)
                written += 1
                time.sleep(wc.REQUEST_DELAY)
            except Exception as exc:
                print(f"  FAILED: {title!r}: {exc}")
                failed.append(title)

        if i % 25 == 0 or i == len(pages):
            print(f"Progress: {i}/{len(pages)} (written={written} skipped={skipped} failed={len(failed)})")

    header = [
        "# Beyond the Void Wiki Mirror",
        "",
        f"Auto-generated mirror of [voidmud.com/wiki](https://www.voidmud.com/wiki/), retrieved {today}.",
    ]
    wc.write_index(OUTPUT_DIR, header, entries)

    print("\n--- Summary ---")
    print(f"Pages found:   {len(pages)}")
    print(f"Written:       {written}")
    print(f"Skipped:       {skipped}")
    print(f"Failed:        {len(failed)}")
    if failed:
        print("Failed titles:")
        for t in failed:
            print(f"  - {t}")


if __name__ == "__main__":
    main()
