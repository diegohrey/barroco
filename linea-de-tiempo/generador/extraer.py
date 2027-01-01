# Saca de listas-por-compositor/index.html la lista de compositores con escuela, fechas y enlace.
# Uso: python3 -I extraer.py ../../listas-por-compositor/index.html compositores.json
import re,json,sys,html
s=open(sys.argv[1],encoding='utf-8').read()
groups=re.findall(r'<div class="grp"><h2><a href="([^"]+)"[^>]*>([^<]+)</a></h2><p class="meta">([^<]*)</p><ul class="all">(.*?)</ul>',s,re.S)
out=[]
for href,title,meta,ul in groups:
    for a,name,d in re.findall(r'<li data-s><a href="([^"]+)">([^<]+)</a> <small>([^<]*)</small></li>',ul):
        out.append(dict(school=html.unescape(title),schoolpage=href,href=a,name=html.unescape(name),dates=html.unescape(d)))
fulls=re.findall(r'<a href="([^"]*obra-completa/[^"]*)">([^<]+)</a>',s)
print(len(groups),len(out),file=sys.stderr)
for g in groups: print(g[1],g[2],file=sys.stderr)
print(fulls,file=sys.stderr)
json.dump(dict(rows=out,fulls=fulls),open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
