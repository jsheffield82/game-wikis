from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md

BASE_URL = "https://www.voidmud.com/wiki/"

# The sidebar gave us a *relative* href like "activate.html". urljoin combines
# a base URL with a relative one, the same resolution rules a browser uses
# for a plain <a href="activate.html"> found on a page at BASE_URL.
page_url = urljoin(BASE_URL, "activate.html")
print("Fetching:", page_url)

response = requests.get(page_url)
soup = BeautifulSoup(response.text, "html.parser")

# select_one() is like select() but returns just the first match (or None),
# same idea as document.querySelector() vs querySelectorAll() in JS.
main = soup.select_one("main.content")

if main is None:
    print("No <main class='content'> found on this page!")
else:
    # str(main) turns the tag back into an HTML string (just this element,
    # not the whole page) so markdownify has only the content to convert.
    markdown_body = md(str(main), heading_style="ATX")
    print("--- Converted Markdown ---")
    print(markdown_body)
