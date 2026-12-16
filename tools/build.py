#!/usr/bin/env python3
"""Gera o site estático em ../site a partir de content.py.
Uso: python3 tools/build.py
"""
import html, os, shutil, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import SITE, ABOUT, EXPERIENCE, CASES, PESSOAIS  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site")
IMG = os.path.join(OUT, "img")
e = html.escape
SEARCH = ("Portfólio de direção de arte de Amanda Sancar, com projetos para marcas como Heineken, Sky, Sazón, "
          "American Express e Subway. Cada projeto abre uma página com texto e galeria de peças. "
          "Visual claro e limpo com toques de cor por projeto, tipografia grande e animações leves.")


def images_for(slug):
    d = os.path.join(IMG, slug)
    if not os.path.isdir(d):
        return []
    return sorted(f for f in os.listdir(d) if f.lower().endswith((".webp", ".jpg", ".png", ".gif")))


def head(title, desc, depth=0, og_img=None, body_class=""):
    p = "../" * depth
    og = f'<meta property="og:image" content="{SITE["url"]}/{og_img}">' if og_img else ""
    if og_img == "og.png":
        og += '<meta property="og:image:width" content="600"><meta property="og:image:height" content="600"><meta name="twitter:card" content="summary">'
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(SEARCH)}">
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
{og}
<meta name="theme-color" content="#FFFDF8">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=DM+Sans:ital,opsz,wght@0,9..40,400;0,9..40,500;0,9..40,700;1,9..40,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}style.css">
</head>
<body class="{body_class}">
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="nav">
  <a class="nav-mark" href="{p}index.html">amanda sancar<span>.</span></a>
  <nav class="nav-links">
    <a href="{p}index.html#trabalho">trabalhos</a>
    <a href="{p}index.html#pessoais">projetos pessoais</a>
    <a href="{p}index.html#sobre">sobre</a>
    <a class="nav-cta" href="{p}index.html#contato">bora conversar</a>
  </nav>
</header>
"""


def footer(depth=0):
    p = "../" * depth
    return f"""
<footer id="contato" class="contact">
  <div class="contact-inner">
    <p class="eyebrow">contato</p>
    <h2 class="contact-cta display reveal">{e(SITE["cta"])}</h2>
    <a class="contact-mail reveal" href="mailto:{e(SITE["email"])}">{e(SITE["email"])}</a>
    <div class="contact-links">
      <a class="pill" href="{e(SITE["instagram"])}" target="_blank" rel="noopener">Instagram ↗</a>
      <a class="pill" href="{e(SITE["linkedin"])}" target="_blank" rel="noopener">LinkedIn ↗</a>
    </div>
  </div>
  <div class="contact-foot"><span>© 2026 Amanda Sancar</span><span>{e(SITE["location"])}</span><a href="#top">voltar pro topo ↑</a></div>
</footer>
<script src="{p}main.js" defer></script>
</body>
</html>
"""


BADGE = """<svg class="badge" viewBox="0 0 200 200" aria-hidden="true">
  <defs><path id="circ" d="M100,100 m-74,0 a74,74 0 1,1 148,0 a74,74 0 1,1 -148,0"/></defs>
  <circle cx="100" cy="100" r="98" fill="#FFFDF8" stroke="#1B1A1F" stroke-width="2"/>
  <text><textPath href="#circ" textLength="455" lengthAdjust="spacingAndGlyphs">DIRETORA DE ARTE ✦ DIRETORA DE ARTE ✦ </textPath></text>
  <path class="badge-star" d="M100 70 L108 92 L131 92 L112 106 L119 129 L100 115 L81 129 L88 106 L69 92 L92 92 Z"/>
</svg>"""


def rows_html(cases):
    rows = []
    for n, c in enumerate(cases, 1):
        imgs = images_for(c["slug"])
        cf = c.get("cover", imgs[0] if imgs else None)
        cover, shape = "", ""
        if cf:
            rel = cf if "/" in cf else f'{c["slug"]}/{cf}'
            w, h = Image.open(os.path.join(IMG, rel)).size
            shape = ""
            cover = f'<img src="img/{rel}" alt="" loading="lazy">'
        rows.append(f"""
    <li class="row reveal" style="--accent:{c['accent']}">
      <a href="trabalhos/{c['slug']}.html">
        <span class="row-img{shape}">{cover}</span>
        <span class="row-info">
          <span class="row-n display">{n:02d}</span>
          <span class="row-meta"><span class="chip chip-accent">{e(c['client'])}</span><span class="chip">{e(c['year'])}</span></span>
          <span class="row-title display">{e(c['title'])}</span>
          <span class="row-text">{e(c['body'][0][:170].rsplit(' ', 1)[0])}…</span>
          <span class="row-cta">ver projeto <b>→</b></span>
        </span>
      </a>
    </li>""")
    return "".join(rows)


def build_index():
    rows = [rows_html(CASES)]
    pessoais = f"""
  <section id="pessoais" class="work work-personal">
    <div class="section-head"><h2 class="display">Projetos Pessoais</h2>
      <p>Ideias, estudos e exercícios criativos fora do dia a dia de agência.</p></div>
    <ul class="rows">{rows_html(PESSOAIS)}
    </ul>
  </section>
