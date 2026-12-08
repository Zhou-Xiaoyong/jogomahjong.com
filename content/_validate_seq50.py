# -*- coding: utf-8 -*-
"""Patch de lastmod + validacao completa do artigo #50."""
import os, re, sys, json
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-08"
NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
PT_ART = "cultura-mahjong/mahjong-caligrafia/index.html"
EN_ART = "en/culture-mahjong/mahjong-calligraphy/index.html"
PT_URL = "https://jogomahjong.com/cultura-mahjong/mahjong-caligrafia/"
EN_URL = "https://en.jogomahjong.com/culture-mahjong/mahjong-calligraphy/"
HUB_PT = "https://jogomahjong.com/cultura-mahjong/"
HUB_EN = "https://en.jogomahjong.com/culture-mahjong/"

fails, warns = [], []


def ck(cond, msg):
    if not cond:
        fails.append(msg)
    print(("OK   " if cond else "FAIL ") + msg)


# ---------- 1. patch lastmod dos hubs ----------
def patch_lastmod(path, urls, date):
    raw = open(path, encoding="utf-8").read()
    for u in urls:
        pat = re.compile(r"(<s:loc>" + re.escape(u) + r"</s:loc>(?:(?!</s:url>).)*?<s:lastmod>)([^<]*)(</s:lastmod>)", re.S)
        raw, n = pat.subn(lambda m: m.group(1) + date + m.group(3), raw)
        assert n == 1, (path, u, n)
        print("lastmod", date, "<-", u)
    open(path, "w", encoding="utf-8").write(raw)


patch_lastmod(os.path.join(ROOT, "sitemap.xml"), [HUB_PT], TODAY)
patch_lastmod(os.path.join(ROOT, "en", "sitemap.xml"), [HUB_EN], TODAY)

# ---------- 2. disco x sitemap ----------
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


for domain, smpath in (("pt", "sitemap.xml"), ("en", "en/sitemap.xml")):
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
        print("   so no sitemap:", sorted(set(locs) - indexed)[:5])
        print("   so no disco  :", sorted(indexed - set(locs))[:5])
    alts_ok = all(len([a for a in u if a.tag.endswith("}link")]) == 3 for u in urls)
    ck(alts_ok, f"{label} 3 alternates hreflang por URL")
    ck((PT_URL if domain == "pt" else EN_URL) in locs, f"{label} contem a URL nova")
    # lastmod nao pode estar todo igual
    lm = re.findall(r"<s:lastmod>([^<]+)</s:lastmod>", raw)
    ck(len(set(lm)) > 1, f"{label} lastmod variado ({len(set(lm))} datas distintas)")

# ---------- 3. canonical / og:url em todas as paginas ----------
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
            bad_can.append(rel + " (nao e diretorio/index.html)")
        host = "https://en.jogomahjong.com/" if domain == "en" else "https://jogomahjong.com/"
        if domain == "en" and path.startswith("en/"):
            path = path[3:]
        want = host + path
        if can != want:
            bad_can.append(f"{rel}: {can} != {want}")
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
if og_wrong:
    print("   ", og_wrong[:6])

# ---------- 4. artigo PT / EN ----------
pt_html = open(os.path.join(ROOT, PT_ART), encoding="utf-8").read()
en_html = open(os.path.join(ROOT, EN_ART), encoding="utf-8").read()

for name, h, can, hub in (("PT", pt_html, PT_URL, "/cultura-mahjong/"), ("EN", en_html, EN_URL, "/culture-mahjong/")):
    ck("{{" not in h and "}}" not in h, f"{name} sem placeholders")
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
               "em suma", "por fim, conclui", "vamos mergulhar", "mergulhar no", "em conclusão"],
        "EN": ["in today", "when it comes to", "it is important to note", "it's important to note",
               "let's dive", "in conclusion", "delve", "unlock", "elevate", "seamless", "game-changer",
               "robust", "realm", "testament to", "furthermore", "moreover", "leverage", "tapestry"],
    }[name]
    hits = [b for b in banned if re.search(r"(?<![a-zà-ú])" + re.escape(b) + r"(?![a-zà-ú])", plain, re.I)]
    ck(not hits, f"{name} sem termos/frases banidas: {hits}")
    ck(plain.count("—") <= 2, f"{name} travessoes <= 2 ({plain.count('—')})")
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

