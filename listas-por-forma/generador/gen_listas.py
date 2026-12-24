"""Genera las listas de reproducción por forma e instrumento.
Uso: python3 gen_listas.py MAPA_JSON SALIDA
"""
import json, sys, re, html, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import datos

MAPA, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(s or "", quote=True)

# fechas de vida desde el mapa por escuelas, más algunas que no están en él
FECHAS = {}
def walk(bl):
    for b in bl:
        if b["type"] == "table":
            head = [h.lower() for h in b["head"]]
            if "fechas" in head:
                i = head.index("fechas")
                for r in b["rows"]:
                    FECHAS.setdefault(r[0], r[i])
doc = json.load(open(MAPA))
for s in doc["sections"]:
    walk(s["blocks"])
    for sub in s.get("subs", []):
        walk(sub["blocks"])
FECHAS["François Couperin"] = FECHAS.get("François Couperin “el Grande”", "1668–1733")
FECHAS["Pablo Bruna"] = "1611–1679"
EXTRA = {
    "Alessandro Piccinini": "1566–1638", "Johannes Hieronymus Kapsberger": "c. 1580–1651",
    "Francesco Corbetta": "c. 1615–1681", "Robert de Visée": "c. 1655–1732",
    "Silvius Leopold Weiss": "1687–1750", "Denis Gaultier": "1603–1672",
    "Lucas Ruiz de Ribayaz": "1626–después de 1677", "Tobias Hume": "c. 1569–1645",
    "Johann Schenck": "1660–después de 1712", "Johann Paul von Westhoff": "1656–1705",
    "Carlo Farina": "c. 1600–1639", "Michel Blavet": "1700–1768",
    "Philipp Friedrich Böddecker": "1607–1683", "Andrea Falconieri": "c. 1585–1656",
    "Tarquinio Merula": "1595–1665", "José Marín": "1618–1699", "Michel Lambert": "1610–1696",
    "Antonio Bertali": "1605–1669", "Giuseppe Colombi": "1635–1694",
    "Jean-Baptiste Barrière": "1707–1747", "Joseph-Nicolas-Pancrace Royer": "c. 1705–1755",
    "Antonio Soler": "1729–1783", "Jean Gilles": "1668–1705",
    "Carl Philipp Emanuel Bach": "1714–1788", "John Gay y Johann Christoph Pepusch": "",
    "Giovanni Battista Fontana": "c. 1589–1630", "Francesco Manfredini": "1684–1762",
    "Juan Arañés": "?–c. 1649", "Johann Paul von Westhoff ": "",
}
FECHAS.update(EXTRA)

CATSYS = r"(?:BWV|HWV|RV|TWV|SWV|BuxWV|LWV|ZWV|SV|SwWV|QV|Wq|Z|H|K|P)"
SINGLE = re.compile(r"^" + CATSYS + r"\s?[\dA-Za-z:]+$")

def query(comp, title, cat, override):
    if override:
        return override
    comp = comp.replace(" (ed.)", "").split(" / ")[0]
    if " y " in comp and comp.startswith("John Gay"):
        comp = "Gay Pepusch"
    if cat and SINGLE.match(cat):
        m = re.search(r"«([^»]+)»", title)
        if m:
            return f"{comp} {m.group(1)} {cat}"
        head = title.split(":")[0]
        if not re.match(r"(Concierto|Sonata|Suite|Partita|Misa|Concerto|Preludio|Fantasía|Tocata|Pasacalle|Variaciones|Motete|Cantata|Sonatas|Suites|Conciertos|Seis|12)", head):
            return f"{comp} {re.sub(r'[«»]', '', head)} {cat}"
        return f"{comp} {cat}"
    t = re.sub(r"[«»“”\"]", "", title)
    t = re.sub(r"\(.*?\)", "", t)
    t = t.replace("n.º", "no.")
    return re.sub(r"\s+", " ", f"{comp} {t}").strip()

