# Genera las páginas de "Listas del barroco por compositor".
# Uso: python3 -I gen_compositores.py CARPETA_DATOS CARPETA_SALIDA
import json, sys, os, re, html, glob, unicodedata, collections

DATA, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(s or "", quote=True)
MAX = 40000  # bytes por página

ORDER = ["T1.json", "T2.json", "T3.json", "A.json", "B.json", "C1.json", "C2.json", "D1.json", "D2.json"]
comps = []
for f in ORDER:
    d = json.load(open(os.path.join(DATA, f), encoding="utf-8"))
    for c in d["composers"]:
        c["main"] = d["group"].startswith("T")
        comps.append(c)

SCHOOLS = [  # (escuela en los datos, archivo base, título, subtítulo)
    ("Escuela italiana", "italiana", "Escuela italiana", "Florencia, Venecia, Roma, Nápoles, Bolonia y los italianos de fuera"),
    ("Escuela francesa", "francesa", "Escuela francesa", "Del air de cour a Rameau"),
    ("Escuela alemana y austriaca", "alemana-austriaca", "Escuela alemana y austriaca", "Sajonia, el norte hanseático, el sur y Viena"),
    ("Escuela inglesa", "inglesa", "Escuela inglesa", "Del consort de violas al Londres de Händel"),
    ("Escuela ibérica (España y Portugal)", "iberica", "Escuela ibérica", "España y Portugal"),
    ("Escuela hispanoamericana (virreinatos)", "hispanoamericana", "Escuela hispanoamericana", "Virreinatos de Nueva España, Perú y Nuevo Reino de Granada, misiones"),
    ("Países Bajos y Flandes", "paises-bajos-flandes", "Países Bajos y Flandes", "Ámsterdam, Bruselas, Amberes, La Haya"),
    ("Europa central y del este", "europa-central-este", "Europa central y del este", "Bohemia, Polonia, Hungría, Rusia y Ucrania"),
    ("Otras escuelas y cruces", "otras-escuelas", "Otras escuelas y cruces", "Escandinavia, Dalmacia y Oriente"),
    ("Compositoras del barroco", "compositoras", "Compositoras del barroco", "De los conventos de Lombardía a la corte de Berlín"),
]
SCH = {s[0]: s for s in SCHOOLS}

def ascii_slug(s):
    s = re.sub(r"\(.*?\)|“.*?”|,.*$", "", s)
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

def clean_name(n):
    n = re.sub(r"\(.*?\)", "", n.split(",")[0])
    n = re.sub(r"[“”\"«»]", "", n)
    n = re.sub(r"\bel Grande\b", "", n)
    return re.sub(r"\s+", " ", n).strip()

last = collections.Counter(clean_name(c["name"]).split()[-1] for c in comps)
for c in comps:
    cn = clean_name(c["name"])
    parts = cn.split()
    c["who"] = parts[-1] if last[parts[-1]] == 1 and len(parts) > 1 else cn
    if c["who"] == "Händel": c["who"] = "Handel"
    c["slug"] = ascii_slug(c["name"])
    c["n"] = sum(len(s["works"]) for s in c["sections"])
assert len({c["slug"] for c in comps}) == len(comps)

def query(c, w):
    if w.get("q"): return w["q"]
    t = re.sub(r"\((?=[^)]*[a-záéíóúñ]{3})[^)]*\)", " ", w["t"])  # quita traducciones entre paréntesis
    t = re.sub(r"[«»“”\"]", "", t)
    return re.sub(r"\s+", " ", f"{c['who']} {t} {w.get('cat','')}").strip()

CAT = re.compile(r"\b((?:BWV|HWV|RV|TWV|SWV|BuxWV|LWV|ZWV|SV|Z|H|K|P|QV|FbWV|SwWV|op\.)\s?\d[\w\.\-–:,/ ºn]*)")

