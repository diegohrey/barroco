import json, os, re
import os
D = os.path.dirname(os.path.abspath(__file__)) + "/"
NK = {"C": "do", "D": "re", "E": "mi", "F": "fa", "G": "sol", "A": "la", "B": "si"}
def key_es(k):
    k = k.strip()
    if not k: return ""
    if "/" in k: return " / ".join(key_es(x) for x in k.split("/"))
    m = re.match(r"([A-G])(?:-(flat|sharp))?\s+(major|minor)$", k)
    if not m: return k
    n = NK[m[1]] + {"flat": " bemol", "sharp": " sostenido", None: ""}[m[2]]
    return n + (" mayor" if m[3] == "major" else " menor")
def fecha(s):
    s = s.replace("before", "antes de").replace(" or antes de", " o antes").replace("by ", "hacia ")
    return s
out = []
def add(num, cat, sub, t, k="", f="", n="", st=""):
    for x in (num, cat, sub, t, k, f, n, st): assert "|" not in x, x
    out.append("|".join([num, cat, sub, t, k, f, n, st]))

P = D + "purcell-z/"
# ---- part 1
ANT = {"V": "Verse anthem (con solistas)", "F": "Full anthem (coral)"}
HY_SUB = {"catch": "Glorias y cánones", "gloria": "Glorias y cánones", "chant": "Salmodias", "tune": "Salmodias",
          "sacred": "Himnos y salmos a varias voces", "psalm": "Himnos y salmos a varias voces", "hymn": "Himnos y canciones sacras"}
for l in open(P + "p1.txt", encoding="utf-8"):
    z, c, ty, t, d, n = l.rstrip("\n").split("|")
    d = fecha(d); st = ""
    if c == "AN":
        nn = ANT[ty]; k = ""
        if n == "two": nn += "; hay dos versiones (A y B)"
        elif n == "two58": nn += "; hay dos versiones, 58b es la coral"
        elif n == "frag46": nn += "; fragmento del Z. 46"
        elif n: k = key_es(n)
        add(z, "anthems", "", t, k, d, nn)
    elif c == "HY":
        sub = HY_SUB[ty]
        if 101 <= int(z) <= 109: sub = "Glorias y cánones"
        if 130 <= int(z) <= 144: sub = "Himnos y salmos a varias voces"
        k, nn = "", ""
        if ty == "catch": nn = "catch; quizá fue originalmente un aleluya"
        if ty == "gloria": nn = "Gloria Patri"
        if n.startswith("canon"):
            parts = n.split(", ")
            nn = ("Gloria Patri; " if ty == "gloria" else "") + "canon " + parts[0][6:].replace(" in ", " en ")
            if len(parts) > 1: k = key_es(parts[1])
        elif n == "dudosa": st = "D"; nn = "autoría dudosa"
        elif n == "evening": nn = "An Evening Hymn on a Ground"
        elif n: k = key_es(n)
        if ty == "psalm": nn = "salmo"
        add(z, "himnos", sub, t, k, d, nn, st)
    elif c == "SE":
        add(z, "himnos", "Servicios", t, "", d, n)
    elif c == "CT":
        add(z, "catches", "", t, "", d, "catch (canon cómico)")
    elif c == "OD":
        nn, k = "", ""
        for part in [x.strip() for x in n.split(";") if x.strip()]:
            if part == "cecilia": nn = "Oda para el día de santa Cecilia de 1692"
            elif part == "yorkshire": nn = "Yorkshire Feast Song"
            elif part == "james": nn = "Oda de bienvenida para Jacobo II"
            elif part == "gloucester": nn = "Oda de cumpleaños para el duque de Gloucester"
            else: k = key_es(part)
        add(z, "odas", "", t, k, d, nn)
    elif c == "SO":
        add(z, "canciones", "Z 351–444", t, "", d, "autoría incierta" if n else "", "D" if n else "")
