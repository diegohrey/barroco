# Genera "Bach: obra completa (catálogo BWV)".
# Uso: python3 -I gen_bach.py bach-bwv.txt CARPETA_SALIDA
import sys, os, re, html, json

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(s or "", quote=True)

# ---------- lectura ----------
rows, head = [], ""
for line in open(SRC, encoding="utf-8"):
    line = line.rstrip("\n")
    if not line.strip(): continue
    if line.startswith("#"):
        head = line.lstrip("# ").strip(); continue
    p = (line.split(";") + [""] * 6)[:6]
    rows.append({"bwv": p[0].strip(), "t": p[1].strip(), "k": p[2].strip(), "f": p[3].strip(),
                 "y": p[4].strip(), "n": p[5].strip(), "h": head})

def num(b):
    m = re.match(r"0*(\d+)", b)
    return int(m.group(1)) if m else 0

def label(b):
    if b.startswith("Anh"): return "BWV " + b
    return "BWV " + re.sub(r"^0+", "", b)

# ---------- notas que no traen los datos de partida ----------
NOTES = {
    "0015": "espuria, de Johann Ludwig Bach", "0053": "autoría dudosa, quizá de Melchior Hoffmann",
    "0141": "espuria, de Telemann", "0142": "autoría dudosa", "0160": "espuria, de Telemann",
    "0189": "espuria, de Melchior Hoffmann", "0217": "espuria", "0218": "espuria, de Telemann",
    "0219": "espuria, de Telemann", "0220": "espuria", "0221": "espuria",
    "0222": "espuria, de Johann Ernst Bach", "0223": "incompleta", "0224": "espuria, incompleta",
    "0231": "espuria", "0246": "espuria, de autor anónimo", "0247": "música perdida, se conserva el libreto",
    "0036a": "perdida", "0066a": "música perdida", "0070a": "música perdida", "0080b": "fragmento",
    "0120b": "perdida", "0147a": "perdida", "0184a": "perdida", "0186a": "fragmento",
    "0190a": "perdida", "0193a": "perdida", "0194a": "perdida", "0205a": "música perdida",
    "0208a": "perdida", "0210a": "incompleta", "0216a": "perdida", "0244a": "perdida",
    "0248a": "incompleta", "0249b": "perdida", "0034a": "parcialmente perdida", "0037": "incompleta",
    "0036b": "incompleta", "0131a": "versión para órgano de la fuga de BWV 131",
}
NICK = {
    "0011": "Oratorio de la Ascensión", "0106": "Actus tragicus", "0140": "Despertad, nos llama la voz",
    "0147": "con el coral «Jesús, alegría de los hombres»", "0201": "Febo y Pan",
    "0205": "Eolo apaciguado", "0208": "Cantata de la caza", "0211": "Cantata del café",
    "0212": "Cantata de los campesinos", "0213": "Hércules en la encrucijada", "0082": "Tengo bastante",
    "0080": "Castillo fuerte es nuestro Dios", "0004": "Cristo yacía en los lazos de la muerte",
}
TT = [
    (r"^Mass in B minor$", "Misa en si menor"), (r"^Mass in (.+)$", r"Misa luterana (Missa brevis) en \1"),
    (r"^Sanctus in (.+)$", r"Sanctus en \1"), (r"^Sanctus$", "Sanctus"), (r"^Kyrie in (.+)$", r"Kyrie en \1"),
    (r"^Christe eleison in (.+)$", r"Christe eleison en \1"), (r"^Magnificat in E-flat major$", "Magnificat en mi bemol mayor (primera versión)"),
    (r"^Magnificat in (.+)$", r"Magnificat en \1"),
    (r"^Matthäuspassion$", "Pasión según san Mateo (Matthäus-Passion)"),
    (r"^Johannespassion$", "Pasión según san Juan (Johannes-Passion)"),
    (r"^Lukaspassion$", "Pasión según san Lucas (Lukas-Passion)"),
    (r"^Markuspassion$", "Pasión según san Marcos (Markus-Passion)"),
    (r"^Weihnachts-Oratorium$", "Oratorio de Navidad (Weihnachts-Oratorium), completo"),
    (r"^Oster-Oratorium$", "Oratorio de Pascua (Oster-Oratorium)"),
    (r"^Cantata$", "Cantata"), (r"^Fugue in G minor$", "Fuga en sol menor"),
]
WO = {"0248/1": "I", "0248/2": "II", "0248/3": "III", "0248/4": "IV", "0248/5": "V", "0248/6": "VI"}