CSS = r"""
:root{color-scheme:light dark;--bg:#fbf7f0;--ink:#2a2220;--muted:#6b5d55;--line:#d8c8ad;--card:#fffdf9;--gold:#9a6b12;--wine:#7a1f2b;--teal:#245e63;--hl:#ffe08a}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#191514;--ink:#efe7dc;--muted:#b4a79a;--line:#4d4339;--card:#241e1c;--gold:#e0b45a;--wine:#e0848f;--teal:#7cc3c8;--hl:#7a5c00}}
:root[data-theme=dark]{color-scheme:dark;--bg:#191514;--ink:#efe7dc;--muted:#b4a79a;--line:#4d4339;--card:#241e1c;--gold:#e0b45a;--wine:#e0848f;--teal:#7cc3c8;--hl:#7a5c00}
:root[data-theme=light]{color-scheme:light}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--ink);font:15.5px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--wine)}
.w{max-width:880px;margin:0 auto;padding:18px 18px 40px}
.crumb{font-size:13px;color:var(--muted);margin:0 0 8px}
h1{font-family:Georgia,"Times New Roman",serif;font-weight:600;font-size:clamp(26px,5vw,36px);margin:0 0 4px;color:var(--wine)}
h2{font-family:Georgia,serif;font-weight:600;color:var(--gold);font-size:21px;margin:26px 0 8px}
h3{font-family:Georgia,serif;font-weight:600;font-size:19px;margin:0;color:var(--teal)}
.meta{color:var(--muted);font-size:13.5px;margin:0 0 10px}
.intro{margin:8px 0 14px}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--line);margin-bottom:6px}
.bar input{font:inherit;width:100%;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:7px 14px}
.toc{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0 4px;padding:0;list-style:none}
.toc a{font-size:13px;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:3px 10px;background:var(--card)}
ol.l{list-style:none;counter-reset:o;margin:0;padding:0}
ol.l>li{counter-increment:o;position:relative;background:var(--card);border:1px solid var(--line);border-radius:10px;margin:6px 0;padding:8px 40px 8px 44px;cursor:pointer}
ol.l>li::before{content:counter(o);position:absolute;left:12px;top:9px;width:22px;text-align:right;color:var(--muted);font-variant-numeric:tabular-nums;font-size:13px}
ol.l>li::after{content:"▶";position:absolute;right:14px;top:10px;font-size:11px;color:var(--teal)}
ol.l>li.open::after{content:"✕"}
ol.l>li:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.t{font-weight:600}
.c{font-variant-numeric:tabular-nums;background:color-mix(in srgb,var(--gold) 16%,transparent);border-radius:4px;padding:0 4px;font-size:13px;white-space:nowrap;margin-left:6px}
.y{color:var(--muted);font-size:13px;margin-left:6px}
.why{display:block;color:var(--muted);font-size:14px;margin-top:2px}
.ls{display:flex;flex-wrap:wrap;gap:6px;margin-top:7px}
.ls a{font-size:13px;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:3px 11px;color:var(--ink);background:var(--bg)}
.ls a:hover{border-color:var(--wine)}
.sec{font-size:14px;font-weight:600;color:var(--gold);margin:16px 0 2px;text-transform:uppercase;letter-spacing:.04em}
.comp{border-top:2px solid var(--line);padding-top:16px;margin-top:22px}
.comp .meta{margin:2px 0 4px}
.own{display:block;background:var(--card);border:1.5px solid var(--teal);border-radius:12px;padding:12px 14px;text-decoration:none;color:var(--ink);margin:6px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:10px}
.card{display:flex;flex-direction:column;gap:2px;text-decoration:none;color:var(--ink);background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:12px 14px}
.card:hover,.own:hover{border-color:var(--wine)}
.card b{font-family:Georgia,serif;color:var(--wine);font-size:16.5px}
.card span{font-size:13px;color:var(--muted)}
ul.all{columns:2 260px;padding-left:18px;margin:4px 0}
ul.all li{break-inside:avoid;margin:2px 0}
ul.all small{color:var(--muted)}
.hide{display:none!important}
footer{color:var(--muted);font-size:13px;margin-top:30px;border-top:1px solid var(--line);padding-top:10px}
"""