""" if PESSOAIS else ""
    exp = "".join(f"""
      <li class="reveal"><span class="exp-when">{e(w)}</span><span class="exp-where"><b>{e(co)}</b><br>{e(r)}</span><span class="exp-what">{e(d)}</span></li>"""
                  for w, co, r, d in EXPERIENCE)
    about = "".join(f"<p>{e(p)}</p>" for p in ABOUT)
    facts = "".join(f'<li class="fact f{i % 5}">{e(f)}</li>' for i, f in enumerate(SITE["facts"]))
    words = ["Heineken", "Sazón", "SKY", "American Express", "Subway", "PetGrows", "Canon", "KAYAK", "Bimbo", "Nissin", "Hisamitsu"]
    marquee = "".join(f"<span>{e(w)}</span><i>✦</i>" for w in words)
    first, last = SITE["name"].split(" ", 1)
    letters = lambda w, o: "".join(f'<span class="ch" style="--i:{i + o}">{e(ch)}</span>' for i, ch in enumerate(w))
    rot = "".join(f"<span>{e(w)}</span>" for w in SITE["rotator"])
    body = f"""
<main id="conteudo">
  <section class="hero" id="top">
    <div class="hero-top">
      <p class="hello"><span class="dot"></span>{e(SITE['location'])}</p>
      <p class="hero-rot"><span class="rot" aria-live="polite">{rot}</span></p>
    </div>
    <h1 class="hero-name display" aria-label="{e(SITE['name'])}" data-name>
      <span class="line">{letters(first, 0)}</span>
      <span class="line">{letters(last, len(first))}<span class="ch period" style="--i:{len(first) + len(last)}">.</span></span>
    </h1>
    <div class="hero-sub">
      <a class="btn" href="#trabalho">ver trabalhos ↓</a>
    </div>
  </section>

  <div class="marquee" aria-hidden="true"><div class="marquee-track">{marquee * 3}</div></div>

  <section id="trabalho" class="work">
    <div class="section-head"><h2 class="display">Trabalhos</h2>
      <p>Campanhas, identidades e ideias que saíram do papel.</p></div>
    <ul class="rows">{''.join(rows)}
    </ul>
  </section>
{pessoais}
  <section id="sobre" class="about">
    <div class="about-grid">
      <figure class="about-photo reveal"><img src="img/amanda.jpg" alt="Amanda Sancar trabalhando" loading="lazy"><figcaption class="fact f0">{e(SITE['role'])}</figcaption></figure>
      <div class="about-text reveal">
        <h2 class="display">{e(SITE['about_title'])}</h2>
        {about}
        <ul class="facts">{facts}</ul>
      </div>
    </div>
  </section>

  <section class="exp-wrap">
    <h2 class="display">Por onde passei</h2>
    <ul class="exp">{exp}
    </ul>
  </section>
