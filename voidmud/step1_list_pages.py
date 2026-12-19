import requests
from bs4 import BeautifulSoup

URL = "https://www.voidmud.com/wiki/activate.html"

# requests.get() does the HTTP request. .text gives us the raw HTML as a string.
response = requests.get(URL)
html = response.text

# BeautifulSoup parses that string into a tree we can search, like the DOM in a browser.
soup = BeautifulSoup(html, "html.parser")

# soup.select(...) takes a CSS selector, same syntax as in a stylesheet or
# document.querySelectorAll() in JS. "#topic-menu a" means: any <a> tag
# that is somewhere inside the element with id="topic-menu".
sidebar = soup.select("#topic-menu a")

print(f"Found {len(sidebar)} links in the sidebar.\n")

# Each item in `sidebar` is a <a> tag object. .get("href") reads its href
# attribute (like element.getAttribute("href") in JS). .text is the link's
# visible label.
for link in sidebar[:10]:
    print(link.get("href"), "->", link.text)
