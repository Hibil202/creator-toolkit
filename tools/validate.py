#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Static checks for the built site: tag balance, links, ids, metadata, JSON-LD.

  python3 tools/validate.py
"""
import glob
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
OPTIONAL_END = {"li", "p", "option", "dt", "dd", "tr", "td", "th", "thead", "tbody"}

problems = []


def fail(f, msg):
    problems.append("%s: %s" % (f, msg))


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = []
        self.links = []
        self.scripts = []
        self.h1 = 0
        self.titles = 0
        self.metas = {}
        self.canonical = None
        self.ldjson = []
        self._in = None
        self._buf = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        for key in ("href", "src"):
            if key in a and a[key]:
                self.links.append((tag, a[key]))
        if tag == "script":
            self.scripts.append(a.get("src") or "inline")
            if a.get("type") == "application/ld+json":
                self._in = "ld"
                self._buf = []
        if tag == "h1":
            self.h1 += 1
        if tag == "title":
            self.titles += 1
        if tag == "meta":
            if a.get("name"):
                self.metas[a["name"]] = a.get("content", "")
            if a.get("property"):
                self.metas[a["property"]] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag in VOID:
            return
        self.stack.append(tag)

    def handle_endtag(self, tag):
        if tag == "script" and self._in == "ld":
            self.ldjson.append("".join(self._buf))
            self._in = None
        if tag in VOID:
            return
        # tolerate common optional closing tags
        if tag not in self.stack:
            fail(self.path, "closing </%s> with no open tag" % tag)
            return
        while self.stack and self.stack[-1] != tag:
            top = self.stack.pop()
            if top not in OPTIONAL_END:
                fail(self.path, "<%s> not closed before </%s>" % (top, tag))
        if self.stack:
            self.stack.pop()

    def handle_data(self, data):
        if self._in == "ld":
            self._buf.append(data)


def check_file(path):
    rel = os.path.relpath(path, ROOT)
    with open(path, encoding="utf-8") as f:
        html = f.read()
    c = Checker()
    c.path = rel
    c.feed(html)
    c.close()
    if c.stack:
        fail(rel, "unclosed tags at end: %s" % ", ".join(c.stack))
    if c.h1 != 1:
        fail(rel, "expected exactly one <h1>, found %d" % c.h1)
    if c.titles != 1:
        fail(rel, "expected one <title>, found %d" % c.titles)
    for key in ("description", "viewport"):
        if not c.metas.get(key):
            fail(rel, "missing meta %s" % key)
    if not c.canonical:
        fail(rel, "missing canonical")
    for block in c.ldjson:
        try:
            json.loads(block)
        except Exception as e:  # noqa: BLE001
            fail(rel, "bad JSON-LD: %s" % e)
    if "{" in html and re.search(r"\{(github|email|t)\}", html):
        fail(rel, "unrendered placeholder found")

    base = os.path.dirname(path)
    for tag, link in c.links:
        if link.startswith(("http://", "https://", "mailto:", "tel:", "#", "javascript:")):
            continue
        target = link.split("#")[0]
        if not target:
            continue
        full = os.path.normpath(os.path.join(base, target))
        if not os.path.exists(full):
            fail(rel, "<%s> points to missing file: %s" % (tag, link))
        if link.endswith("#" + link.split("#")[-1]) and "#" in link:
            frag = link.split("#")[1]
            if frag:
                with open(full, encoding="utf-8") as f:
                    if 'id="%s"' % frag not in f.read():
                        fail(rel, "anchor #%s not found in %s" % (frag, target))
    return c


def main():
    pages = sorted(glob.glob(os.path.join(ROOT, "*.html")) +
                   glob.glob(os.path.join(ROOT, "guides", "*.html")))
    info = {}
    for p in pages:
        info[os.path.relpath(p, ROOT)] = check_file(p)

    idx = info.get("index.html")
    if idx:
        ids = set(idx.ids)
        with open(os.path.join(ROOT, "app.js"), encoding="utf-8") as f:
            js = f.read()
        refs = set(re.findall(r"\$\('#([A-Za-z0-9_-]+)'", js))
        refs |= set(re.findall(r"getElementById\('([A-Za-z0-9_-]+)'", js))
        missing = sorted(r for r in refs if r not in ids)
        dynamic = {"cv-desktop", "cv-mobile", "cv-shorts", "cv-watch"}
        for m in missing:
            if m.startswith("zones-") or m in dynamic:
                continue
            fail("app.js", "references #%s which index.html does not define" % m)
        # syntax is proven by tools/run_logic_tests.py (QuickJS compile + run)

    # sitemap coverage
    with open(os.path.join(ROOT, "sitemap.xml"), encoding="utf-8") as f:
        sm = f.read()
    locs = re.findall(r"<loc>([^<]+)</loc>", sm)
    for loc in locs:
        tail = loc.split("//", 1)[-1]
        path = "/".join(tail.split("/")[1:])
        if path in ("", "/"):
            path = "index.html"
        if not os.path.exists(os.path.join(ROOT, path)):
            fail("sitemap.xml", "listed URL has no file: %s" % loc)
    for rel in info:
        if rel.endswith("404.html"):
            continue
        if "/" + rel not in sm and rel != "index.html":
            fail("sitemap.xml", "%s is not in the sitemap" % rel)

    if problems:
        print("PROBLEMS (%d)" % len(problems))
        for p in problems:
            print(" - " + p)
        return 1
    print("OK  %d pages checked, %d sitemap URLs, no problems" % (len(pages), len(locs)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
