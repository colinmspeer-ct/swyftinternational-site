#!/usr/bin/env python3
"""Checks the built site: relative links resolve, one H1 per page, unique titles,
valid JSON-LD, every page within 2 clicks of home, no root-absolute paths."""
import json, re, sys
from collections import deque
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parent.parent
files = sorted([ROOT / "index.html", ROOT / "404.html"] + [p for p in ROOT.glob("*/index.html") if p.parent.name not in ("scripts",)])
errors, titles, graph = [], {}, {}
for f in files:
    s = f.read_text()
    url = "/" if f.name == "index.html" and f.parent == ROOT else ("/404.html" if f.name == "404.html" else f"/{f.parent.name}/")
    if len(re.findall(r"<h1[\s>]", s)) != 1: errors.append(f"{url}: H1 count != 1")
    t = re.search(r"<title>(.*?)</title>", s).group(1)
    if t in titles: errors.append(f"{url}: duplicate title with {titles[t]}")
    titles[t] = url
    for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        try: json.loads(blk)
        except Exception as ex: errors.append(f"{url}: bad JSON-LD {ex}")
    links = set()
    for attr in re.findall(r'(?:href|src)="([^"]+)"', s):
        if re.match(r"(https?:|mailto:|tel:|#)", attr) or "'" in attr: continue
        if attr.startswith("/") and url != "/404.html": errors.append(f"{url}: root-absolute path {attr}")
        base = "https://x" + (url if url != "/404.html" else "/")
        target = urlparse(urljoin(base, attr)).path
        p = ROOT / target.lstrip("/")
        if target.endswith("/"): p = p / "index.html"
        if not p.exists(): errors.append(f"{url}: broken link {attr}")
        if target.endswith("/"): links.add(target)
    if url != "/404.html": graph[url] = links
# click depth
depth, q = {"/": 0}, deque(["/"])
while q:
    u = q.popleft()
    for v in graph.get(u, ()):
        if v not in depth: depth[v] = depth[u] + 1; q.append(v)
for u in graph:
    if depth.get(u, 99) > 2: errors.append(f"{u}: click depth {depth.get(u)}")
print(f"Checked {len(files)} pages")
for e in errors: print("ERROR", e)
sys.exit(1 if errors else 0)
