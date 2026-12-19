"""
Shared helpers for the wiki-mirror scrapers in this repo (<game>/scrape_wiki.py).

Each site-specific scraper handles its own page *discovery* (API vs. link
crawl) and *content extraction* (which HTML to keep), then calls into this
module for the parts that are identical across sites: politeness/retries,
filename slugs, and writing files in the shared front-matter format.
"""
import re
import time
import unicodedata
from pathlib import Path

import requests

USER_AGENT = (
    "PersonalWikiMirror/1.0 (personal offline reference; "
    "contact: https://github.com/jsheffield82/game-wikis)"
)
REQUEST_DELAY = 0.75
MAX_RETRIES = 4
RETRY_BACKOFF = [2, 4, 8]


def make_session():
    session = requests.Session()
    session.headers.update({"User-Agent": USER_AGENT})
    return session


def get_with_retry(session, url, params=None, retries=MAX_RETRIES):
    """GET with exponential backoff on 429/5xx and network errors."""
    for attempt in range(retries):
        try:
            resp = session.get(url, params=params, timeout=30)
            if resp.status_code in (429, 500, 502, 503):
                raise requests.HTTPError(f"HTTP {resp.status_code}")
            resp.raise_for_status()
            return resp
        except (requests.HTTPError, requests.ConnectionError, requests.Timeout) as exc:
            if attempt == retries - 1:
                raise
            delay = RETRY_BACKOFF[min(attempt, len(RETRY_BACKOFF) - 1)]
            print(f"  retry {attempt + 1}/{retries} after error ({exc}); sleeping {delay}s")
            time.sleep(delay)
    raise RuntimeError("unreachable")


def slugify(title):
    slug = unicodedata.normalize("NFKD", title).encode("ascii", "ignore").decode("ascii")
    slug = slug.lower().replace(" ", "-")
    slug = re.sub(r"[^a-z0-9-]", "", slug)
    slug = re.sub(r"-+", "-", slug).strip("-")
    return slug or "page"


def unique_slug(title, used):
    slug = slugify(title)
    base = slug
    n = 2
    while slug in used:
        slug = f"{base}-{n}"
        n += 1
    used.add(slug)
    return slug


def write_page(output_dir, slug, title, source_url, retrieved_date, markdown_body):
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / f"{slug}.md"
    front_matter = (
        "---\n"
        f'title: "{title}"\n'
        f'source: "{source_url}"\n'
        f'retrieved: "{retrieved_date}"\n'
        "---\n\n"
    )
    path.write_text(front_matter + markdown_body, encoding="utf-8")
    return path


def write_index(output_dir, header_lines, entries):
    """entries: list of (title, slug) tuples."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    lines = list(header_lines) + [""]
    for title, slug in sorted(entries, key=lambda t: t[0].lower()):
        lines.append(f"- [{title}]({slug}.md)")
    (output_dir / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
