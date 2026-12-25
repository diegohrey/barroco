#!/usr/bin/env python3
"""Genera la obra completa de un compositor a partir de _datos/obra-<x>/meta.json y obras.txt.
Uso: python3 -I gen_generico.py DIR_DATOS DIR_SALIDA_RAIZ   (ver obra-generica/FORMATO.md)"""
import html, json, os, sys
E = lambda s: html.escape(s or "", quote=True)
HERE = os.path.dirname(os.path.abspath(__file__))
src, root = sys.argv[1], sys.argv[2]
M = json.load(open(os.path.join(src, "meta.json"), encoding="utf-8"))
rows = []
for ln, l in enumerate(open(os.path.join(src, "obras.txt"), encoding="utf-8"), 1):
    l = l.rstrip("\n")
    if not l.strip(): continue
    p = l.split("|")
    assert len(p) == 8, (ln, l)
    num, cat, sub, t, k, f, n, st = [x.strip() for x in p]
    assert st in ("", "D", "P"), (ln, st)
    rows.append(dict(num=num, cat=cat, sub=sub, T=t, K=k, F=f, N=n, d=st != ""))
cats = M["categorias"]; ids = [c["id"] for c in cats]
for r in rows: assert r["cat"] in ids, r
PFX, NAME, OWN = M["prefijo"], M["nombre"], M["slug"]
OUT = os.path.join(root, M["carpeta"]); os.makedirs(OUT, exist_ok=True)
for f in os.listdir(OUT):
    if f.endswith(".html") or f == "catalogo.json": os.remove(os.path.join(OUT, f))
def label(r):
    n = r["num"]
    if n.startswith("!"): return n[1:]
    if n.lower() in ("s/n", ""): return M["sin_numero"]
    return f"{PFX} {n}" if PFX else n
CSS = open(os.path.join(HERE, "estilo.css"), encoding="utf-8").read()
JS = open(os.path.join(HERE, "obra.js"), encoding="utf-8").read().replace("__WHO__", M["busqueda"].replace("'", "\\'")).replace("'sin HWV'", json.dumps(M["sin_numero"]))
SEARCH = f"Catálogo completo de las obras de {M['nombre_completo']} en español ({M['catalogo']}), con {len(rows)} entradas y enlaces para escuchar cada obra en YouTube, Spotify y YouTube Music."
FOOT = ("<footer>" + E(M["fuente"]) + (" " + E(M["incompleto"]) if M.get("incompleto") else "") +
        " Las obras dudosas, de otros autores o perdidas van en gris y pueden ocultarse. Toca una obra (▶) para buscarla en YouTube, Spotify o YouTube Music.</footer>")
