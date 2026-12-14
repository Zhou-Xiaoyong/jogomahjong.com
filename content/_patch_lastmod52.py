# -*- coding: utf-8 -*-
"""Patch de lastmod 2026-12-14 nas paginas tocadas neste run."""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATE = "2026-12-14"

TARGETS = {
    "sitemap.xml": [
        "https://jogomahjong.com/como-jogar-mahjong/",
        "https://jogomahjong.com/jogar-mahjong/",
        "https://jogomahjong.com/como-jogar-mahjong/como-ganhar-mahjong-solitario/",
    ],
    os.path.join("en", "sitemap.xml"): [
        "https://en.jogomahjong.com/how-to-play-mahjong/",
        "https://en.jogomahjong.com/jogar-mahjong/",
        "https://en.jogomahjong.com/how-to-play-mahjong/how-to-win-mahjong-solitaire/",
    ],
}

for rel, urls in TARGETS.items():
    path = os.path.join(ROOT, rel)
    s = open(path, encoding="utf-8").read()
    for u in urls:
        pat = re.compile(r"(<loc>" + re.escape(u) + r"</loc>.*?<s:lastmod>)([^<]*)(</s:lastmod>)", re.S)
        s, n = pat.subn(lambda m: m.group(1) + DATE + m.group(3), s, count=1)
        print(("OK " if n else "MISS ") + rel + " " + u + " -> " + DATE)
    open(path, "w", encoding="utf-8", newline="\n").write(s)
print("DONE")