for l in open(P + "canciones2.txt", encoding="utf-8"):
    z, t, d = l.rstrip("\n").split("|")
    zi = int(z)
    sub = "Z 351–444" if zi <= 444 else "Z 461–473" if zi <= 473 else "Z 482–525" if zi <= 525 else "Z 541–547"
    add(z, "canciones", sub, t, "", d, "")
# ---- teatro y óperas
LAB = [("Overture", "Obertura"), ("Slow Air", "Aire lento"), ("Song tune", "Tonada"), ("Trumpet Air", "Aire de trompeta"),
       ("Trumpet Overture", "Obertura con trompeta"), ("Trumpet Tune", "Tonada de trompeta"), ("Trumpet tune", "Tonada de trompeta"),
       (r"(\d)(?:st|nd|rd|th) Act Tune", r"Música del acto \1"), (r"2nd Act Music", "Música del acto 2"),
       ("1st Music", "Primera música"), ("2nd Music", "Segunda música"),
       ("Song", "Canción"), ("Aria", "Aria"), ("Air", "Aire"), ("Chorus", "Coro"), ("Duet", "Dúo"), ("Trio", "Trío"), ("Quartet", "Cuarteto"),
       ("Prelude", "Preludio"), ("Symphony", "Sinfonía"), ("Dialogue", "Diálogo"), ("Recitative", "Recitativo"), ("Epilogue", "Epílogo"),
       ("Hornpipe on a ground", "Hornpipe sobre un bajo obstinado"), ("Minuet", "Minueto"), ("Jig", "Giga"), ("Saraband", "Zarabanda"),
       ("Chaconne", "Chacona"), ("March", "Marcha"), ("Scotch tune", "Tonada escocesa"), ("Dance", "Danza"), ("Ground", "Bajo obstinado"),
       ("Masque", "Mascarada"), ("Echo", "Eco"), ("Canaries", "Canarios"), ("Curtain Tune on a Bajo obstinado", "Música de telón sobre un bajo obstinado"),
       (r"\band\b", "y"), ("Two in one upon a Bajo obstinado", "dos en uno sobre un bajo obstinado")]
def lab(s):
    m = re.match(r'([^"]*?)(,?\s*)("[^"]*".*)?$', s)
    head, q = m[1], m[3] or ""
    for a, b in LAB: head = re.sub(a if a.startswith(("(", "\\")) else r"\b" + re.escape(a) + r"\b", b, head)
    a, sep, b = head.partition(",")
    head = a[:1] + a[1:].lower() + sep + b
    if q: return (head.rstrip(", ") + ": " + q) if head.strip() else q
    return head
for fn, cat in (("teatro.txt", "teatro"), ("operas.txt", "operas")):
    sub = None; act = ""
    for l in open(P + fn, encoding="utf-8"):
        l = l.rstrip("\n")
        if not l: continue
        if l.startswith("#"):
            p = l[1:].split("|")
            z, t, d = p[0], p[1], fecha(p[2]); genre = p[3] if len(p) > 3 else "Música de escena para la obra de teatro"
            sub = f"{t} (Z. {z}, {d})"; act = ""
            continue
        if l.startswith("="): act = l[1:]; continue
        m, t = l.split("|", 1)
        tt = lab(t)
        nn = ("Música de escena para la obra de teatro " if cat == "teatro" else genre + " ") + sub.split(" (Z.")[0]
        if act: nn += ", " + act[0].lower() + act[1:]
        add(f"{z}/{m}", cat, sub, tt, "", d, nn, "D" if "discutida" in genre else "")
for l in open(P + "instr.txt", encoding="utf-8"):
    z, c, sub, t, k, d = l.rstrip("\n").split("|")
    t = t.replace(" (chacona)", "")
    sub = sub.replace("Sonnata's of III Parts (doce sonatas, c. 1680)", "Doce sonatas a tres partes (c. 1680)").replace("Ten Sonatas in Four Parts (diez sonatas, c. 1680)", "Diez sonatas a cuatro partes (c. 1680)")
    cat = {"TE": "teclado", "CA": "camara", "FU": "anthems"}[c]
    nn = "comparte número con una suite en sol mayor" if z == "770" else ""
    add(z, cat, sub if c != "FU" else "Música para el funeral de la reina María (1695)", t, key_es(k), d, nn)