NOTE_ES = [("Schemelli", "Gesangbuch de Schemelli (1736)")]

NOTE_KEY = {"C": "do", "D": "re", "E": "mi", "F": "fa", "G": "sol", "A": "la", "B": "si"}
def key_es(k):
    if not k or k in ("—", "?"): return ""
    def one(s):
        s = s.strip()
        m = re.match(r"^([A-G])([♭♯]?)\s*(major|minor|Dorian|Mixolydian)?$", s)
        if not m: return s
        n = NOTE_KEY[m.group(1)] + {"♭": " bemol", "♯": " sostenido", "": ""}[m.group(2)]
        mode = {"major": " mayor", "minor": " menor", "Dorian": " dórico", "Mixolydian": " mixolidio", None: ""}[m.group(3)]
        return n + mode
    if "/" in k:
        a, b = k.split("/", 1)
        mm = re.search(r"(major|minor)$", b.strip())
        if mm and not re.search(r"(major|minor)$", a.strip()): a = a + " " + mm.group(1)
        return one(a) + " / " + one(b)
    return one(k)

FW = {"ch": "coro", "2ch": "doble coro", "orch": "orquesta", "2orch": "doble orquesta", "str": "cuerdas",
      "bc": "continuo", "org": "órgano", "kbd": "teclado", "hpd": "clave", "vn": "violín", "vc": "violonchelo",
      "fl": "flauta", "ob": "oboe", "oda": "oboe d'amore", "tpt": "trompeta", "bn": "fagot", "viol": "viola da gamba",
      "lute": "laúd", "rec": "flauta dulce", "perc": "percusión", "va": "viola", "lute/hpd": "laúd o clave",
      "lute/kbd": "laúd o teclado", "vn/fl": "violín o flauta", "v": "voz solista", "vv": "solistas",
      "texto": "texto teórico"}
def forces_es(f):
    if not f or f in ("—", "?"): return ""
    f = f.replace("(orch?)", "orch").replace("orch?", "orch")
    out = []
    for t in f.split():
        m = re.match(r"^(\d+)(vv|vn|fl|hpd|rec|bn|va|tpt|ch|orch|ob)$", t)
        if m:
            n, w = m.groups()
            base = {"vv": "solistas", "vn": "violines", "fl": "flautas", "hpd": "claves", "rec": "flautas dulces",
                    "bn": "fagotes", "va": "violas", "tpt": "trompetas", "ch": "coros", "orch": "orquestas", "ob": "oboes"}[w]
            out.append(f"{n} {base}")
        else:
            out.append(FW.get(t, t))
    s = ", ".join(out)
    return re.sub(r", ([^,]+)$", r" y \1", s)

def title_es(r):
    t = r["t"]
    for a, b in TT:
        if re.match(a, t):
            t = re.sub(a, b, t); break
    t = re.sub(r"\b(?:in|en) ((?:[A-G][♭♯]?)(?:-flat|-sharp)? (?:major|minor))", lambda m: "en " + key_es(m.group(1).replace("-flat", "♭").replace("-sharp", "♯")), t)
    if r["bwv"] in WO: t = f"Oratorio de Navidad, parte {WO[r['bwv']]}: {t}"
    if r["bwv"] in ("0249/1",): t = t + " (versión temprana del Oratorio de Pascua)"
    if r["bwv"] in NICK: t = f"{t} ({NICK[r['bwv']]})"
    return t