CSS = r"""
:root{color-scheme:light dark;--bg:#fbf7f0;--ink:#2a2220;--muted:#6b5d55;--line:#c9b79c;--card:#fffdf9;--gold:#9a6b12;--wine:#7a1f2b;--teal:#245e63;--sage:#4f6b3a;--note:#f3ead9;--hl:#ffe08a}
:root[data-theme=dark]{color-scheme:dark;--bg:#191514;--ink:#efe7dc;--muted:#b4a79a;--line:#5d5146;--card:#241e1c;--gold:#e0b45a;--wine:#e0848f;--teal:#7cc3c8;--sage:#a9c78f;--note:#2e2723;--hl:#7a5c00}
@media (prefers-color-scheme:dark){:root:not([data-theme]){--bg:#191514;--ink:#efe7dc;--muted:#b4a79a;--line:#5d5146;--card:#241e1c;--gold:#e0b45a;--wine:#e0848f;--teal:#7cc3c8;--sage:#a9c78f;--note:#2e2723;--hl:#7a5c00}}
*{box-sizing:border-box}
html,body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--wine)}
header.top{padding:18px 20px 8px;max-width:900px;margin:0 auto}
.crumb{font-size:13px;color:var(--muted);margin:0 0 6px}
h1{font-family:Georgia,"Times New Roman",serif;font-weight:600;font-size:clamp(24px,4vw,34px);margin:0 0 4px;color:var(--wine)}
.sub1{font-family:Georgia,serif;color:var(--gold);margin:0 0 8px;font-size:17px}
.intro{margin:6px 0 10px}
.stats{color:var(--muted);font-size:13px;margin:0 0 6px}
.bar{position:sticky;top:0;z-index:5;display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:10px 20px;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
.bar>*{max-width:900px}
.bar button,.bar input{font:inherit;font-size:14px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:6px 12px}
.bar button{cursor:pointer}
.bar button:hover{border-color:var(--gold)}
.bar input{flex:1 1 200px;min-width:160px;max-width:380px}
main{max-width:900px;margin:0 auto;padding:6px 20px 30px}
h2{font-family:Georgia,serif;color:var(--gold);font-weight:600;margin:24px 0 8px;font-size:20px;display:flex;gap:10px;align-items:baseline}
h2 small{font-family:system-ui,sans-serif;font-size:12.5px;color:var(--muted);font-weight:400}
ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.t{display:grid;grid-template-columns:2.2em 1fr auto;gap:4px 10px;align-items:start;background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:9px 12px;cursor:pointer}
.t:hover{border-color:var(--teal)}
.t:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.no{font-variant-numeric:tabular-nums;color:var(--muted);font-size:13px;padding-top:2px;text-align:right}
.w{font-weight:600}
.c{display:block;font-size:13px;color:var(--teal)}
.y{display:block;font-size:13px;color:var(--muted);font-style:italic;line-height:1.35}
.cat{font-variant-numeric:tabular-nums;background:color-mix(in srgb,var(--gold) 16%,transparent);border-radius:4px;padding:0 4px;white-space:nowrap;font-size:13px;font-weight:500}
.pl{font:inherit;border:1px solid var(--line);background:var(--bg);color:var(--teal);border-radius:999px;width:32px;height:32px;cursor:pointer;font-size:12px}
.t.open .pl{color:var(--wine)}
.ls{grid-column:2/4;display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
.ls a{font-size:12.5px;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:3px 10px;color:var(--ink);background:var(--bg)}
.ls a:hover{border-color:var(--wine)}
.hide{display:none!important}
.see{margin-top:28px;font-size:14px}
.see a{display:inline-block;margin:3px 6px 3px 0;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:4px 12px;background:var(--card)}
footer{color:var(--muted);font-size:12.5px;padding:0 20px 30px;max-width:900px;margin:0 auto}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}
.card{display:flex;flex-direction:column;gap:4px;text-decoration:none;color:var(--ink);background:var(--card);border:1.5px solid var(--line);border-radius:14px;padding:14px 16px}
.card:hover{border-color:var(--wine)}
.ct{font-family:Georgia,serif;font-weight:600;font-size:17px;color:var(--wine)}
.cs{font-size:13px;color:var(--muted)}
.cm{font-size:12.5px;color:var(--teal)}
#ok{font-size:13px;color:var(--sage)}
@media (max-width:600px){main{padding:4px 12px 24px}.t{grid-template-columns:1.8em 1fr auto;padding:8px 10px}}
"""