</main>
"""
    desc = f"{SITE['name']} — {SITE['role']}. {SITE['tagline'].capitalize()}. Portfólio de direção de arte."
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(head(f"{SITE['name']} — {SITE['role']}", desc, 0, "og.png", "home") + body + footer(0))


def classify(r, first):
    if r >= 2.2 or (first and r >= 1.25):
        return "full"
    if r >= 1.25:
        return "half"
    return "third"  # quadradas e verticais: 3 por linha


def gallery_items(c, imgs):
    items = []
    for k, f in enumerate(imgs):
        w, h = Image.open(os.path.join(IMG, c["slug"], f)).size
        items.append([f, w, h, classify(w / h, k == 0)])
    # equilibra linhas: grupos seguidos de "third" que sobram 1 ou 2 viram metades
    i = 0
    while i < len(items):
        if items[i][3] != "third":
            i += 1
            continue
        j = i
        while j < len(items) and items[j][3] == "third":
            j += 1
        n = j - i
        if n % 3 == 2:
            for t in items[j - 2:j]:
                t[3] = "half"
        elif n % 3 == 1:
            for t in items[max(i, j - 4):j]:
                t[3] = "half"
        i = j
    # metade sozinha no fim de um grupo vira largura total
    i = 0
    while i < len(items):
        if items[i][3] != "half":
            i += 1
            continue
        j = i
        while j < len(items) and items[j][3] == "half":
            j += 1
        if (j - i) % 2 == 1:
            items[j - 1][3] = "full"
        i = j
    anim = []
    for a in c.get("animated", []):
        W, H = 1080, 1920
        lay = ""
        for l in a["layers"]:
            x0, y0, x1, y1 = l["box"]
            st = f'left:{x0 / W * 100:.3f}%;top:{y0 / H * 100:.3f}%;width:{(x1 - x0) / W * 100:.3f}%;height:{(y1 - y0) / H * 100:.3f}%'
            src = f"../img/{c['slug']}/{l['src']}"
            if "a-u" in l["anim"]:
                lay += f'<img class="ar a-u-bot" src="{src}" alt="" style="{st}"><img class="ar a-u-top" src="{src}" alt="" style="{st}">'
            else:
                lay += f'<img class="ar {l["anim"]}" src="{src}" alt="" style="{st}">'
        anim.append((f'<figure class="g third anim reveal"><img src="../img/{c["slug"]}/{a["bg"]}" alt="{e(c["client"] + " — " + a["alt"])}" width="1080" height="1920" loading="lazy">{lay}</figure>', 2))
    for t, size in zip(items, c.get("layout", [])):
        t[3] = size
    gal = []
    for k, (f, w, h, size) in enumerate(items):
        src = f"../img/{c['slug']}/{f}"
        alt = f"{c['client']} — {c['title']}, peça {k + 1}"
        vid = c.get("videos", {}).get(f)
        if vid:
            gal.append((f'<figure class="g {size} reveal"><video src="../img/{c['slug']}/{vid}" poster="{src}" width="{w}" height="{h}" autoplay muted loop playsinline aria-label="{e(alt)}"></video></figure>', SPAN[size]))
        else:
            gal.append((f'<figure class="g {size} reveal"><img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy"></figure>', SPAN[size]))
    return anim + gal


SPAN = {"full": 6, "half": 3, "third": 2}


def case_flow(c, imgs):
    """Imagens primeiro, textos curtos intercalados entre as linhas da galeria."""
    items = gallery_items(c, imgs)
    # agrupa em linhas de 6 colunas
    rows, cur, used = [], [], 0
    for h, sp in items:
        cur.append(h); used += sp
        if used >= 6:
            rows.append("".join(cur)); cur, used = [], 0
    if cur:
        rows.append("".join(cur))
    lead_cls = "" if c.get("extra_first") else ' class="case-lead"'
    texts = [f'<div class="g-text reveal"><p{lead_cls}>{e(c["body"][0])}</p></div>']
    for k, p in enumerate(c["body"][1:]):
        texts.append(f'<div class="g-text reveal"><p>{e(p)}</p></div>')
    if c["highlights"]:
        hl = "".join(f"<li>{e(h)}</li>" for h in c["highlights"])
        texts.append(f'<div class="g-text reveal"><ul class="highlights">{hl}</ul></div>')
    if not rows:
        return "".join(texts)
    # 1ª linha de imagens, depois o lead; o resto dos textos espalhado entre as linhas seguintes
    out = [rows[0], texts[0]]
    rest_rows, rest_txt = rows[1:], texts[1:]
    n, m = len(rest_txt), len(rest_rows)
    after = {}
    if m > n:
        for k in range(n):
            after.setdefault(max(0, (k + 1) * m // (n + 1) - 1), []).append(rest_txt[k])
        leftover = []
    else:
        for k in range(m - 1):
            after.setdefault(k, []).append(rest_txt[k])
        leftover = rest_txt[max(0, m - 1):]
    for ri, r in enumerate(rest_rows):
        out.append(r)
        out += after.get(ri, [])
        if ri == m - 2:
            out += leftover
            leftover = []
    out += leftover
    # junta blocos de texto vizinhos num só
    merged = []
    for h in out:
        if merged and h.startswith('<div class="g-text') and merged[-1].startswith('<div class="g-text'):
            merged[-1] = merged[-1][:-len("</div>")] + h[h.index(">") + 1:]
        else:
            merged.append(h)
    return "".join(merged)


def extra_flow(c):
    """Bloco extra opcional (lista de ("img", arquivo, tamanho) / ("txt", texto)), na ordem dada."""
    out = []
    for k, it in enumerate(c.get("extra", [])):
        if it[0] in ("txt", "lead"):
            first = it[0] == "lead" or (c.get("extra_first") and not any(x.startswith('<div class="g-text') for x in out))
            cls = ' class="case-lead"' if first else ""
            h = f'<div class="g-text reveal"><p{cls}>{e(it[1])}</p></div>'
            if out and out[-1].startswith('<div class="g-text'):
                out[-1] = out[-1][:-len("</div>")] + h[h.index(">") + 1:]
            else:
                out.append(h)
        elif it[0] == "html":
            out.append(f'<figure class="g full reveal">{it[1]}</figure>')
        elif it[0] == "row":
            # peças lado a lado com a mesma altura (largura proporcional ao formato)
            figs = ""
            for f, label in it[1]:
                w, h = Image.open(os.path.join(IMG, c["slug"], f)).size
                figs += f'<figure style="flex:{w / h:.4f}"><img src="../img/{c["slug"]}/{f}" alt="{e(c.get("alt_label", c["title"]))}, {e(label)}" width="{w}" height="{h}" loading="lazy"><figcaption>{e(label)}</figcaption></figure>'
            extra_cls = (" " + it[2]) if len(it) > 2 else ""
            out.append(f'<div class="g full g-row{extra_cls} reveal">{figs}</div>')
        elif it[0] == "video":
            f, size, poster = it[1], it[2], it[3]
            w, h = Image.open(os.path.join(IMG, c["slug"], poster)).size
            src = f"../img/{c['slug']}"
            out.append(f'<figure class="g {size} reveal"><video src="{src}/{f}" poster="{src}/{poster}" width="{w}" height="{h}" autoplay muted loop playsinline aria-label="{e(c.get("alt_label", c["title"]))}, vídeo"></video></figure>')
        else:
            f, size = it[1], it[2]
            w, h = Image.open(os.path.join(IMG, c["slug"], f)).size
            alt = f"{c.get('alt_label', c['client'] + ' — BBB 26')}, imagem {k + 1}"
            out.append(f'<figure class="g {size} reveal"><img src="../img/{c["slug"]}/{f}" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy"></figure>')
    return "".join(out)


def build_case(i, c, group=None, anchor="trabalho"):
    group = group or CASES
    nxt = group[(i + 1) % len(group)] if len(group) > 1 else CASES[0]
    imgs = images_for(c["slug"])
    tags = "".join(f'<span class="chip">{e(t)}</span>' for t in c["tags"])
    page = f"""
