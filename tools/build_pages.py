#!/usr/bin/env python3
"""Build the /features/ deep-dive pages.

Each fragment in pages/features/*.html starts with a header comment:

    <!-- title: Page title | nav: Sidebar label | order: 10 | desc: One-sentence description -->

and holds only the page's <article> content. This wraps every fragment in the
shared layout (head, site header, sidebar, footer) and writes plain HTML to
features/<name>.html, so the site still deploys with no build step. Run it
after editing a fragment and commit the output:

    python3 tools/build_pages.py
"""
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "pages" / "features"
OUT = ROOT / "features"
HEADER = re.compile(r"^<!--(.*?)-->\s*", re.S)


def parse(path):
    text = path.read_text()
    m = HEADER.match(text)
    if not m:
        raise SystemExit(f"{path}: missing header comment")
    meta = {}
    for part in m.group(1).split("|"):
        key, _, value = part.partition(":")
        meta[key.strip()] = value.strip()
    for key in ("title", "nav", "order", "desc"):
        if key not in meta:
            raise SystemExit(f"{path}: header lacks '{key}'")
    return {"slug": path.stem, "body": text[m.end():], **meta}


def sidebar(pages, current):
    items = []
    for p in pages:
        href = "./" if p["slug"] == "index" else f"{p['slug']}.html"
        cur = ' aria-current="page"' if p["slug"] == current else ""
        items.append(f'<li><a href="{href}"{cur}>{html.escape(p["nav"])}</a></li>')
    return "\n          ".join(items)


LAYOUT = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title} — Fleet</title>
  <meta name="description" content="{desc}">
  <meta name="color-scheme" content="dark light">
  <link rel="canonical" href="https://fleet-agents.com/features/{canonical}">
  <link rel="icon" href="../assets/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="../assets/img/fleet-icon-256.png">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{title} — Fleet">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="https://fleet-agents.com/assets/img/top-strip-chips.png">
  <link rel="stylesheet" href="../styles.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>

  <header class="nav wrap">
    <a class="brand" href="../" aria-label="Fleet home">
      <svg class="brand-mark" viewBox="0 0 64 64" width="32" height="32" aria-hidden="true"><rect x=".5" y=".5" width="63" height="63" rx="14.5" fill="#0f2224" stroke="#215a5e"/><rect x="22" y="11" width="31" height="24" rx="5" fill="#45cfc4" opacity=".45"/><rect x="16" y="19" width="31" height="24" rx="5" fill="#45cfc4" opacity=".7"/><rect x="10" y="27" width="33" height="26" rx="5" fill="#45cfc4"/><path d="M16 35L22 40L16 45" fill="none" stroke="#0f2224" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/><rect x="25" y="43" width="11" height="3.2" rx="1.6" fill="#0f2224"/></svg> Fleet
    </a>
    <nav aria-label="Primary">
      <a href="./">Features</a>
      <a href="plugins.html">Plugins</a>
      <a href="../#download">Download</a>
      <a href="https://github.com/ImIOImI/claude-fleet">GitHub</a>
    </nav>
  </header>

  <div class="doc-layout wrap">
    <aside class="doc-side">
      <nav aria-label="Feature deep dives">
        <p class="doc-side-h">Deep dives</p>
        <ul>
          {sidebar}
        </ul>
      </nav>
    </aside>
    <main id="main" class="doc">
{body}
      <nav class="doc-pager" aria-label="More deep dives">{pager}</nav>
    </main>
  </div>

  <footer class="foot wrap">
    <span>Fleet · <a href="https://github.com/ImIOImI/claude-fleet">Source on GitHub</a></span>
    <span>Not affiliated with any AI model provider.</span>
  </footer>
</body>
</html>
"""


def pager(pages, i):
    links = []
    if i > 0:
        p = pages[i - 1]
        href = "./" if p["slug"] == "index" else f"{p['slug']}.html"
        links.append(f'<a class="prev" href="{href}"><span>Previous</span>{html.escape(p["nav"])}</a>')
    if i < len(pages) - 1:
        p = pages[i + 1]
        links.append(f'<a class="next" href="{p["slug"]}.html"><span>Next</span>{html.escape(p["nav"])}</a>')
    return "".join(links)


def main():
    pages = sorted((parse(p) for p in SRC.glob("*.html")), key=lambda p: int(p["order"]))
    OUT.mkdir(exist_ok=True)
    for i, p in enumerate(pages):
        page = LAYOUT.format(
            title=html.escape(p["title"]),
            desc=html.escape(p["desc"], quote=True),
            canonical="" if p["slug"] == "index" else f"{p['slug']}.html",
            sidebar=sidebar(pages, p["slug"]),
            body=p["body"].rstrip(),
            pager=pager(pages, i),
        )
        (OUT / f"{p['slug']}.html").write_text(page)
        print(f"features/{p['slug']}.html")


if __name__ == "__main__":
    main()