add("!Z 860/27/17/58c", "anthems", "Música para el funeral de la reina María (1695)", "Funeral Sentences", "", "1695", "reúne Man that is born of woman, In the midst of life y Thou knowest, Lord")
X = [("ZD 4", "Verse anthem", "O God, they that love thy name", ""), ("ZD 171", "Canción", "A poor blind woman", ""),
     ("ZD 172", "Canción", "When the cock begins to crow", ""), ("ZD 201", "Canción", "When night her purple veil had softly spread", ""),
     ("ZD 221", "Teclado", "Ground", "C minor"), ("ZD 222", "Teclado", "Ground", "D minor"),
     ("ZN 66", "Verse anthem", "If the Lord himself", ""), ("ZN 773", "Teclado", "Preludio", "G minor/D minor"),
     ("ZS 69", "Canción", "Sweet tyranness, I now resign", ""), ("ZS 70", "Canción", "Sweet tyranness, I now resign (versión a solo)", "")]
for n, ty, t, k in X:
    add("!" + n, "otras", "Números Z con letra (ZD, ZN, ZS)", t, key_es(k), "1667" if n == "ZS 69" else "1678" if n == "ZS 70" else "", ty.lower() if ty != "Verse anthem" else "verse anthem")
ZT = """675|Aire|D minor|
676|Aire|D minor|
677|Canario|B-flat major|
678|Tonada de trompeta|C major|1696
680|Chacona|G minor|1696
681|Bajo obstinado|C minor|
682|A New Ground|E minor|1687
683|Hornpipe|B-flat major|
684|Hornpipe|D minor|
685|Hornpipe|E minor|
686|Giga|G minor|1696
687|Marcha|C major|1696
688|Minueto|D minor|1687
689|Minueto|D minor|1687
690|Obertura|C minor|
691|Obertura|D major|
692|Obertura|D major|
693/1|Obertura|G minor|
693/2|Aire|G minor|
694|Tonada|C major|1687
695|Tonada|C major|1687
696/1|Aire|D minor|
696/2|Aire|D minor|
697|Tonada de trompeta|C major|1696
698|Tonada de trompeta|C major|1696"""
for l in ZT.split("\n"):
    n, t, k, d = l.split("|")
    add("!ZT " + n, "otras", "Arreglos para teclado (ZT)", t, key_es(k), d, "segunda versión del ZT 675" if n == "696/1" else "")
add("s/n", "otras", "Obras sin número Z", "I was glad when they said unto me", "", "1685", "full anthem; antes atribuido a John Blow")
add("s/n", "otras", "Obras sin número Z", "Aire para teclado", "fa", "", "")
add("s/n", "otras", "Obras sin número Z", "Preludio para teclado", "do", "", "atribuido a Purcell", "D")
add("s/n", "otras", "Obras sin número Z", "Voluntario para teclado", "", "", "atribuido a Purcell", "D")
for i, l in enumerate(out):
    if l.startswith("!ZD") or l.startswith("!ZS"):
        p = l.split("|"); p[6] = (p[6] + "; " if p[6] else "") + "apéndice del catálogo de Zimmerman"; out[i] = "|".join(p)