def page(title, body):
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="{E(SEARCH)}">
<style>{CSS}</style></head>
<body><div class="w">{body}{FOOT}</div><script>{JS}</script></body></html>"""
def li(r):
    cls = ' class="d"' if r["d"] else ""
    k = f'<span class="k">{E(r["K"])}</span>' if r["K"] and r["K"].lower() not in r["T"].lower() else ""
    note = f'<span class="n">{E(r["N"])}</span>' if r["N"] else ""
    f = f'<span class="f">{E(r["F"])}</span>' if r["F"] else ""
    return f'<li{cls}><b>{E(label(r))}</b><span class="t">{E(r["T"])}</span>{k}{note}{f}</li>'
LIMIT = 27000  # bytes de lista por página (la página completa queda por debajo de 40 KB)
pages = []  # (cat, part, filename, [(sub, [rows])])
for c in cats:
    rs = [r for r in rows if r["cat"] == c["id"]]
    if not rs: continue
    parts, cur, size, ps = [], [], 0, None
    for r in rs:
        s = len(li(r).encode()) + 2
        if r["sub"] != ps: s += len(r["sub"].encode()) + 60; ps = r["sub"]
        if cur and size + s > LIMIT: parts.append(cur); cur, size, ps = [], 0, None
        cur.append(r); size += s
    if cur: parts.append(cur)
    for i, pr in enumerate(parts):
        fn = c["id"] + ("" if i == 0 else f"-{i+1}") + ".html"
        pages.append((c, i, len(parts), fn, pr, rs))
first = {c["id"]: next(p[3] for p in pages if p[0] is c) for c in cats if any(p[0] is c for p in pages)}
def toc(cur):
    return '<ul class="toc">' + "".join(f'<li><a href="{first[c["id"]]}"{" class=on" if c["id"] == cur else ""}>{E(c["corto"])}</a></li>' for c in cats if c["id"] in first) + "</ul>"
for c, i, n, fn, pr, rs in pages:
    ndub = sum(1 for r in rs if r["d"])
    nav = ""
    if n > 1:
        sibs = [p for p in pages if p[0] is c]
        def rng(p): return f"{label(p[4][0])} – {label(p[4][-1])}"
        nav = '<p class="meta">Partes: ' + " · ".join(
            (f"<b>{j+1}</b>" if j == i else f'<a href="{p[3]}" title="{E(rng(p))}">{j+1}</a>') for j, p in enumerate(sibs)) + f" · esta parte: {E(rng((c, i, n, fn, pr)))}</p>"
    cnt = f"{len(rs)} entradas" + (f" del catálogo {PFX}" if PFX and PFX not in ("Op.",) else "")
    body = (f'<p class="crumb"><a href="index.html">← Obra completa de {E(NAME)}</a> · <a href="../{OWN}.html">Lista de escucha de {E(NAME)}</a></p>'
            f'<h1>{E(c["titulo"])}</h1><p class="meta">{cnt} · {ndub} dudosas, de otros autores o perdidas</p>{nav}'
            f'<p class="intro">{E(c["desc"])}</p>{toc(c["id"])}'
            '<div class="bar"><input id="f" type="search" placeholder="Filtrar por título, número o tonalidad…" aria-label="Filtrar">'
            '<label><input id="d" type="checkbox" checked> Mostrar dudosas y perdidas</label></div>')
    secs, cs, items = [], None, []
    for r in pr:
        if r["sub"] != cs:
            if items: secs.append((cs, items))
            cs, items = r["sub"], []
        items.append(r)
    if items: secs.append((cs, items))
    for h, items in secs:
        body += "<section>" + (f"<h2>{E(h)}</h2>" if h else "") + '<ul class="c">' + "".join(li(r) for r in items) + "</ul></section>"
    if n > 1 and i < n - 1:
        body += f'<p class="meta"><a href="{[p for p in pages if p[0] is c][i+1][3]}">Sigue en la parte {i+2} →</a></p>'
    t = f"{NAME}, {c['titulo']}" + (f" ({i+1}/{n})" if n > 1 else "") + " · Obra completa"
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write(page(t, body))
cards = "".join(f'<a class="card" href="{first[c["id"]]}"><b>{E(c["titulo"])}</b><span>{sum(1 for r in rows if r["cat"] == c["id"])} entradas</span></a>' for c in cats if c["id"] in first)
what = f"catálogo {PFX}" if PFX and PFX != "Op." else "catálogo"
body = (f'<p class="crumb"><a href="../index.html">← El barroco por compositor</a> · <a href="../{OWN}.html">Lista de escucha de {E(NAME)}</a></p>'
        f'<h1>{E(M["nombre_completo"])}: obra completa</h1>'
        f'<p class="meta">{len(rows)} entradas · {E(M["catalogo"])}</p>'
        f'<p class="intro">{E(M["intro"])} Toca cualquier obra para buscarla en YouTube, Spotify o YouTube Music. Si buscas por dónde empezar, '
        f'la <a href="../{OWN}.html">lista de escucha de {E(NAME)}</a> trae sus obras esenciales en orden.</p>'
        f'<div class="bar"><input id="g" type="search" placeholder="Buscar en todo el {what}: título, número o tonalidad…" aria-label="Buscar en todo el catálogo"></div>'
        '<ul class="c" id="res"></ul>'
        f'<h2>Por categorías</h2><div class="grid">{cards}</div>')
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page(f"{NAME}: obra completa", body))
pg = {}
for c, i, n, fn, pr, rs in pages:
    for r in pr: pg[id(r)] = fn[:-5]
catalog = [[label(r), r["T"], r["K"], pg[id(r)], 1 if r["d"] else 0, next(c["corto"] for c in cats if c["id"] == r["cat"])] for r in rows]
json.dump(catalog, open(os.path.join(OUT, "catalogo.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
big = max(os.path.getsize(os.path.join(OUT, f)) for f in os.listdir(OUT) if f.endswith(".html"))
print(f"{M['carpeta']}: {len(rows)} obras, {len(pages)} páginas, mayor {big} B, {sum(r['d'] for r in rows)} en gris")
assert big < 40000, big
