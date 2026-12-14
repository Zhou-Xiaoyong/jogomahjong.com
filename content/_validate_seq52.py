# -*- coding: utf-8 -*-
"""Validacao completa do artigo #52 — como ganhar no mahjong solitario."""
import os, re, sys, json
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-14"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
PT_ART = "como-jogar-mahjong/como-ganhar-mahjong-solitario/index.html"
EN_ART = "en/how-to-play-mahjong/how-to-win-mahjong-solitaire/index.html"
PT_URL = "https://jogomahjong.com/como-jogar-mahjong/como-ganhar-mahjong-solitario/"
EN_URL = "https://en.jogomahjong.com/how-to-play-mahjong/how-to-win-mahjong-solitaire/"

fails, warns = [], []


def ck(cond, msg):
    if not cond:
        fails.append(msg)
    print(("OK   " if cond else "FAIL ") + msg)


SKIP = {"en", "content", "assets", "functions", ".workbuddy"}


def disk_pages(domain):
    base = os.path.join(ROOT, "en") if domain == "en" else ROOT
    out = []
    for dp, dn, fn in os.walk(base):
        rel = os.path.relpath(dp, base).replace("\\", "/")
        parts = [p for p in rel.split("/") if p not in ("", ".")]
        if domain == "pt" and parts and parts[0] in SKIP:
            dn[:] = []
            continue
        if any(p.startswith(".") for p in parts):
            dn[:] = []
            continue
        dn[:] = [d for d in dn if d != "mah-app"]
        for f in fn:
            if f == "index.html":
                out.append(os.path.join(dp, f))
            elif f.endswith(".html") and f != "404.html":
                out.append(os.path.join(dp, f))
    return out


def canon_of(p):
    h = open(p, encoding="utf-8").read()
    m = re.search(r'<link rel="canonical" href="([^"]+)"', h)
    r = re.search(r'<meta name="robots" content="([^"]*)"', h, re.I)
    noindex = bool(r and "noindex" in r.group(1).lower())
    return (m.group(1) if m else None), noindex, h


# ---------- 1. sitemaps ----------
for domain, smpath, new_url in (("pt", "sitemap.xml", PT_URL), ("en", "en/sitemap.xml", EN_URL)):
    sm_full = os.path.join(ROOT, smpath)
    raw = open(sm_full, encoding="utf-8").read()
    tree = ET.parse(sm_full)
    urls = tree.getroot().findall(f"{{{NS}}}url")
    locs = [(u.find(f"{{{NS}}}loc").text or "").strip() for u in urls]
    label = domain.upper()
    ck(len(locs) == len(set(locs)), f"{label} sem <loc> duplicado ({len(locs)})")
    ck(".html" not in raw, f"{label} nenhum .html no sitemap")
    indexed = set()
    for p in disk_pages(domain):
        can, noindex, _ = canon_of(p)
        if can and not noindex:
            indexed.add(can)
    ck(set(locs) == indexed, f"{label} sitemap == canonicals do disco ({len(locs)} vs {len(indexed)})")
    if set(locs) != indexed:
        print("   so no sitemap:", sorted(set(locs) - indexed)[:6])
        print("   so no disco  :", sorted(indexed - set(locs))[:6])
    ck(all(len([a for a in u if a.tag.endswith("}link")]) == 3 for u in urls),
       f"{label} 3 alternates hreflang por URL")
    ck(new_url in locs, f"{label} contem a URL nova")
    lm = re.findall(r"<s:lastmod>([^<]+)</s:lastmod>", raw)
    ck(len(set(lm)) > 1, f"{label} lastmod variado ({len(set(lm))} datas distintas)")
    ck(re.search(r"<s:loc>" + re.escape(new_url) + r"</s:loc>(?:(?!</s:url>).)*?<s:lastmod>" + TODAY,
                 raw) is not None, f"{label} lastmod do artigo novo = {TODAY}")

# ---------- 2. canonical / og:url ----------
bad_can, bad_og = [], []
for domain in ("pt", "en"):
    for p in disk_pages(domain):
        can, noindex, h = canon_of(p)
        rel = os.path.relpath(p, ROOT).replace("\\", "/")
        if not can:
            bad_can.append(rel)
            continue
        if rel.endswith("/index.html"):
            path = rel[: -len("index.html")]
        elif rel == "index.html":
            path = ""
        else:
            path = rel[: -len(".html")]
        host = "https://en.jogomahjong.com/" if domain == "en" else "https://jogomahjong.com/"
        if domain == "en" and path.startswith("en/"):
            path = path[3:]
        if can != host + path:
            bad_can.append(f"{rel}: {can} != {host + path}")
        og = re.search(r'<meta property="og:url" content="([^"]+)"', h)
        if not og:
            bad_og.append(rel)
        elif og.group(1).strip() != can:
            bad_og.append(f"{rel}: og {og.group(1)} != {can}")