JS = r"""(function(){
function q(li){return li.getAttribute('data-q');}
function open(li){var b=li.querySelector('.ls');
 if(b){b.hidden=!b.hidden;li.classList.toggle('open',!b.hidden);return;}
 var s=encodeURIComponent(q(li));b=document.createElement('span');b.className='ls';
 [['YouTube','https://www.youtube.com/results?search_query='],['Spotify','https://open.spotify.com/search/'],['YouTube Music','https://music.youtube.com/search?q=']].forEach(function(x){
  var a=document.createElement('a');a.href=x[1]+s;a.target='_blank';a.rel='noopener';a.textContent='▶ '+x[0];b.appendChild(a);});
 li.appendChild(b);li.classList.add('open');}
document.addEventListener('click',function(e){if(e.target.closest('a'))return;var li=e.target.closest('ol.l>li');if(li)open(li);});
document.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.matches('ol.l>li')){e.preventDefault();open(e.target);}});
var f=document.getElementById('f');if(!f)return;
function n(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
f.addEventListener('input',function(){var t=n(f.value.trim());
 document.querySelectorAll('[data-s]').forEach(function(el){var hit=!t||n(el.textContent).indexOf(t)>=0;el.classList.toggle('hide',!hit);});
 document.querySelectorAll('.comp').forEach(function(c){var h=c.querySelector('[data-s]');if(t&&h&&h.tagName!=='LI'&&!h.classList.contains('hide'))c.querySelectorAll('[data-s]').forEach(function(x){x.classList.remove('hide');});});
 document.querySelectorAll('.comp,.grp').forEach(function(c){var any=!t||c.querySelector('[data-s]:not(.hide)');c.classList.toggle('hide',!any);});});
})();"""

SEARCH = ("Listas de escucha de música barroca por compositor, en español: 232 compositores y compositoras de 1600 a 1750, "
          "de Bach, Vivaldi y Händel a los maestros de capilla de los virreinatos, con unas 1.300 obras en orden de escucha, "
          "número de catálogo y una línea de por qué escuchar cada una, y enlaces a YouTube, Spotify y YouTube Music.")