JS = r"""
(function(){
 var m=document.querySelector('main');
 function links(t){
   var box=t.querySelector('.ls');
   if(box){box.hidden=!box.hidden;t.classList.toggle('open',!box.hidden);return;}
   var q=encodeURIComponent(t.dataset.q);
   box=document.createElement('span');box.className='ls';
   [['YouTube','https://www.youtube.com/results?search_query='+q],['Spotify','https://open.spotify.com/search/'+q],['YouTube Music','https://music.youtube.com/search?q='+q]].forEach(function(x){
     var a=document.createElement('a');a.href=x[1];a.target='_blank';a.rel='noopener';a.textContent='▶ '+x[0];box.appendChild(a);});
   t.appendChild(box);t.classList.add('open');
 }
 m.addEventListener('click',function(e){if(e.target.closest('a'))return;var t=e.target.closest('.t');if(t)links(t);});
 m.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.classList&&e.target.classList.contains('t')){e.preventDefault();links(e.target);}});
 var q=document.getElementById('q');
 function norm(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
 if(q)q.addEventListener('input',function(){
   var v=norm(q.value.trim());
   m.querySelectorAll('.t').forEach(function(t){t.classList.toggle('hide',!!v&&norm(t.textContent).indexOf(v)<0);});
   m.querySelectorAll('section').forEach(function(s){s.classList.toggle('hide',!!v&&!s.querySelector('.t:not(.hide)'));});
 });
 var cp=document.getElementById('cp');
 if(cp)cp.addEventListener('click',function(){
   var out=[document.querySelector('h1').textContent,''];
   m.querySelectorAll('section').forEach(function(s){out.push('— '+s.querySelector('h2').firstChild.textContent);
     s.querySelectorAll('.t').forEach(function(t){out.push(t.querySelector('.no').textContent+'. '+t.dataset.q);});out.push('');});
   var txt=out.join('\n');
   function done(){var o=document.getElementById('ok');o.textContent='Lista copiada';setTimeout(function(){o.textContent='';},2500);}
   function show(){var ta=document.getElementById('tx');if(!ta){ta=document.createElement('textarea');ta.id='tx';ta.rows=8;ta.style.cssText='width:100%;margin-top:8px;font:13px/1.4 system-ui;border-radius:10px;padding:8px';ta.setAttribute('aria-label','Lista en texto');m.insertBefore(ta,m.firstChild);}ta.value=txt;ta.focus();ta.select();}
   try{navigator.clipboard.writeText(txt).then(done,show);}catch(e){show();}
 });
})();
"""

SEARCH = ("Listas de reproducción de música barroca (1600–1750) por forma musical e instrumento, en español: "
          "concerto grosso, concierto solista, suite, sonata, fuga, chacona y folía, ópera y zarzuela, oratorio y pasión, "
          "cantata, música sacra, canto solista, clave, órgano, violín, violonchelo, viola da gamba, laúd y guitarra, "
          "flauta, oboe y trompeta. Cada obra con compositor, catálogo y por qué escucharla, con enlaces a YouTube, Spotify y YouTube Music.")

def page(title, body, desc):
    full = title if title.startswith("Listas del barroco") else f"{title} · Listas del barroco"
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full)}</title>
<meta name="claude:search" content="{E(SEARCH)}">
<meta name="description" content="{E(desc)}">
<style>{CSS}</style></head>
<body>{body}</body></html>"""

FOOT = ("<footer>Toca una obra o su ▶ para buscarla en YouTube, Spotify o YouTube Music: los enlaces abren la plataforma "
        "con el compositor y la obra ya escritos. «Copiar lista» copia la lista en texto para pegarla donde quieras. "
        "Fuente: el «Mapa del barroco por escuelas» y comprobaciones de catálogo (24 de diciembre de 2026).</footer>")

ALL = datos.FORMAS + datos.INSTRUMENTOS
# relaciones para «ver también»
REL = {
    "concerto-grosso": ["concierto-solista", "sonata", "violin"],
    "concierto-solista": ["concerto-grosso", "violin", "vientos", "flauta"],
    "suite-obertura": ["clave", "opera", "bajo-ostinato"],
    "sonata": ["violin", "concerto-grosso", "flauta"],
    "fuga-contrapunto": ["organo", "clave", "bajo-ostinato"],
    "bajo-ostinato": ["violin", "laud-guitarra-arpa", "canto-solista"],
    "opera": ["canto-solista", "oratorio-pasion", "cantata"],
    "oratorio-pasion": ["musica-sacra", "cantata", "opera"],
    "cantata": ["oratorio-pasion", "canto-solista", "musica-sacra"],
    "musica-sacra": ["oratorio-pasion", "cantata", "organo"],
    "canto-solista": ["opera", "cantata", "laud-guitarra-arpa"],
    "clave": ["fuga-contrapunto", "suite-obertura", "organo"],
    "organo": ["fuga-contrapunto", "musica-sacra", "clave"],
    "violin": ["sonata", "concierto-solista", "bajo-ostinato"],
    "violonchelo": ["viola-da-gamba", "concierto-solista", "sonata"],
    "viola-da-gamba": ["violonchelo", "bajo-ostinato", "sonata"],
    "laud-guitarra-arpa": ["bajo-ostinato", "canto-solista", "viola-da-gamba"],
    "flauta": ["vientos", "concierto-solista", "sonata"],
    "vientos": ["flauta", "concierto-solista", "suite-obertura"],
}
BYSLUG = {l["slug"]: l for l in ALL}

def count(l):
    return sum(len(s[2]) for s in l["secciones"])

def comps(l):
    return len({w[0] for s in l["secciones"] for w in s[2]})

def lista_page(l):
    n = 0
    secs = ""
    for st, note, works in l["secciones"]:
        lis = ""
        for w in works:
            comp, title, cat, year, why = w[:5]
            ov = w[5] if len(w) > 5 else ""
            n += 1
            f = FECHAS.get(comp) or FECHAS.get(comp.replace("'", "’"), "")
            who = E(comp) + (f" ({E(f)})" if f else "") + (f" · {E(year)}" if year else "")
            catb = f' <span class="cat">{E(cat)}</span>' if cat else ""
            lis += (f'<li class="t" tabindex="0" data-q="{E(query(comp, title, cat, ov))}">'
                    f'<span class="no">{n}</span><div><span class="w">{E(title)}</span>{catb}'
                    f'<span class="c">{who}</span><span class="y">{E(why)}</span></div>'
                    f'<button class="pl" aria-label="Escuchar" tabindex="-1">▶</button></li>')
        secs += (f'<section><h2>{E(st)}<small>{len(works)} obras</small></h2>'
                 + (f'<p>{E(note)}</p>' if note else "") + f"<ol>{lis}</ol></section>")
    see = "".join(f'<a href="{r}.html">{E(BYSLUG[r]["titulo"])}</a>' for r in REL.get(l["slug"], []))
    body = f"""<header class="top"><p class="crumb"><a href="index.html">← Todas las listas</a></p>