ck(not bad_can, f"canonical == URL limpa em todas as paginas ({len(bad_can)} problemas)")
if bad_can:
    print("   ", bad_can[:6])
og_missing = [b for b in bad_og if ":" not in b]
og_wrong = [b for b in bad_og if ":" in b]
if og_missing:
    print("WARN og:url ausente (pendencia conhecida):", og_missing)
    warns.extend(og_missing)
ck(not og_wrong, f"og:url == canonical onde existe ({len(og_wrong)} problemas)")

# ---------- 3. artigos ----------
pt_html = open(os.path.join(ROOT, PT_ART), encoding="utf-8").read()
en_html = open(os.path.join(ROOT, EN_ART), encoding="utf-8").read()

for name, h, can, hub in (("PT", pt_html, PT_URL, "/como-jogar-mahjong/"),
                          ("EN", en_html, EN_URL, "/how-to-play-mahjong/")):
    ck("{{" not in h and "}}" not in h and "[TBD]" not in h, f"{name} sem placeholders")
    ck(re.search(r'<link rel="canonical" href="' + re.escape(can) + r'"', h) is not None, f"{name} canonical correto")
    ck(re.search(r'<meta property="og:url" content="' + re.escape(can) + r'"', h) is not None, f"{name} og:url correto")
    m = re.search(r'(?s)<script type="application/ld\+json">(.*?)</script>', h)
    try:
        data = json.loads(m.group(1))
        ck(data["@type"] == "Article" and data["mainEntityOfPage"] == can, f"{name} JSON-LD valido e coerente")
    except Exception as e:
        ck(False, f"{name} JSON-LD parse: {e}")
    body = h.split('<article class="article">')[1].split("</article>")[0]
    clean = re.sub(r'<span class="logo-mark">.*?</span>', "", h)
    cjk = re.findall(r"[\u3400-\u9fff]", clean)
    ck(not cjk, f"{name} sem caractere CJK ({len(cjk)})")
    art = re.sub(r'(?s)<div class="related-internal">.*', "", body)
    words = len(re.sub(r"<[^>]+>", " ", art).split())
    ck(700 <= words <= 1100, f"{name} palavras no article: {words}")
    plain = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", body))
    banned = {
        "PT": ["no mundo atual", "nos dias de hoje", "vale ressaltar", "importante destacar",
               "em suma", "por fim, conclui", "vamos mergulhar", "em conclusão",
               "além disso, "],
        "EN": ["in today", "when it comes to", "it is important to note", "it's important to note",
               "let's dive", "in conclusion", "delve", "unlock", "elevate", "seamless", "game-changer",
               "robust", "realm", "testament to", "furthermore", "moreover", "leverage", "tapestry"],
    }[name]
    hits = [b for b in banned if re.search(r"(?<![a-zà-ú])" + re.escape(b) + r"(?![a-zà-ú])", plain, re.I)]
    ck(not hits, f"{name} sem termos/frases banidas: {hits}")
    ck(plain.count("\u2014") <= 2, f"{name} travessoes <= 2 ({plain.count(chr(8212))})")
    hrefs = re.findall(r'<a href="(/[^"]*)"', body)
    ck(3 <= len(hrefs) <= 5, f"{name} links internos no corpo: {len(hrefs)} {hrefs}")
    base = os.path.join(ROOT, "en") if name == "EN" else ROOT
    missing = []
    for href in hrefs:
        p = os.path.join(base, href.strip("/").replace("/", os.sep), "index.html")
        if not os.path.isfile(p):
            missing.append(href)
    ck(not missing, f"{name} todos os links resolvem no disco: {missing}")
    ck(f'href="{hub}"' in h, f"{name} linka o hub da secao")

ck('href="/jogar-mahjong/"' in pt_html and 'href="/jogar-mahjong/"' in en_html,
   "link_to /jogar-mahjong/ coberto nos dois idiomas")