for r in rows:
    r["T"] = title_es(r)
    r["K"] = key_es(r["k"])
    r["F"] = forces_es(r["f"])
    n = r["n"] or NOTES.get(r["bwv"], "")
    for a, b in NOTE_ES: n = n.replace(a, b) if n == a else n
    r["N"] = n
    r["dub"] = bool(re.search(r"espuri|dudosa|discutid|atribui|de [A-Z]", n)) and "Cuaderno" not in n and "con Wilhelm" not in n
    r["lost"] = bool(re.search(r"perdid|nunca compuesta|teórico|fragmento", n))

# ---------- categorías ----------
CATS = [
    ("cantatas-1", "Cantatas 1 a 100", "Cantatas de iglesia, las que Bach escribió para el año litúrgico de Weimar y Leipzig.", lambda r: not r["bwv"].startswith("Anh") and num(r["bwv"]) <= 100),
    ("cantatas-2", "Cantatas 101 a 224", "El resto de las cantatas de iglesia, las cantatas profanas (del café, de los campesinos, de la caza) y las atribuidas.", lambda r: not r["bwv"].startswith("Anh") and 101 <= num(r["bwv"]) <= 224),
    ("motetes-misas-pasiones", "Motetes, misas, Magnificat, pasiones y oratorios", "Las grandes obras vocales: los motetes, la Misa en si menor, el Magnificat, las pasiones y los oratorios.", lambda r: 225 <= num(r["bwv"]) <= 249 and not r["bwv"].startswith("Anh")),
    ("corales", "Corales a cuatro voces", "Armonizaciones de himnos luteranos para coro, la base de su escritura y de su enseñanza.", lambda r: 250 <= num(r["bwv"]) <= 438 and not r["bwv"].startswith("Anh")),
    ("canciones", "Canciones, arias y quodlibet", "Canciones sacras del Gesangbuch de Schemelli, piezas del Cuaderno de Anna Magdalena y el Quodlibet.", lambda r: 439 <= num(r["bwv"]) <= 524 and not r["bwv"].startswith("Anh")),
    ("organo-libre", "Órgano: preludios, tocatas, fugas, sonatas y conciertos", "La música libre para órgano, de la Tocata en re menor al Pasacalle.", lambda r: 525 <= num(r["bwv"]) <= 598 and not r["bwv"].startswith("Anh")),
    ("organo-corales-1", "Órgano: Orgelbüchlein, Schübler, Leipzig y Clavier-Übung III", "Las cuatro grandes colecciones de preludios corales para órgano.", lambda r: 599 <= num(r["bwv"]) <= 689 and not r["bwv"].startswith("Anh")),
    ("organo-corales-2", "Órgano: otros preludios corales y partitas", "Los corales de la colección Kirnberger, preludios corales sueltos y las partitas y variaciones corales.", lambda r: 690 <= num(r["bwv"]) <= 771 and not r["bwv"].startswith("Anh")),
    ("teclado-1", "Clave I: invenciones, suites y partitas", "Las invenciones y sinfonías, las suites inglesas y francesas, las partitas y la Obertura francesa.", lambda r: 772 <= num(r["bwv"]) <= 845 and not r["bwv"].startswith("Anh")),
    ("teclado-2", "Clave II: El clave bien temperado, tocatas, conciertos y Goldberg", "Los 48 preludios y fugas, las tocatas, las fugas sueltas, el Concierto italiano y las Variaciones Goldberg.", lambda r: 846 <= num(r["bwv"]) <= 994 and not r["bwv"].startswith("Anh")),
    ("camara", "Música de cámara", "Violín solo, violonchelo solo, laúd, flauta, y las sonatas con clave.", lambda r: 995 <= num(r["bwv"]) <= 1040 and not r["bwv"].startswith("Anh")),
    ("orquesta", "Conciertos y suites orquestales", "Los Conciertos de Brandeburgo, los conciertos para violín y para clave, y las suites orquestales.", lambda r: 1041 <= num(r["bwv"]) <= 1071 and not r["bwv"].startswith("Anh")),
    ("canones-tardias", "Cánones, Ofrenda musical y El arte de la fuga", "Los cánones y las dos grandes obras de contrapunto de sus últimos años.", lambda r: 1072 <= num(r["bwv"]) <= 1080 and not r["bwv"].startswith("Anh")),
    ("adiciones", "Adiciones recientes al catálogo (BWV 1081 a 1179)", "Obras identificadas o renumeradas después de 1950: los corales Neumeister, arreglos, cantatas perdidas y las dos chaconas atribuidas a Bach en 2025.", lambda r: num(r["bwv"]) >= 1081 and not r["bwv"].startswith("Anh")),
    ("apendice", "Apéndice (BWV Anh.): obras perdidas, dudosas y espurias", "Obras que se le atribuyeron y hoy se creen de otros, o cuya autoría no se ha probado, más obras perdidas.", lambda r: r["bwv"].startswith("Anh")),
]
HEAD_ES = {"Songs and Arias": "Gesangbuch de Schemelli y Cuaderno de Anna Magdalena", "Sacred Songs": "Canciones sacras (espurias)",
    "Quodlibet": "Quodlibet", "Organ Sonatas": "Sonatas en trío para órgano", "Organ Preludes": "Preludios, tocatas, fantasías y fugas",
    "Organ Trios": "Tríos", "Organ Misc": "Piezas diversas", "Organ Concertos": "Conciertos y ejercicio de pedal",
    "Orgelbüchlein": "Orgelbüchlein (Pequeño libro de órgano)", "Schübler": "Corales Schübler",
    "Leipzig 18": "Los dieciocho corales de Leipzig", "Clavier-Übung III": "Clavier-Übung III (la «misa para órgano»)",
    "Kirnberger": "Corales de la colección Kirnberger", "Chorale Preludes Various": "Otros preludios corales",
    "Organ Partitas": "Partitas y variaciones corales", "Inventions": "Invenciones a dos voces", "Sinfonias": "Sinfonías a tres voces",
    "Duettos": "Duetos", "English Suites": "Suites inglesas", "French Suites": "Suites francesas", "Misc Suites": "Otras suites",
    "Partitas": "Partitas (Clavier-Übung I)", "Overtures and Suites": "Obertura francesa y piezas sueltas",
    "WTC I": "El clave bien temperado, libro I", "WTC II": "El clave bien temperado, libro II",
    "Keyboard Preludes": "Preludios, fantasías, tocatas y fugas", "Keyboard Preludes 2": "Preludios y pequeños preludios",
    "Fugues": "Fugas y fughettas", "Sonatas": "Sonatas y movimientos de sonata",
    "Keyboard Concertos": "Concierto italiano y conciertos sobre otros autores", "Variations": "Variaciones y piezas diversas",
    "Solo": "Para un solo instrumento", "Duo": "Para dos o más instrumentos", "Concertos": "Conciertos", "Suites": "Suites orquestales",
    "Canons": "Cánones", "Late": "Obras tardías de contrapunto", "Neumeister": "Corales Neumeister (de juventud)",
    "Additions": "Arreglos y piezas añadidas", "Additions 2": "Más corales y obras añadidas", "Additions 3": "Cantatas perdidas, pasticci y atribuciones recientes"}
