#!/usr/bin/env python3
"""Build a small link index from the standalone HTML tools in this repository."""
from __future__ import annotations
import argparse
from html import escape
from html.parser import HTMLParser
from pathlib import Path

class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title_parts = []
        self.description = None
        self.in_title = False
    def handle_starttag(self, tag, attrs):
        if tag.lower() == "title": self.in_title = True
        if tag.lower() == "meta":
            values = {key.lower(): value for key, value in attrs}
            if (values.get("name") or "").lower() == "description": self.description = values.get("content")
    def handle_endtag(self, tag):
        if tag.lower() == "title": self.in_title = False
    def handle_data(self, data):
        if self.in_title: self.title_parts.append(data)
    @property
    def title(self):
        return " ".join("".join(self.title_parts).split())

def discover(root: Path):
    pages = []
    for path in sorted(root.rglob("*.html")):
        if path.resolve() == (root / "index.html").resolve(): continue
        parser = Metadata()
        parser.feed(path.read_text(encoding="utf-8"))
        title = parser.title
        description = " ".join((parser.description or "").split())
        if not title or not description:
            raise ValueError(f"{path.relative_to(root)} needs a <title> and meta description")
        pages.append((path.relative_to(root).as_posix(), title, description))
    return pages

def render(pages):
    cards = "\n".join(
        f'<a class="tool" href="{escape(path, quote=True)}"><h2>{escape(title)}</h2>'
        f'<p>{escape(description)}</p><span>Open tool ↗</span></a>'
        for path, title, description in pages)
    if not cards: cards = '<p class="empty">No tools yet. Add a single-file HTML page to get started.</p>'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Tools by Van Massey</title><meta name="description" content="A collection of small, useful tools that run in your browser.">
<style>
:root{{--paper:#f5f2e9;--ink:#20251f;--muted:#72766d;--green:#245b43;--line:#d8d7cc}}*{{box-sizing:border-box}}body{{margin:0;background:var(--paper);color:var(--ink);font:16px/1.55 system-ui,sans-serif}}main{{max-width:1000px;margin:auto;padding:58px 24px 80px}}header{{border-bottom:1px solid var(--line);padding-bottom:26px}}h1{{font:clamp(3rem,8vw,5.5rem)/.95 Georgia,serif;letter-spacing:-.055em;margin:0}}h1 span{{color:var(--green)}}header p{{font:1.2rem/1.5 Georgia,serif;color:var(--muted);max-width:560px;margin:22px 0 0}}.meta{{font:11px ui-monospace,monospace;color:var(--muted);letter-spacing:.12em;text-transform:uppercase;margin:34px 0 12px}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:14px}}.tool{{display:flex;flex-direction:column;min-height:180px;padding:20px;border:1px solid var(--line);background:#fbfaf6;color:inherit;text-decoration:none;border-radius:5px;transition:transform .15s,border-color .15s}}.tool:hover,.tool:focus-visible{{transform:translateY(-2px);border-color:var(--green)}}.tool h2{{font:1.55rem Georgia,serif;margin:0;color:var(--green)}}.tool p{{margin:10px 0 18px;color:var(--muted);flex:1}}.tool span{{font:11px ui-monospace,monospace}}footer{{margin-top:42px;border-top:1px solid var(--line);padding-top:16px;font:12px ui-monospace,monospace;color:var(--muted)}}.empty{{color:var(--muted)}}
</style></head><body><main><header><h1><span>small</span> tools</h1><p>Single-purpose things that do one useful job, right here in your browser.</p></header>
<p class="meta">{len(pages)} tools · no accounts · no external dependencies</p><section class="grid" aria-label="Tools">{cards}</section>
<footer>Made by <a href="https://github.com/vanmassey">Van Massey</a> · files stay on your device where practical.</footer></main></body></html>
'''

def build(root: Path, output: Path | None = None):
    output = output or root / "index.html"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render(discover(root)), encoding="utf-8")
    return output

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, help="output file (defaults to ROOT/index.html)")
    args = parser.parse_args()
    try: path = build(args.root.resolve(), args.output.resolve() if args.output else None)
    except (OSError, ValueError) as error: parser.error(str(error))
    print(f"Built {path}")

if __name__ == "__main__": main()