ck('href="/jogar-mahjong/"' in pt_html and 'href="/cultura-mahjong/"' in pt_html, "PT cobre link_to (hub + solitario)")
ck('href="/jogar-mahjong/"' in en_html and 'href="/culture-mahjong/"' in en_html, "EN cobre link_to (hub + solitario)")

# ---------- 5. hubs ----------
hub_pt = open(os.path.join(ROOT, "cultura-mahjong", "index.html"), encoding="utf-8").read()
hub_en = open(os.path.join(ROOT, "en", "culture-mahjong", "index.html"), encoding="utf-8").read()
ck(PT_URL in hub_pt, "hub PT lista o artigo novo")
ck(EN_URL in hub_en, "hub EN lista o artigo novo")
ck("caligrafia" in hub_pt, "hub PT com titulo em portugues")
ck("Calligraphy" in hub_en, "hub EN com titulo em ingles")
n_pt = len(re.findall(r'<li><a href="https://jogomahjong.com/cultura-mahjong/', hub_pt))
n_en = len(re.findall(r'<li><a href="https://en.jogomahjong.com/culture-mahjong/', hub_en))
ck(n_pt == n_en and n_pt >= 26, f"hubs com o mesmo numero de artigos ({n_pt}/{n_en})")

# ---------- 6. CSV ----------
csv_txt = open(os.path.join(ROOT, "content", "keywords.csv"), encoding="utf-8").read()
row = [l for l in csv_txt.splitlines() if l.startswith("50,")][0]
ck("Gerado" in row and "2026-12-08" in row, "CSV linha 50 = Gerado 2026-12-08")
ck(csv_txt.count(",Gerado,") == 50, "CSV total Gerado: %d" % csv_txt.count(",Gerado,"))

# ---------- 7. paridade estrutural ----------
def skel(h):
    b = h.split('<article class="article">')[1].split("</article>")[0]
    return re.findall(r'class="([^"]+)"', b)

s_pt, s_en = skel(pt_html), skel(en_html)
ck(s_pt == s_en, f"paridade de classes PT/EN ({len(s_pt)}/{len(s_en)})")
ck(len(re.findall(r"<h2>", pt_html)) == len(re.findall(r"<h2>", en_html)),
   "H2 pareados: %d/%d" % (len(re.findall(r"<h2>", pt_html)), len(re.findall(r"<h2>", en_html))))
ck(len(re.findall(r"<li>", pt_html)) == len(re.findall(r"<li>", en_html)), "LI pareados")

# ---------- 8. shingle contra vizinhos ----------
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
    "PT": ["cultura-mahjong/mahjong-poesia-chinesa/index.html",
           "cultura-mahjong/mahjong-zodiaco-chines/index.html",
           "cultura-mahjong/mahjong-artes-cinema/index.html",
           "cultura-mahjong/significado-das-pecas-de-mahjong/index.html"],
    "EN": ["en/culture-mahjong/mahjong-chinese-poetry/index.html",
           "en/culture-mahjong/mahjong-chinese-zodiac/index.html",
           "en/culture-mahjong/mahjong-art-cinema/index.html",
           "en/culture-mahjong/meaning-of-mahjong-tiles/index.html"],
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
            print("   shingle", lang, rel, len(ov), list(ov)[:2])
    ck(total == 0, f"{lang} shingle 10 palavras contra vizinhos = {total}")

print()
print("FAILS:", len(fails), "| WARNS:", len(warns))
sys.exit(1 if fails else 0)
