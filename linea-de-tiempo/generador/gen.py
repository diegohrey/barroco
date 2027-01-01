# Genera linea-de-tiempo/index.html a partir de compositores.json.
# compositores.json sale de extraer.py, que lee listas-por-compositor/index.html.
# Uso: python3 -I gen.py compositores.json ../index.html
import html, json, re, sys

src, dst = sys.argv[1], sys.argv[2]
data = json.load(open(src, encoding="utf-8"))
rows = data["rows"]

# Región (color) de cada escuela. "Compositoras" toma la región de cada una.
REGION = {
    "Escuela italiana": "it", "Escuela francesa": "fr", "Escuela alemana y austriaca": "de",
    "Escuela inglesa": "en", "Escuela ibérica": "ib", "Escuela hispanoamericana": "ha",
    "Países Bajos y Flandes": "nl", "Europa central y del este": "ce",
    "Otras escuelas y cruces": "ot",
}
REG_NAME = {
    "it": "Italia", "fr": "Francia", "de": "Alemania y Austria", "en": "Inglaterra",
    "ib": "España y Portugal", "ha": "Hispanoamérica", "nl": "Países Bajos y Flandes",
    "ce": "Europa central y del este", "ot": "Otras escuelas y cruces",
}
MAPA = {  # página del mapa mental de cada escuela (ya en main)
    "Escuela italiana": "italiana", "Escuela francesa": "francesa",
    "Escuela alemana y austriaca": "alemana-austriaca", "Escuela inglesa": "inglesa",
    "Escuela ibérica": "iberica", "Escuela hispanoamericana": "hispanoamericana",
    "Países Bajos y Flandes": "paises-bajos-flandes", "Europa central y del este": "europa-central-este",
    "Otras escuelas y cruces": "otras-escuelas", "Compositoras del barroco": "compositoras",
}
WOMEN_REGION = {
    "Élisabeth Jacquet de La Guerre": "fr",
    "Guillermina de Prusia, margravina de Bayreuth": "de",
    "Ana Amalia de Prusia": "de",
}
# Obra completa de los 20 principales (página propia -> carpeta)
FULL = {
    "johann-sebastian-bach": "bach", "antonio-vivaldi": "vivaldi", "georg-friedrich-handel": "handel",
    "domenico-scarlatti": "scarlatti", "alessandro-scarlatti": "ascarlatti",
    "heinrich-ignaz-franz-biber": "biber", "dieterich-buxtehude": "buxtehude",
    "marc-antoine-charpentier": "charpentier", "arcangelo-corelli": "corelli",
    "francois-couperin": "couperin", "jean-baptiste-lully": "lully", "marin-marais": "marais",
    "claudio-monteverdi": "monteverdi", "giovanni-battista-pergolesi": "pergolesi",
    "henry-purcell": "purcell", "jean-philippe-rameau": "rameau", "heinrich-schutz": "schutz",
    "barbara-strozzi": "strozzi", "georg-philipp-telemann": "telemann", "jan-dismas-zelenka": "zelenka",
}
# Correcciones tras revisar fuentes (la ficha de compositor dice otra cosa o la fecha se discute)
FIX = {
    "Juan Bautista Comes": ("c. 1582–1643", "Algunas fichas antiguas dan 1568; las fuentes actuales dicen hacia 1582."),
    "Francesc Valls": ("1665 o 1671–1747", "El año de nacimiento se discute: 1665 o 1671."),
    "Alessandro Stradella": ("1643–1682", "Nació en 1643 según los estudios recientes; fuentes antiguas dan 1639."),
    "Manuel de Zumaya (Sumaya)": ("1680–1755", "Se conoce su bautizo, en enero de 1680, no el día de nacimiento."),
}

def parse(d):
    """Devuelve (inicio, fin, inicio_aprox, fin_aprox, solo_activo)."""
    s = d.replace("después de", ">").strip()
    fl = s.startswith("fl.")
    s = s.replace("fl.", "").strip()
    parts = [p.strip() for p in s.split("–")]
    def one(p):
        if p in ("?", ""):
            return None, True
        approx = p.startswith("c.") or p.startswith(">") or "/" in p or " o " in p
        m = re.search(r"\d{4}", p)
        return (int(m.group()) if m else None), approx
    b, bu = one(parts[0])
    if len(parts) > 1:
        e, eu = one(parts[1])
    else:
        e, eu = b, True
    if fl:
        bu = eu = True
    if b is None:  # nacimiento desconocido
        b, bu = e - 40, True
    if fl and e == b:
        b, e = b - 5, e + 5
    return b, e, bu, eu, fl