# ---------- 4. hubs e link_from ----------
hub_pt = open(os.path.join(ROOT, "como-jogar-mahjong", "index.html"), encoding="utf-8").read()
hub_en = open(os.path.join(ROOT, "en", "how-to-play-mahjong", "index.html"), encoding="utf-8").read()
ck(PT_URL in hub_pt, "hub PT lista o artigo novo")
ck(EN_URL in hub_en, "hub EN lista o artigo novo")
ck("solit\u00e1rio" in hub_pt.lower(), "hub PT com titulo em portugues")
ck("solitaire" in hub_en.lower(), "hub EN com titulo em ingles")
n_pt = len(re.findall(r'<li><a href="https://jogomahjong.com/como-jogar-mahjong/[^"]+"', hub_pt))
n_en = len(re.findall(r'<li><a href="https://en.jogomahjong.com/how-to-play-mahjong/[^"]+"', hub_en))
ck(n_pt == n_en and n_pt >= 26, f"hubs com o mesmo numero de artigos ({n_pt}/{n_en})")

game_pt = open(os.path.join(ROOT, "jogar-mahjong", "index.html"), encoding="utf-8").read()
game_en = open(os.path.join(ROOT, "en", "jogar-mahjong", "index.html"), encoding="utf-8").read()
ck(PT_URL in game_pt, "link_from PT /jogar-mahjong/ injetado")
ck(EN_URL in game_en, "link_from EN /jogar-mahjong/ injetado")

# ---------- 5. CSV ----------
csv_txt = open(os.path.join(ROOT, "content", "keywords.csv"), encoding="utf-8").read()
row = [l for l in csv_txt.splitlines() if l.startswith("52,")][0]
ck("Gerado" in row and TODAY in row, f"CSV linha 52 = Gerado {TODAY}")
ck(csv_txt.count(",Gerado,") == 52, "CSV total Gerado: %d" % csv_txt.count(",Gerado,"))

# ---------- 6. paridade estrutural ----------
def skel(h):
    b = h.split('<article class="article">')[1].split("</article>")[0]
    return re.findall(r'class="([^"]+)"', b)


s_pt, s_en = skel(pt_html), skel(en_html)
ck(s_pt == s_en, f"paridade de classes PT/EN ({len(s_pt)}/{len(s_en)})")
h2_pt, h2_en = len(re.findall(r"<h2>", pt_html)), len(re.findall(r"<h2>", en_html))
ck(h2_pt == h2_en, f"H2 pareados: {h2_pt}/{h2_en}")
ck(len(re.findall(r"<li>", pt_html)) == len(re.findall(r"<li>", en_html)), "LI pareados")
ck(len(re.findall(r"<p>", pt_html)) == len(re.findall(r"<p>", en_html)), "P pareados")

# ---------- 7. shingle contra vizinhos ----------
def body_text(h):
    b = h.split('<article class="article">')[1].split("</article>")[0]
    b = re.sub(r'(?s)<div class="related-internal">.*', "", b)
    t = re.sub(r"<[^>]+>", " ", b).lower()
    t = re.sub(r"[^a-zà-ú0-9 ]", " ", t)
    return re.sub(r"\s+", " ", t).split()


def shingles(words, n=10):
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


cur = {"PT": shingles(body_text(pt_html)), "EN": shingles(body_text(en_html))}
neigh = {
    "PT": ["como-jogar-mahjong/como-jogar-mahjong-solitario/index.html",
           "como-jogar-mahjong/como-jogar-mahjong-torre/index.html",
           "como-jogar-mahjong/o-que-e-mahjong-vitoria/index.html",
           "como-jogar-mahjong/como-fazer-par-mahjong/index.html"],
    "EN": ["en/how-to-play-mahjong/how-to-play-mahjong-solitaire/index.html",
           "en/how-to-play-mahjong/how-to-play-mahjong-tower/index.html",
           "en/how-to-play-mahjong/what-is-mahjong-win/index.html",
           "en/how-to-play-mahjong/how-to-make-pair-mahjong/index.html"],
}
for lang in ("PT", "EN"):
    total = 0
    for rel in neigh[lang]:
        p = os.path.join(ROOT, *rel.split("/"))
        if not os.path.isfile(p):
            continue
        ov = cur[lang] & shingles(body_text(open(p, encoding="utf-8").read()))
        total += len(ov)
        if ov:
            print("   shingle", lang, rel, len(ov), [" ".join(x) for x in list(ov)[:3]])
    ck(total == 0, f"{lang} shingle 10 palavras contra vizinhos = {total}")

print()
print("FAILS:", len(fails), "| WARNS:", len(warns))
for f in fails:
    print(" -", f)
sys.exit(1 if fails else 0)