os.makedirs(D + "obra-purcell", exist_ok=True)
open(D + "obra-purcell/obras.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("purcell", len(out))

# ---- Corelli
out = []
FOR = {"2 violins, violone (or archlute), continuo (organ)": "dos violines, violone (o archilaúd) y continuo (órgano)",
       "2 violins, violone, continuo": "dos violines, violone y continuo", "violin, continuo": "violín y continuo",
       "2 violins, cello, strings, continuo": "concertino de dos violines y violonchelo, cuerdas y continuo",
       "strings, continuo": "cuerdas y continuo", "2 violins, violetta, bass": "dos violines, violetta y bajo",
       "oboe/trumpet, 2 violins, continuo": "oboe o trompeta, dos violines y continuo", "2 violins, cello, organ": "dos violines, violonchelo y órgano", "": ""}
OPS = {"OP1": ("op1", "Sonate da chiesa a tre, Op. 1 (Roma, 1681)"), "OP2": ("op2", "Sonate da camera a tre, Op. 2 (Roma, 1685)"),
       "OP3": ("op3", "Sonate da chiesa a tre, Op. 3 (Roma, 1689)"), "OP4": ("op4", "Sonate da camera a tre, Op. 4 (Roma, 1694)"),
       "OP5": ("op5", "Sonate a violino e violone o cimbalo, Op. 5 (Roma, 1700)"), "OP6": ("op6", "Concerti grossi, Op. 6 (Ámsterdam, 1714)")}
for l in open(D + "corelli/corelli.txt", encoding="utf-8"):
    c, n, k, d, f, note = l.rstrip("\n").split("|")
    fo = FOR[f]
    if c.startswith("OP"):
        cat, sub = OPS[c]; op = c[2:]
        if op in "1234": t = f"Sonata a tres n.º {n}"
        elif op == "5":
            t = f"Sonata para violín n.º {n}" + (" «La Follia»" if n == "12" else "")
            fo += "; sonata da " + ("chiesa" if int(n) <= 6 else "camera") + (", 23 variaciones sobre la Folía" if n == "12" else "")
        else:
            t = f"Concerto grosso n.º {n}" + (" «Fatto per la notte di Natale» (Concierto de Navidad)" if n == "8" else "")
        if c == "OP4" and n == "9": k = "B-flat major"
        add(f"{op}/{n}", cat, "", t, key_es(k), d, fo)
    elif c == "WOO":
        t = {"1": "Sinfonia", "2": "Sonata a quattro", "3": "Sonata a quattro", "4": "Sonata a quattro"}.get(n, "Sonata a tre")
        nn = fo
        if note == "Lulier": nn = (nn + "; " if nn else "") + "obertura del oratorio Santa Beatrice d'Este de G. L. Lulier"
        sub = "Seis sonate a tre (publicadas en 1714)" if int(n) >= 5 else ""
        add("!WoO " + n, "woo", sub, t, key_es(k), d, nn, "P" if n == "3" else "")
        if n == "3": out[-1] = out[-1].replace("|P", "|P").replace(f"|{d}|", f"|{d}|incompleta y dudosa", 1) if False else out[-1]
    else:
        t, nn = {"fuga": ("Fuga a quattro voci", "espuria: publicada por F. M. Veracini en Il trionfo della pratica musicale como obra de «Gallario Riccoleno», casi un anagrama de Corelli"),
                 "espuria": ("Sonata para violín", "espuria"), "dudosa4": ("Sonata para violín", "n.º 4 de las 12 Sonate a violino solo col basso continuo; autoría dudosa"),
                 "dudosa5": ("Sonata para violín", "n.º 5 de las 12 Sonate a violino solo col basso continuo; autoría dudosa"),
                 "assisi": ("12 sonatas «de Asís»", "espurias")}[note]
        add("!Anh. " + n, "anh", "", t, key_es(k), d, (fo + "; " if fo and note != "fuga" else "") + nn, "D")
# WoO 3: incomplete/dubious
out = [x.replace("!WoO 3|woo||Sonata a quattro||1699||P", "!WoO 3|woo||Sonata a quattro||1699|incompleta y dudosa|D") for x in out]
os.makedirs(D + "obra-corelli", exist_ok=True)
open(D + "obra-corelli/obras.txt", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("corelli", len(out))