def subhead(r):
    n = num(r["bwv"])
    if r["bwv"].startswith("Anh"): return ""
    if n <= 224:
        if n <= 200: return "Cantatas de iglesia"
        if n <= 216: return "Cantatas profanas"
        return "Atribuidas, dudosas e incompletas"
    if 225 <= n <= 231: return "Motetes"
    if 232 <= n <= 243: return "Misas, Sanctus y Magnificat"
    if 244 <= n <= 249: return "Pasiones y oratorios"
    if 250 <= n <= 438: return ""
    return HEAD_ES.get(r["h"], "")

# ---------- HTML ----------
CSS = r"""
:root{color-scheme:light dark;--bg:#fbf7f0;--ink:#2a2220;--muted:#6b5d55;--line:#d8c8ad;--card:#fffdf9;--gold:#9a6b12;--wine:#7a1f2b;--teal:#245e63}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#191514;--ink:#efe7dc;--muted:#b4a79a;--line:#4d4339;--card:#241e1c;--gold:#e0b45a;--wine:#e0848f;--teal:#7cc3c8}}
:root[data-theme=dark]{color-scheme:dark;--bg:#191514;--ink:#efe7dc;--muted:#b4a79a;--line:#4d4339;--card:#241e1c;--gold:#e0b45a;--wine:#e0848f;--teal:#7cc3c8}
:root[data-theme=light]{color-scheme:light}
*{box-sizing:border-box;min-width:0}
html,body{margin:0;background:var(--bg);color:var(--ink);font:15.5px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--wine)}
.w{max-width:900px;margin:0 auto;padding:18px 16px 40px}
.crumb{font-size:13px;color:var(--muted);margin:0 0 8px}
h1{font-family:Georgia,"Times New Roman",serif;font-weight:600;font-size:clamp(25px,5vw,34px);margin:0 0 4px;color:var(--wine);line-height:1.1}
h2{font-family:Georgia,serif;font-weight:600;color:var(--gold);font-size:20px;margin:24px 0 6px}
.meta{color:var(--muted);font-size:13.5px;margin:0 0 10px}
.intro{margin:8px 0 12px}
.bar{position:sticky;top:0;z-index:5;background:var(--bg);padding:8px 0;border-bottom:1px solid var(--line);margin-bottom:6px;display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.bar input{font:inherit;font-size:16px;flex:1 1 220px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:7px 14px}
.bar label{font-size:13.5px;color:var(--muted);display:flex;gap:5px;align-items:center}
.toc{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0;padding:0;list-style:none}
.toc a{font-size:13px;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:3px 10px;background:var(--card)}
.toc a.on{border-color:var(--wine);color:var(--wine);font-weight:600}
ul.c{list-style:none;margin:0;padding:0}
ul.c>li{position:relative;border-bottom:1px solid var(--line);padding:7px 36px 7px 0;cursor:pointer}
ul.c>li::after{content:"▶";position:absolute;right:10px;top:9px;font-size:10px;color:var(--teal)}
ul.c>li.open::after{content:"✕"}
ul.c>li:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
ul.c b{font-variant-numeric:tabular-nums;font-size:13px;color:var(--gold);white-space:nowrap;margin-right:6px}
.t{font-weight:600}
.k{color:var(--muted);font-size:13.5px;margin-left:6px}
.f{display:block;color:var(--muted);font-size:13px}
.n{display:inline-block;font-size:12px;border-radius:4px;padding:0 5px;margin-left:6px;background:color-mix(in srgb,var(--gold) 15%,transparent)}
li.d .t{font-weight:500;color:var(--muted)}
li.d .n{background:color-mix(in srgb,var(--muted) 18%,transparent)}
.ls{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
.ls a{font-size:13px;text-decoration:none;border:1px solid var(--line);border-radius:999px;padding:3px 11px;color:var(--ink);background:var(--card)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}
.card{display:flex;flex-direction:column;gap:3px;text-decoration:none;color:var(--ink);background:var(--card);border:1.5px solid var(--line);border-radius:12px;padding:12px 14px}
.card:hover{border-color:var(--wine)}
.card b{font-family:Georgia,serif;color:var(--wine);font-size:16px}
.card span{font-size:13px;color:var(--muted)}
.hide{display:none!important}
#res:empty{display:none}
footer{color:var(--muted);font-size:13px;margin-top:30px;border-top:1px solid var(--line);padding-top:10px}
"""
JS = r"""(function(){
function q(li){var b=li.querySelector('b').textContent,t=li.querySelector('.t').textContent.replace(/\([^)]*\)/g,' ').replace(/[«»"]/g,'');return ('Bach '+b+' '+t).replace(/\s+/g,' ').trim();}
function open(li){var x=li.querySelector('.ls');if(x){x.hidden=!x.hidden;li.classList.toggle('open',!x.hidden);return;}
 var s=encodeURIComponent(q(li));x=document.createElement('span');x.className='ls';
 [['YouTube','https://www.youtube.com/results?search_query='],['Spotify','https://open.spotify.com/search/'],['YouTube Music','https://music.youtube.com/search?q=']].forEach(function(p){var a=document.createElement('a');a.href=p[1]+s;a.target='_blank';a.rel='noopener';a.textContent='▶ '+p[0];x.appendChild(a);});
 li.appendChild(x);li.classList.add('open');}
document.querySelectorAll('ul.c>li').forEach(function(li){li.tabIndex=0;});
document.addEventListener('click',function(e){if(e.target.closest('a'))return;var li=e.target.closest('ul.c>li');if(li)open(li);});
document.addEventListener('keydown',function(e){if((e.key==='Enter'||e.key===' ')&&e.target.matches('ul.c>li')){e.preventDefault();open(e.target);}});
function n(s){return s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
var f=document.getElementById('f'),d=document.getElementById('d');
function run(){var t=n(f.value.trim()),hd=d&&!d.checked;
 document.querySelectorAll('ul.c>li').forEach(function(li){var ok=(!t||n(li.textContent).indexOf(t)>=0)&&!(hd&&li.classList.contains('d'));li.classList.toggle('hide',!ok);});
 document.querySelectorAll('section').forEach(function(s){s.classList.toggle('hide',!s.querySelector('ul.c>li:not(.hide)'));});}
if(f){f.addEventListener('input',run);if(d)d.addEventListener('change',run);}
var g=document.getElementById('g');if(!g)return;
var data=null,res=document.getElementById('res');
function E(s){return String(s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function show(){var t=n(g.value.trim());if(t.length<2){res.innerHTML='';return;}
 var out=[],c=0;for(var i=0;i<data.length&&c<60;i++){var r=data[i];if(n(r[0]+' '+r[1]+' '+r[2]).indexOf(t)>=0){c++;out.push('<li tabindex="0"'+(r[4]?' class="d"':'')+'><b>'+E(r[0])+'</b><span class="t">'+E(r[1])+'</span><span class="k">'+E(r[2])+'</span><span class="f"><a href="'+E(r[3])+'.html">'+E(r[5])+'</a></span></li>');}}
 res.innerHTML=out.length?out.join(''):'<li>Nada encontrado.</li>';}
g.addEventListener('input',function(){if(data){show();return;}res.innerHTML='<li>Cargando el catálogo…</li>';
 fetch('catalogo.json').then(function(r){return r.json();}).then(function(j){data=j;show();}).catch(function(){res.innerHTML='<li>No se pudo cargar el catálogo.</li>';});});
})();"""
SEARCH = ("Catálogo completo de las obras de Johann Sebastian Bach (BWV) en español, con más de 1.500 entradas de BWV 1 a 1179 y el apéndice: "
          "cantatas, corales, pasiones, órgano, clave, cámara y orquesta, cada una con tonalidad, plantilla y enlaces para escucharla en YouTube, Spotify y YouTube Music.")