people = []
for r in rows:
    name, dates = r["name"], r["dates"]
    note = ""
    if name in FIX:
        dates, note = FIX[name]
    b, e, bu, eu, fl = parse(dates)
    school = r["school"]
    women = school == "Compositoras del barroco"
    reg = WOMEN_REGION.get(name, "it") if women else REGION[school]
    href = r["href"]
    slug = href.split("#")[-1].replace(".html", "") if "#" in href else href.replace(".html", "")
    main = "#" not in href
    full = FULL.get(slug) if main else None
    if dates.startswith("?") and not note:
        note = "Se desconoce el año de nacimiento."
    if fl and not note:
        note = "Solo se conocen los años en que estuvo activo."
    people.append({
        "n": name, "d": dates, "b": b, "e": e, "bu": int(bu), "eu": int(eu), "fl": int(fl),
        "s": school, "r": reg, "w": int(women), "h": "../listas-por-compositor/" + href,
        "m": int(main), "o": ("../listas-por-compositor/%s-obra-completa/index.html" % full) if full else "",
        "x": note,
    })
people.sort(key=lambda p: (p["b"], p["e"], p["n"]))

schools = []
for r in rows:
    if r["school"] not in [s["s"] for s in schools]:
        schools.append({"s": r["school"], "mapa": "../mapas-mentales/%s.html" % MAPA[r["school"]]})

N = len(people)
E = html.escape
payload = json.dumps({"p": people, "sc": schools, "rn": REG_NAME}, ensure_ascii=False, separators=(",", ":"))

chips = "".join(
    f'<button type="button" class="chip" data-r="{k}" aria-pressed="true"><i class="sw r-{k}"></i>{E(v)}</button>'
    for k, v in REG_NAME.items())

page = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Línea de tiempo del barroco · Barroco</title>
<meta name="claude:search" content="Línea de tiempo interactiva de {N} compositores y compositoras del barroco, de 1550 a 1800. Cada vida es una barra de color según su escuela: italiana, francesa, alemana, inglesa, ibérica, hispanoamericana y otras. Se puede buscar, filtrar por escuela y elegir un año para ver quién vivía entonces; cada nombre lleva a su lista de escucha.">
<meta name="description" content="Línea de tiempo de {N} compositores y compositoras del barroco (1600–1750), de Cavalieri a Esteban Salas, por escuela, con enlace a la lista de escucha de cada uno.">
<style>
:root{{color-scheme:light dark;--bg:#fbf7f0;--ink:#2a2220;--muted:#6b5d55;--line:#d8c8ad;--card:#fffdf9;--gold:#9a6b12;--wine:#7a1f2b;--band:rgba(154,107,18,.07);
--it:#257de0;--fr:#f47230;--de:#00b894;--en:#f2a600;--ib:#ee7fac;--ha:#008a17;--nl:#6a4ce2;--ce:#ec4647;--ot:#8c857c;--lab:270px}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#191514;--ink:#efe7dc;--muted:#b4a79a;--line:#4d4339;--card:#241e1c;--gold:#e0b45a;--wine:#e0848f;--band:rgba(224,180,90,.07);
--it:#338ced;--fr:#e76624;--de:#00a888;--en:#d28e05;--ib:#e24d8b;--ha:#0aac23;--nl:#9887ef;--ce:#eb6263;--ot:#8a8178}}}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.45 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
a{{color:var(--wine)}}
.w{{max-width:1180px;margin:0 auto;padding:18px 18px 48px}}
.crumb{{font-size:13px;color:var(--muted);margin:0 0 8px}}
h1{{font-family:Georgia,"Times New Roman",serif;font-weight:600;font-size:clamp(26px,5vw,38px);margin:0 0 4px;color:var(--wine)}}
.lead{{color:var(--muted);margin:0 0 14px;max-width:760px}}
.ctl{{position:sticky;top:0;z-index:6;background:var(--bg);padding:10px 0 8px;border-bottom:1px solid var(--line)}}
.row1{{display:flex;flex-wrap:wrap;gap:8px;align-items:center}}
.row1 input[type=search]{{font:inherit;flex:1 1 220px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:7px 14px}}
.row1 select,.row1 label{{font:inherit;font-size:14px}}
.row1 select{{border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:6px 10px}}
.tog{{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);border-radius:999px;padding:5px 12px;background:var(--card);cursor:pointer;user-select:none}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}}
.chip{{font:inherit;font-size:13px;display:inline-flex;align-items:center;gap:6px;border:1px solid var(--line);background:var(--card);color:var(--ink);border-radius:999px;padding:3px 11px 3px 8px;cursor:pointer}}
.chip[aria-pressed=false]{{opacity:.45;text-decoration:line-through}}
.chip:focus-visible,.tog:focus-within{{outline:3px solid var(--gold);outline-offset:1px}}
.sw{{width:12px;height:12px;border-radius:3px;display:inline-block;background:var(--c)}}
.yr{{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:8px;font-size:14px;color:var(--muted)}}
.yr input[type=range]{{flex:1 1 200px;accent-color:var(--wine)}}
.yr b{{color:var(--ink);font-variant-numeric:tabular-nums}}
.r-it{{--c:var(--it)}}.r-fr{{--c:var(--fr)}}.r-de{{--c:var(--de)}}.r-en{{--c:var(--en)}}.r-ib{{--c:var(--ib)}}.r-ha{{--c:var(--ha)}}.r-nl{{--c:var(--nl)}}.r-ce{{--c:var(--ce)}}.r-ot{{--c:var(--ot)}}
.tl{{position:relative;margin-top:6px}}
.ax{{position:sticky;top:var(--ctlh,120px);z-index:4;background:var(--bg);height:26px;margin-left:var(--lab);border-bottom:1px solid var(--line)}}
.ax span{{position:absolute;bottom:4px;transform:translateX(-50%);font-size:12px;color:var(--muted);font-variant-numeric:tabular-nums}}
.bands{{position:absolute;top:26px;bottom:0;left:var(--lab);right:0;pointer-events:none}}
.bands i{{position:absolute;top:0;bottom:0;border-left:1px dashed var(--line)}}
.bands .bz{{background:var(--band);border:0}}
.bands em{{position:sticky;top:calc(var(--ctlh,120px) + 30px);display:block;font-style:normal;font-size:11px;color:var(--muted);padding:2px 4px;white-space:nowrap}}
.grp{{font-family:Georgia,serif;font-weight:600;font-size:18px;color:var(--gold);margin:16px 0 4px;position:relative;z-index:1}}
.grp a{{font-family:system-ui,sans-serif;font-weight:400;font-size:13px;margin-left:8px}}
.r{{display:flex;align-items:center;min-height:24px;position:relative;z-index:1;border-radius:6px}}
.r:hover{{background:color-mix(in srgb,var(--gold) 10%,transparent)}}
.lb{{width:var(--lab);flex:0 0 var(--lab);padding-right:10px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:14px}}
.lb a{{text-decoration:none;color:var(--ink)}}
.lb a:hover,.lb a:focus-visible{{color:var(--wine);text-decoration:underline}}
.lb small{{color:var(--muted);margin-left:6px;font-variant-numeric:tabular-nums}}
.lb .q{{color:var(--gold);cursor:help}}
.tr{{position:relative;flex:1;height:24px}}
.bar{{position:absolute;top:7px;height:10px;border-radius:4px;background:var(--c);display:block}}
.bar.bu{{border-top-left-radius:0;border-bottom-left-radius:0;-webkit-mask-image:linear-gradient(90deg,transparent,#000 22px);mask-image:linear-gradient(90deg,transparent,#000 22px)}}
.bar.eu{{border-top-right-radius:0;border-bottom-right-radius:0;-webkit-mask-image:linear-gradient(270deg,transparent,#000 22px);mask-image:linear-gradient(270deg,transparent,#000 22px)}}
.bar.bu.eu{{-webkit-mask-image:linear-gradient(90deg,transparent,#000 22px,#000 calc(100% - 22px),transparent);mask-image:linear-gradient(90deg,transparent,#000 22px,#000 calc(100% - 22px),transparent)}}
.bar.fl{{background:repeating-linear-gradient(135deg,var(--c) 0 4px,transparent 4px 7px)}}
.oc{{position:absolute;top:3px;font-size:11px;text-decoration:none;white-space:nowrap;color:var(--muted);padding-left:6px}}
.oc:hover{{color:var(--wine)}}
.dim{{opacity:.22}}
.yl{{position:absolute;top:26px;bottom:0;width:0;border-left:2px solid var(--wine);z-index:3;pointer-events:none;display:none}}
.yl.on{{display:block}}
#tip{{position:fixed;z-index:20;pointer-events:none;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px 11px;font-size:13px;max-width:300px;box-shadow:0 4px 18px rgba(0,0,0,.15);display:none}}
#tip b{{display:block;font-size:14px}}
#tip span{{color:var(--muted);display:block}}
.none{{color:var(--muted);padding:20px 0}}
.nota{{margin-top:28px;color:var(--muted);font-size:13.5px;max-width:820px}}
.nota .eg{{display:inline-block;width:46px;height:10px;border-radius:4px;vertical-align:middle;background:var(--it)}}
@media (max-width:720px){{
 :root{{--lab:0px}}
 .r{{flex-wrap:wrap;min-height:0;padding:3px 0}}
 .lb{{flex:1 0 100%;width:100%;padding:0;white-space:normal}}
 .tr{{flex:1 0 100%;height:16px}}
 .bar{{top:3px}}
 .oc{{display:none}}
}}
</style></head>
<body><div class="w">
<p class="crumb"><a href="../index.html">← Barroco</a> · <a href="../listas-por-compositor/index.html">Todos los compositores</a></p>
<h1>Línea de tiempo del barroco</h1>
<p class="lead">{N} compositores y compositoras, de los primeros ensayos de ópera en Florencia a los últimos maestros de capilla de los virreinatos. Cada barra es una vida; el color dice de dónde era su escuela. Toca un nombre para abrir su lista de escucha.</p>
<div class="ctl" id="ctl">
 <div class="row1">
  <input id="q" type="search" placeholder="Buscar un compositor…" aria-label="Buscar un compositor">
  <select id="ord" aria-label="Orden">
   <option value="b">Todos, por año de nacimiento</option>
   <option value="s">Agrupados por escuela</option>
  </select>
  <label class="tog"><input type="checkbox" id="mn"> Solo los 20 con obra completa</label>
  <label class="tog"><input type="checkbox" id="wm"> Solo compositoras</label>
 </div>
 <div class="chips" id="chips">{chips}</div>
 <div class="yr"><label class="tog"><input type="checkbox" id="yon"> ¿Quién vivía en…?</label>
  <input type="range" id="y" min="1560" max="1800" step="1" value="1700" aria-label="Año"><b id="yv">1700</b><span id="yc"></span></div>
</div>
<div class="tl" id="tl">
 <div class="ax" id="ax"></div>
 <div class="bands" id="bands"></div>
 <div class="yl" id="yl"></div>
 <div id="rows"></div>
</div>
<div id="tip" role="tooltip"></div>
<p class="nota"><span class="eg" style="-webkit-mask-image:linear-gradient(90deg,transparent,#000 22px);mask-image:linear-gradient(90deg,transparent,#000 22px)"></span> Un extremo difuminado indica una fecha aproximada (c. = hacia) o desconocida; <span class="eg" style="background:repeating-linear-gradient(135deg,var(--it) 0 4px,transparent 4px 7px)"></span> una barra rayada, que solo se conocen los años en que estuvo activo (fl.). El signo <span style="color:var(--gold)">≈</span> junto a las fechas señala las que se discuten; pasa el cursor para ver la nota. Las compositoras llevan el color de la región donde trabajaron. Las fechas vienen de las fichas de cada compositor; las dudosas se revisaron contra Wikipedia y se corrigieron donde hacía falta.</p>
</div>
<script id="data" type="application/json">{payload}</script>
<script>
(function(){{
var D=JSON.parse(document.getElementById('data').textContent),P=D.p,MIN=1540,MAX=1810;
function pc(y){{return ((y-MIN)/(MAX-MIN)*100).toFixed(3)+'%';}}
var ax=document.getElementById('ax'),bands=document.getElementById('bands'),rowsEl=document.getElementById('rows');
for(var y=1550;y<=1800;y+=25){{var s=document.createElement('span');s.style.left=pc(y);s.textContent=(y%50===0||innerWidth>720)?y:'';ax.appendChild(s);}}
[[1600,1650,'Barroco temprano'],[1650,1700,'Barroco medio'],[1700,1750,'Barroco tardío']].forEach(function(b,i){{
 var z=document.createElement('i');z.className='bz';z.style.left=pc(b[0]);z.style.width=(((b[1]-b[0])/(MAX-MIN))*100)+'%';
 if(i%2)z.style.background='transparent';z.innerHTML='<em>'+b[2]+'</em>';bands.appendChild(z);}});
[1600,1650,1700,1750].forEach(function(y){{var l=document.createElement('i');l.style.left=pc(y);bands.appendChild(l);}});
function esc(t){{return t.replace(/[&<>"]/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c];}});}}
function norm(t){{return t.normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').toLowerCase();}}
P.forEach(function(p,i){{
 var r=document.createElement('div');r.className='r r-'+p.r;r.dataset.i=i;
 var cls='bar'+(p.bu?' bu':'')+(p.eu?' eu':'')+(p.fl?' fl':'');
 r.innerHTML='<div class="lb"><a href="'+esc(p.h)+'">'+esc(p.n)+'</a><small>'+esc(p.d)+'</small>'+(p.x&&!p.fl?' <span class="q" title="'+esc(p.x)+'">≈</span>':'')+'</div>'+
  '<div class="tr"><span class="bar '+cls+'" style="left:'+pc(p.b)+';width:'+(((Math.max(p.e-p.b,2))/(MAX-MIN))*100)+'%"></span>'+
  (p.o?'<a class="oc" href="'+esc(p.o)+'" style="left:'+pc(p.e)+'">obra completa</a>':'')+'</div>';
 p.el=r;p.k=norm(p.n+' '+p.s+' '+D.rn[p.r]);
}});
var q=document.getElementById('q'),ord=document.getElementById('ord'),mn=document.getElementById('mn'),wm=document.getElementById('wm'),
 yon=document.getElementById('yon'),yr=document.getElementById('y'),yv=document.getElementById('yv'),yc=document.getElementById('yc'),yl=document.getElementById('yl'),
 off={{}};
document.querySelectorAll('.chip').forEach(function(c){{c.addEventListener('click',function(){{var k=c.dataset.r;off[k]=!off[k];c.setAttribute('aria-pressed',off[k]?'false':'true');draw();}});}});
function vis(p){{var t=norm(q.value.trim());return !off[p.r]&&(!mn.checked||p.o)&&(!wm.checked||p.w)&&(!t||p.k.indexOf(t)>=0);}}
function draw(){{
 rowsEl.textContent='';var list=P.filter(vis),n=0;
 if(ord.value==='s'){{
  D.sc.forEach(function(sc){{var g=list.filter(function(p){{return p.s===sc.s;}});if(!g.length)return;
   var h=document.createElement('div');h.className='grp';h.innerHTML=esc(sc.s)+' <a href="'+esc(sc.mapa)+'">mapa de la escuela</a>';rowsEl.appendChild(h);
   g.forEach(function(p){{rowsEl.appendChild(p.el);}});}});
 }} else list.forEach(function(p){{rowsEl.appendChild(p.el);}});
 if(!list.length){{var e=document.createElement('p');e.className='none';e.textContent='Ningún compositor coincide con la búsqueda.';rowsEl.appendChild(e);}}
 year(list);
}}
function year(list){{
 list=list||P.filter(vis);var y=+yr.value;yv.textContent=y;
 if(!yon.checked){{yl.classList.remove('on');P.forEach(function(p){{p.el.classList.remove('dim');}});yc.textContent='';return;}}
 yl.classList.add('on');var lab=parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--lab'))||0;
 yl.style.left='calc('+lab+'px + (100% - '+lab+'px) * '+((y-MIN)/(MAX-MIN)).toFixed(4)+')';
 var a=0;list.forEach(function(p){{var alive=p.b<=y&&y<=p.e;p.el.classList.toggle('dim',!alive);if(alive)a++;}});
 yc.textContent='· '+a+(a===1?' vivo':' vivos')+' en '+y+' de '+list.length+' en la lista';
}}
[q,ord,mn,wm].forEach(function(e){{e.addEventListener('input',draw);e.addEventListener('change',draw);}});
yr.addEventListener('input',function(){{if(!yon.checked)yon.checked=true;year();}});yon.addEventListener('change',function(){{year();}});
var tip=document.getElementById('tip');
rowsEl.addEventListener('mousemove',function(ev){{var r=ev.target.closest('.r');if(!r){{tip.style.display='none';return;}}var p=P[r.dataset.i];
 tip.innerHTML='<b>'+esc(p.n)+'</b><span>'+esc(p.d)+(p.fl?'':' · unos '+(p.e-p.b)+' años')+'</span><span>'+esc(p.s)+'</span>'+(p.x?'<span>'+esc(p.x)+'</span>':'');
 tip.style.display='block';var x=ev.clientX+14,yy=ev.clientY+14;if(x+310>innerWidth)x=ev.clientX-314;if(yy+110>innerHeight)yy=ev.clientY-110;tip.style.left=x+'px';tip.style.top=yy+'px';}});
rowsEl.addEventListener('mouseleave',function(){{tip.style.display='none';}});
function ctlh(){{document.documentElement.style.setProperty('--ctlh',document.getElementById('ctl').offsetHeight+'px');}}
addEventListener('resize',function(){{ctlh();year();}});ctlh();draw();
}})();
</script>
</body></html>
"""
open(dst, "w", encoding="utf-8").write(page)
print(N, "compositores ->", dst)