def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(SEARCH)}">
<style>{CSS}</style></head>
<body><div class="w">{body}
<footer>Listas basadas en el “Mapa del barroco por escuelas” y ampliadas obra por obra (24 de diciembre de 2026). Toca una obra (▶) para buscarla en YouTube, Spotify o YouTube Music: los enlaces abren la búsqueda con el compositor y la obra ya escritos. Los números de catálogo van resaltados; donde no hay uno fiable se deja en blanco.</footer>
</div><script>{JS}</script></body></html>"""

def works_html(c, sections, sec_titles=True):
    s = ""
    for sec in sections:
        if sec_titles and (len(sections) > 1 or sec["title"] != "Lista de escucha"):
            s += f'<p class="sec">{E(sec["title"])}</p>'
        s += '<ol class="l">'
        for w in sec["works"]:
            cat = f'<span class="c">{E(w["cat"])}</span>' if w.get("cat") else ""
            y = f'<span class="y">{E(w["y"])}</span>' if w.get("y") else ""
            s += (f'<li tabindex="0" data-s data-q="{E(query(c, w))}" title="Toca para escuchar">'
                  f'<span class="t">{E(w["t"])}</span>{cat}{y}<span class="why">{E(w["why"])}</span></li>')
        s += "</ol>"
    return s

def comp_meta(c):
    bits = [c["dates"]] + ([c["where"]] if c.get("where") else [])
    return " · ".join(bits)

def school_file(c, part=None):
    return SCH[c["school"]][1]

files_by_school = {}
FULL = {"johann-sebastian-bach": ("bach-obra-completa/index.html", "Obra completa de Bach",
         "Todo el catálogo BWV, 1.511 entradas por categorías, con buscador y enlaces para escuchar cada obra →"),
        "antonio-vivaldi": ("vivaldi-obra-completa/index.html", "Obra completa de Vivaldi",
         "Todo el catálogo RV, 860 entradas por géneros, con buscador y enlaces para escuchar cada obra →"),
        "georg-friedrich-handel": ("handel-obra-completa/index.html", "Obra completa de Händel",
         "Todo el catálogo HWV, 662 entradas por géneros, con buscador y enlaces para escuchar cada obra →"),
        "domenico-scarlatti": ("scarlatti-obra-completa/index.html", "Obra completa de Scarlatti",
         "Las 555 sonatas del catálogo K, con tonalidad, tempo y números de Longo y Pestelli, buscador y enlaces para escuchar cada una →")}
FULL["johann-sebastian-bach"] += ("Catálogo BWV completo",)
FULL["antonio-vivaldi"] += ("Catálogo RV completo",)
FULL["georg-friedrich-handel"] += ("Catálogo HWV completo",)
FULL["domenico-scarlatti"] += ("Las 555 sonatas K",)
import glob as _glob
for _m in sorted(_glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), "obra-*", "meta.json"))):
    _M = json.load(open(_m, encoding="utf-8"))
    _n = sum(1 for _l in open(os.path.join(os.path.dirname(_m), "obras.txt"), encoding="utf-8") if _l.strip())
    _n = f"{_n:,}".replace(",", ".")
    _cat = _M["prefijo"] if _M["slug"] not in ("alessandro-scarlatti", "giovanni-battista-pergolesi", "barbara-strozzi", "arcangelo-corelli") else ""
    FULL[_M["slug"]] = (_M["carpeta"] + "/index.html", "Obra completa de " + _M["nombre"],
        (f"El catálogo {_cat}: " if _cat else "Su catálogo: ") + f"{_n} entradas por géneros, con buscador y enlaces para escuchar cada obra →",
        (f"Catálogo {_cat} completo" if _cat else "Catálogo completo"))
def full_link(c):
    if c["slug"] not in FULL: return ""
    h, t, d = FULL[c["slug"]][:3]
    return f'<a class="own" href="{h}"><h3>{E(t)}</h3>{E(d)}</a>'


# ---- páginas propias ----
for c in comps:
    if not c["main"]: continue
    s = SCH[c["school"]]
    body = (f'<p class="crumb"><a href="index.html">← Todos los compositores</a> · <a href="{s[1]}.html">{E(s[2])}</a></p>'
            f'<h1>{E(c["name"])}</h1><p class="meta">{E(comp_meta(c))} · {c["n"]} obras</p>'
            f'<p class="intro">{E(c["intro"])}</p>{full_link(c)}'
            '<ul class="toc">' + "".join(f'<li><a href="#s{i}">{E(x["title"])}</a></li>' for i, x in enumerate(c["sections"])) + '</ul>'
            '<div class="bar"><input id="f" type="search" placeholder="Filtrar obras…" aria-label="Filtrar obras"></div>')
    for i, sec in enumerate(c["sections"]):
        body += f'<h2 id="s{i}">{E(sec["title"])}</h2>' + works_html(c, [sec], sec_titles=False)
    open(os.path.join(OUT, c["slug"] + ".html"), "w", encoding="utf-8").write(page(f'{clean_name(c["name"])}: lista de escucha · Barroco por compositor', body))

# ---- páginas por escuela (se parten si pasan de MAX) ----
def comp_block(c):
    if c["main"]:
        return (f'<div class="comp" id="{c["slug"]}"><a class="own" href="{c["slug"]}.html" data-s><h3>{E(c["name"])}</h3>'
                f'<span class="meta">{E(comp_meta(c))}</span><br>Lista completa en su página propia: {c["n"]} obras en {len(c["sections"])} secciones →</a></div>')
    return (f'<div class="comp" id="{c["slug"]}"><h3 data-s>{E(c["name"])}</h3><p class="meta">{E(comp_meta(c))}</p>'
            f'<p class="intro">{E(c["intro"])}</p>{works_html(c, c["sections"])}</div>')

school_pages = {}  # escuela -> [(archivo, [compositores])]
for key, base, title, sub in SCHOOLS:
    members = [c for c in comps if c["school"] == key]
    # orden: el de los datos del mapa, con los principales en su lugar por subsección y fecha
    members.sort(key=lambda c: (c.get("sub") or "", int(re.search(r"\d{4}", c["dates"]).group()) if re.search(r"\d{4}", c["dates"]) else 9999))
    subs_order = []
    for c in members:
        if (c.get("sub") or "") not in subs_order: subs_order.append(c.get("sub") or "")
    # respeta el orden de subsecciones de los datos originales (no alfabético)
    orig = []
    for f in ["A.txt", "B.txt", "C1.txt", "C2.txt", "D1.txt", "D2.txt"]:
        for line in open(os.path.join(DATA, f), encoding="utf-8"):
            m = re.match(r"\[(.*?) \| (.*?)\] ", line)
            if m and m.group(1) == key and m.group(2) not in orig: orig.append(m.group(2))
    for c in members:
        if (c.get("sub") or "") not in orig: orig.append(c.get("sub") or "")
    members.sort(key=lambda c: (orig.index(c.get("sub") or ""), int(re.search(r"\d{4}", c["dates"]).group()) if re.search(r"\d{4}", c["dates"]) else 9999))
    chunks, cur, size = [], [], 0
    for c in members:
        b = len(comp_block(c).encode())
        if cur and size + b > MAX - 9000:
            chunks.append(cur); cur, size = [], 0
        cur.append(c); size += b
    if cur: chunks.append(cur)
    names = [base + ".html"] + [f"{base}-{i+1}.html" for i in range(1, len(chunks))]
    school_pages[key] = list(zip(names, chunks))
    for c_ in members:
        for fn, ch in school_pages[key]:
            if c_ in ch: c_["page"] = fn

for key, base, title, sub in SCHOOLS:
    pages = school_pages[key]
    for pi, (fn, ch) in enumerate(pages):
        nav = ""
        if len(pages) > 1:
            nav = '<ul class="toc">' + "".join(
                f'<li><a href="{f2}">{"Parte " + str(j+1)}: {E(clean_name(c2[0]["name"]).split()[-1])} a {E(clean_name(c2[-1]["name"]).split()[-1])}</a></li>'
                for j, (f2, c2) in enumerate(pages)) + "</ul>"
        nw = sum(c["n"] for c in ch)
        body = (f'<p class="crumb"><a href="index.html">← Todos los compositores</a></p>'
                f'<h1>{E(title)}</h1><p class="meta">{E(sub)} · {len(ch)} {"compositoras" if key.startswith("Compositoras") else "compositores"} · {nw} obras'
                f'{f" · parte {pi+1} de {len(pages)}" if len(pages) > 1 else ""}</p>{nav}'
                '<ul class="toc">' + "".join(f'<li><a href="#{c["slug"]}">{E(clean_name(c["name"]))}</a></li>' for c in ch) + '</ul>'
                '<div class="bar"><input id="f" type="search" placeholder="Filtrar compositores u obras…" aria-label="Filtrar"></div>')
        cur_sub = None
        for c in ch:
            if (c.get("sub") or "") != cur_sub:
                cur_sub = c.get("sub") or ""
                if cur_sub: body += f'<h2>{E(cur_sub)}</h2>'
            body += comp_block(c)
        open(os.path.join(OUT, fn), "w", encoding="utf-8").write(page(f"{title}: listas por compositor · Barroco", body))

# ---- índice ----
mains = [c for c in comps if c["main"]]
cards = "".join(f'<a class="card" href="{c["slug"]}.html" data-s><b>{E(clean_name(c["name"]))}</b><span>{E(c["dates"])} · {c["n"]} obras</span></a>' for c in mains)
fulls = " · ".join(f'<a href="{FULL[k][0]}">{E(FULL[k][1].replace("Obra completa de ", ""))}</a>' for k in FULL)
groups = ""
for key, base, title, sub in SCHOOLS:
    members = [c for p in school_pages[key] for c in p[1]]
    nw = sum(c["n"] for c in members)
    li = "".join(f'<li data-s><a href="{c["slug"] + ".html" if c["main"] else c["page"] + "#" + c["slug"]}">{E(c["name"])}</a> <small>{E(c["dates"])}</small></li>' for c in members)
    groups += (f'<div class="grp"><h2><a href="{base}.html" style="color:inherit;text-decoration:none">{E(title)}</a></h2>'
               f'<p class="meta">{E(sub)} · {len(members)} · {nw} obras</p><ul class="all">{li}</ul></div>')
total_w = sum(c["n"] for c in comps)
body = (f'<h1>El barroco por compositor</h1>'
        f'<p class="meta">{len(comps)} compositores y compositoras · {total_w} obras · 1600–1750</p>'
        '<p class="intro">Una lista de escucha para cada compositor del mapa del barroco: sus obras esenciales en un orden pensado para escuchar, '
        'de la puerta de entrada más accesible a lo más especializado, cada una con su número de catálogo y una línea sobre qué tiene de especial. '
        'Toca cualquier obra para abrirla en YouTube, Spotify o YouTube Music.</p>'
        '<div class="bar"><input id="f" type="search" placeholder="Buscar un compositor…" aria-label="Buscar un compositor"></div>'
        f'<h2>Los grandes, con página propia</h2><div class="grid">{cards}</div>'
        f'<h2>Obra completa, catálogo por catálogo</h2><p class="intro">Cada obra de su catálogo, con buscador y enlaces para escucharla: {fulls}.</p>'
        f'<h2 style="color:var(--wine)">Todos, por escuela</h2>{groups}')
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page("El barroco por compositor: listas de escucha", body))

for f in sorted(os.listdir(OUT)):
    if f.endswith(".html"):
        print(f, os.path.getsize(os.path.join(OUT, f)))