<h1>{E(l['titulo'])}</h1><p class="sub1">{E(l['sub'])}</p>
<p class="stats">{count(l)} obras · {comps(l)} compositores · {len(l['secciones'])} secciones</p>
<p class="intro">{E(l['intro'])}</p></header>
<div class="bar"><input id="q" type="search" placeholder="Buscar compositor, obra o catálogo…" aria-label="Buscar"><button id="cp">Copiar lista</button><span id="ok" role="status"></span></div>
<main>{secs}<p class="see">Ver también: {see}</p></main>
{FOOT}<script>{JS}</script>"""
    open(os.path.join(OUT, l["slug"] + ".html"), "w").write(page(l["titulo"], body, l["intro"][:180]))

for l in ALL:
    lista_page(l)

def cards(ls):
    return "".join(f'<a class="card" href="{l["slug"]}.html"><span class="ct">{E(l["titulo"])}</span>'
                   f'<span class="cs">{E(l["sub"])}</span><span class="cm">{count(l)} obras · {comps(l)} compositores</span></a>'
                   for l in ls)

tot = sum(count(l) for l in ALL)
allc = len({w[0] for l in ALL for s in l["secciones"] for w in s[2]})
body = f"""<header class="top"><h1>Listas del barroco por forma e instrumento</h1>
<p class="stats">{len(ALL)} listas · {tot} obras · {allc} compositores</p>
<p class="intro">Listas de reproducción de música barroca (1600–1750) ordenadas por forma musical y por instrumento. Cada obra trae su compositor con fechas, el número de catálogo cuando existe y una línea sobre por qué escucharla. Toca cualquier obra para abrir búsquedas en YouTube, Spotify o YouTube Music.</p></header>
<main><h2>Por forma musical<small>{len(datos.FORMAS)} listas</small></h2><div class="grid">{cards(datos.FORMAS)}</div>
<h2>Por instrumento<small>{len(datos.INSTRUMENTOS)} listas</small></h2><div class="grid">{cards(datos.INSTRUMENTOS)}</div>
<h2>Catálogos</h2><p>BWV (Bach), HWV (Händel), RV (Vivaldi), TWV (Telemann), SWV (Schütz), BuxWV (Buxtehude), Z (Purcell), LWV (Lully), H (Charpentier), K (Domenico Scarlatti), SV (Monteverdi), ZWV (Zelenka), SwWV (Sweelinck), QV (Quantz), Wq (C. P. E. Bach), P (Pachelbel). Una obra puede aparecer en una lista de forma y en otra de instrumento.</p></main>
<footer>Fuente: el «Mapa del barroco por escuelas» y comprobaciones de catálogo (24 de diciembre de 2026). Los enlaces son búsquedas: abren la plataforma con el compositor y la obra ya escritos.</footer>"""
open(os.path.join(OUT, "index.html"), "w").write(page("Listas del barroco por forma e instrumento", body,
    "Listas de reproducción de música barroca por forma musical e instrumento, en español"))

missing = sorted({w[0] for l in ALL for s in l["secciones"] for w in s[2]} - set(k for k, v in FECHAS.items() if v))
print("sin fechas:", missing)
for l in ALL:
    print(l["slug"], count(l), os.path.getsize(os.path.join(OUT, l["slug"] + ".html")))