FOOT = ("<footer>Catálogo según el índice BWV de Wolfgang Schmieder en su forma actual, tomado del listado de obras de Bach de IMSLP (diciembre de 2026). "
        "Las obras dudosas o de otros autores van en gris y pueden ocultarse. Toca una obra (▶) para buscarla en YouTube, Spotify o YouTube Music. "
        "Las obras perdidas o los textos teóricos no tienen grabación.</footer>")

def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(SEARCH)}">
<style>{CSS}</style></head>
<body><div class="w">{body}{FOOT}</div><script>{JS}</script></body></html>"""

def li(r):
    cls = ' class="d"' if r["dub"] or r["lost"] else ""
    k = f'<span class="k">{E(r["K"])}</span>' if r["K"] else ""
    note = f'<span class="n">{E(r["N"])}</span>' if r["N"] else ""
    fy = " · ".join(x for x in (r["F"], r["y"]) if x)
    f = f'<span class="f">{E(fy)}</span>' if fy else ""
    return f'<li{cls}><b>{E(label(r["bwv"]))}</b><span class="t">{E(r["T"])}</span>{k}{note}{f}</li>'

cat_rows = []
for slug, title, desc, test in CATS:
    rs = [r for r in rows if test(r)]
    cat_rows.append((slug, title, desc, rs))
assert sum(len(c[3]) for c in cat_rows) == len(rows), (sum(len(c[3]) for c in cat_rows), len(rows))

SHORT = {"cantatas-1": "Cantatas 1–100", "cantatas-2": "Cantatas 101–224", "motetes-misas-pasiones": "Motetes, misas y pasiones",
    "corales": "Corales", "canciones": "Canciones y arias", "organo-libre": "Órgano libre", "organo-corales-1": "Órgano: grandes colecciones corales",
    "organo-corales-2": "Órgano: otros corales y partitas", "teclado-1": "Clave I", "teclado-2": "Clave II", "camara": "Cámara",
    "orquesta": "Orquesta", "canones-tardias": "Cánones y obras tardías", "adiciones": "Adiciones recientes", "apendice": "Apéndice (Anh.)"}
def toc(cur):
    return '<ul class="toc">' + "".join(
        f'<li><a href="{s}.html"{" class=on" if s == cur else ""}>{E(SHORT[s])}</a></li>' for s, t, _, _ in cat_rows) + "</ul>"

for slug, title, desc, rs in cat_rows:
    secs, cur, items = [], None, []
    for r in rs:
        h = subhead(r)
        if h != cur:
            if items: secs.append((cur, items))
            cur, items = h, []
        items.append(r)
    if items: secs.append((cur, items))
    ndub = sum(1 for r in rs if r["dub"] or r["lost"])
    body = (f'<p class="crumb"><a href="index.html">← Obra completa de Bach</a> · <a href="../johann-sebastian-bach.html">Lista de escucha de Bach</a></p>'
            f'<h1>{E(title)}</h1><p class="meta">{len(rs)} entradas del catálogo BWV · {ndub} dudosas, de otros autores o perdidas</p>'
            f'<p class="intro">{E(desc)}</p>{toc(slug)}'
            '<div class="bar"><input id="f" type="search" placeholder="Filtrar por título, número o tonalidad…" aria-label="Filtrar">'
            '<label><input id="d" type="checkbox" checked> Mostrar dudosas y perdidas</label></div>')
    for h, items in secs:
        body += "<section>" + (f"<h2>{E(h)}</h2>" if h else "") + '<ul class="c">' + "".join(li(r) for r in items) + "</ul></section>"
    open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8").write(page(f"Bach, {title} · Obra completa", body))

# índice con búsqueda en todo el catálogo (carga catalogo.json al escribir)
cards = "".join(f'<a class="card" href="{s}.html"><b>{E(t)}</b><span>{len(rs)} entradas</span></a>' for s, t, _, rs in cat_rows)
body = ('<p class="crumb"><a href="../index.html">← El barroco por compositor</a> · <a href="../johann-sebastian-bach.html">Lista de escucha de Bach</a></p>'
        '<h1>Johann Sebastian Bach: obra completa</h1>'
        f'<p class="meta">{len(rows)} entradas del catálogo BWV, de BWV 1 a BWV 1179 y el apéndice (Anh.)</p>'
        '<p class="intro">Todo el catálogo de Bach, número por número, agrupado como en el índice BWV. Cada obra trae su tonalidad, para qué voces o instrumentos es '
        'y, si se sabe, cuándo la escribió. Las versiones tempranas aparecen con letra (por ejemplo BWV 543a), y las obras dudosas, perdidas o de otros autores van en gris. '
        'Toca cualquier obra para buscarla en YouTube, Spotify o YouTube Music. Si buscas por dónde empezar, la <a href="../johann-sebastian-bach.html">lista de escucha de Bach</a> trae 38 obras esenciales en orden.</p>'
        '<div class="bar"><input id="g" type="search" placeholder="Buscar en todo el catálogo: título, BWV o tonalidad…" aria-label="Buscar en todo el catálogo"></div>'
        '<ul class="c" id="res"></ul>'
        f'<h2>Por categorías</h2><div class="grid">{cards}</div>')
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page("Bach: obra completa (catálogo BWV)", body))
catalog = [[label(r["bwv"]), r["T"], r["K"], s, 1 if (r["dub"] or r["lost"]) else 0, SHORT[s]] for s, t, _, rs in cat_rows for r in rs]
json.dump(catalog, open(os.path.join(OUT, "catalogo.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)))