<main id="conteudo" class="case" style="--accent:{c['accent']}">
  <section class="case-hero" id="top">
    <a class="back pill" href="../index.html#{anchor}">← todos os projetos</a>
    <p class="case-client"><span class="chip chip-accent">{e(c['client'])}</span> <span class="chip">{e(c['year'])}</span></p>
    <h1 class="case-title display">{e(c['title'])}</h1>
    <p class="case-tags">{tags}</p>
  </section>
  <section class="gallery">{extra_flow(c) if c.get("only_extra") else (extra_flow(c) + case_flow(c, imgs)) if c.get("extra_first") else (case_flow(c, imgs) + extra_flow(c))}</section>
  <a class="next" href="{nxt['slug']}.html" style="--accent:{nxt['accent']}">
    <span class="eyebrow">próximo projeto</span>
    <span class="next-title display">{e(nxt['title'])} →</span>
    <span class="next-client">{e(nxt['client'])}</span>
  </a>
</main>
"""
    og = f"img/{c['slug']}/{imgs[0]}" if imgs else (f"img/{c['cover']}" if "/" in c.get("cover", "") else "img/amanda.jpg")
    with open(os.path.join(OUT, "trabalhos", c["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(head(f"{c['title']} — {c['client']} | {SITE['name']}", c["body"][0][:155], 1, og, "case-page") + page + footer(1))


def main():
    os.makedirs(os.path.join(OUT, "trabalhos"), exist_ok=True)
    os.makedirs(IMG, exist_ok=True)
    for name in ("style.css", "main.js", "favicon.svg", "og.png"):
        shutil.copy(os.path.join(HERE, "assets", name), os.path.join(OUT, name))
    with open(os.path.join(OUT, "CNAME"), "w") as f:
        f.write("amandasancar.com\n")
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    build_index()
    for i, c in enumerate(CASES):
        build_case(i, c)
    for i, c in enumerate(PESSOAIS):
        build_case(i, c, PESSOAIS, "pessoais")
    print("ok:", OUT, {c["slug"]: len(images_for(c["slug"])) for c in CASES})


if __name__ == "__main__":
    main()
