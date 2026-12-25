# Genera la obra completa de Vivaldi (RV) o de Händel (HWV) en páginas ligeras.
# Uso: python3 -I gen_obra.py vivaldi|handel CARPETA_DATOS CARPETA_SALIDA
import sys, os, re, html, json, glob

WHO, SRC, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
E = lambda s: html.escape(s or "", quote=True)

NOTE_KEY = {"C": "do", "D": "re", "E": "mi", "F": "fa", "G": "sol", "A": "la", "B": "si"}
def key_es(k):
    k = (k or "").strip()
    m = re.match(r"^([A-G])([♭♯]?)\s*(major|minor)?$", k)
    if not m: return k
    return NOTE_KEY[m.group(1)] + {"♭": " bemol", "♯": " sostenido", "": ""}[m.group(2)] + {"major": " mayor", "minor": " menor", None: ""}[m.group(3)]

def tr(s, table):
    for a, b in table: s = re.sub(a, b, s)
    return s

NUMW = {"2": "dos", "3": "tres", "4": "cuatro"}
INST = [  # (inglés, singular, plural)
    ("double string orchestra", "doble orquesta de cuerdas", "doble orquesta de cuerdas"),
    ("violin in tromba marina", "violín in tromba marina", "violines in tromba marina"), ("violins in tromba marina", "violines in tromba marina", "violines in tromba marina"),
    ("violin in echo", "violín en eco", "violines en eco"), ("cello all'inglese", "violonchelo all'inglese", "violonchelos all'inglese"),
    ("viola d'amore", "viola d'amore", "viole d'amore"), ("viole all'inglese", "viola all'inglese", "viole all'inglese"),
    ("organ obbligato", "órgano obligado", "órganos obligados"), ("viola da gamba", "viola da gamba", "violas da gamba"),
    ("violin", "violín", "violines"), ("cello", "violonchelo", "violonchelos"), ("viola", "viola", "violas"),
    ("double bass", "contrabajo", "contrabajos"), ("bassoon", "fagot", "fagotes"), ("oboe", "oboe", "oboes"),
    ("flute", "flauta", "flautas"), ("flautino", "flautín", "flautines"), ("recorder", "flauta dulce", "flautas dulces"),
    ("clarinet", "clarinete", "clarinetes"), ("horn", "trompa", "trompas"), ("trumpet", "trompeta", "trompetas"),
    ("timpani", "timbales", "timbales"), ("lute", "laúd", "laúdes"), ("mandolin", "mandolina", "mandolinas"),
    ("theorbo", "tiorba", "tiorbas"), ("chalumeau", "chalumeau", "chalumeaux"), ("harpsichord", "clave", "claves"),
    ("organ", "órgano", "órganos"), ("strings", "cuerdas", "cuerdas"), ("soprano", "soprano", "sopranos"),
    ("alto", "contralto", "contraltos"), ("tenor", "tenor", "tenores"), ("bass", "bajo", "bajos"),
    ("solo violin", "violín solista", "violines solistas"),
]
def join_es(lst):
    lst = [x for x in lst if x]
    return ", ".join(lst[:-1]) + " y " + lst[-1] if len(lst) > 1 else (lst[0] if lst else "")

def inst_list(s):
    out = []
    for part in [p.strip() for p in s.split(",") if p.strip()]:
        p = part.lower()
        m = re.match(r"^(\d)\s+(.+)$", p)
        n, name = (m.group(1), m.group(2)) if m else (None, p)
        if name.endswith(" solo"): name = name[:-5]
        cands = [name, re.sub(r"s$", "", name), re.sub(r"es$", "", name), re.sub(r"x$", "", name)]
        hit = None
        for en, sg, pl in INST:
            if en in cands or en + "s" in cands:
                hit = (sg, pl); break
        if not hit: out.append(part); continue
        out.append(f"{NUMW.get(n, n)} {hit[1]}" if n else hit[0])
    return out

def inst_es(s):
    return join_es(inst_list(s))

PLACE = [(r"\bVenice\b", "Venecia"), (r"\bFlorence\b", "Florencia"), (r"\bRome\b", "Roma"), (r"\bMilan\b", "Milán"),
         (r"\bPrague\b", "Praga"), (r"\bNaples\b", "Nápoles"), (r"\bLondon\b", "Londres"), (r"\bHamburg\b", "Hamburgo"),
         (r"\bHanover\b", "Hannover"), (r"\bItaly\b", "Italia"), (r"\bEngland\b", "Inglaterra"), (r"Westminster Abbey", "abadía de Westminster"),
         (r"\bc\. ", "h. "), (r"\bbefore\b", "antes de"), (r"\bafter\b", "después de"), (r" or ", " o "), (r" and ", " y "),
         (r"Ludlow Castle", "castillo de Ludlow"), (r"\bMantua\b", "Mantua")]

COMMON = [
    (r" and (RV \d)", r" y \1"), (r"Lost pasticcio, possibly with some music by Vivaldi", "pasticcio perdido, quizá con algo de música de Vivaldi"),
    (r"^Lost pasticcio", "pasticcio perdido"),
    (r"\bNo\. ", "n.º "), (r"\bno\. ", "n.º "), (r"Le quattro stagioni", "Las cuatro estaciones"),
    (r"Inauthentic\. Withdrawn and moved to (Anh\. \d+)", r"no auténtica, pasó al apéndice (\1)"),
    (r"Inauthentic; withdrawn and moved to (Anh\. \d+)", r"no auténtica, pasó al apéndice (\1)"),
    (r"Inauthentic; moved to (Anh\. \d+)", r"no auténtica, pasó al apéndice (\1)"),
    (r"[Ww]ithdrawn and moved to (Anh\. \d+)", r"pasó al apéndice (\1)"), (r"moved to the Anhang as (Anh\. \d+)", r"pasó al apéndice (\1)"),
    (r"^Inauthentic \(possibly by (.+)\)$", r"no auténtica, quizá de \1"), (r"\(inauthentic\)", "(no auténtica)"),
    (r"Inauthentic\. Composed by ", "No auténtica, de "), (r"Inauthentic\. Introdutione by ", "No auténtica, Introduzione de "),
    (r"^Inauthentic$", "no auténtica"), (r"composed by ", "de "), (r"By (Nicolas|Johann|Reinhard|Maurice|Antonio|Giovanni)", r"de \1"),
    (r"Arrangement of (RV \d+) by ", r"arreglo de \1 hecho por "), (r"arrangement of a sonata by ", "arreglo de una sonata de "),
    (r"Closely related to", "muy cercano a"), (r"closely related to", "muy cercano a"), (r"1st movement related to", "primer movimiento relacionado con"),
    (r"Final movement related to", "último movimiento relacionado con"), (r"[Rr]elated to (\d) arias from the opera", r"relacionado con \1 arias de la ópera"),
    (r"[Rr]elated to the sinfonia (?:for|from) the opera", "relacionado con la sinfonía de la ópera"),
    (r"[Rr]elated to the serenata", "relacionado con la serenata"), (r"[Rr]elated to the Water Music", "relacionado con la Música acuática"),
    (r"[Rr]elated to", "relacionado con"),
    (r"Different (\d)(?:st|nd|rd) movement from", lambda m: {"1": "primer", "2": "segundo", "3": "tercer"}[m.group(1)] + " movimiento distinto del de"),
    (r"third movement only", "solo el tercer movimiento"), (r"^Fragment$", "fragmento"), (r"Fragment;", "fragmento;"), (r"^Fragment", "fragmento"),
    (r"\bIncomplete\b", "incompleta"), (r"\bincomplete\b", "incompleta"), (r"\bLost\b", "perdida"), (r"\blost\b", "perdida"),
    (r"Dresden concerto", "concierto de Dresde"), (r"Amsterdam concerto", "concierto de Ámsterdam"), (r"Brno concerto", "concierto de Brno"),
    (r"Dedicated to Pisendel", "dedicado a Pisendel"), (r"dedicated to Pisendel", "dedicado a Pisendel"),
    (r"Dedicated to the Marquis of Morzin", "dedicado al marqués de Morzin"), (r"Dedicated to the Prince Elector of Saxony", "dedicado al príncipe elector de Sajonia"),
    (r"^Per ", "para "), (r"; per ", "; para "), (r"\(Bach (BWV \d+)\)", r"(transcrito por Bach, \1)"), (r"^Lost \(Bach", "perdida (transcrito por Bach,"),
    (r"Also for recorder", "también para flauta dulce"), (r"also for recorder", "también para flauta dulce"),
    (r"Scordatura violin", "violín con scordatura"), (r"Con violino senza cantin, with scordatura", "con violino senza cantin, con scordatura"),
    (r"Also listed as a concerto by Ryom", "Ryom también la cataloga como concierto"), (r"Also listed as a sinfonia by Ryom", "Ryom también lo cataloga como sinfonía"),
    (r"Also listed as a concerto; in the Breitkopf catalog under Johann Georg Roellig", "también catalogada como concierto; el catálogo Breitkopf la da a Johann Georg Roellig"),
    (r"Formerly (Anh\. \d+), now authenticated", r"antes \1, hoy autentificado"), (r"Formerly (RV \d+)", r"antes \1"),
    (r"Composed in 1740, discovered in 1990 in Schwerin", "de 1740, hallado en 1990 en Schwerin"),
    (r"Former number for the national concertos, now RV 821 to 826; perdida", "número antiguo de los conciertos de las naciones, hoy RV 821 a 826; perdidos"),
    (r"Attributed to Joseph Meck", "atribuido a Joseph Meck"), (r"By Johann Adolph Hasse", "de Johann Adolph Hasse"),
    (r"Anonymous version of", "versión anónima de"), (r"Original version of", "versión original de"),
    (r"Oboe version of (RV \d+)", r"versión para oboe de \1"), (r"Rediscovered in 2022", "redescubierta en 2022"),
    (r"Probably an inauthentic pastiche", "probablemente un pastiche no auténtico"),
    (r"Manchester Sonata", "Sonata de Mánchester"), (r"^Doubtful$", "dudosa"), (r"^Disputed$", "discutida"), (r"^Disputed;", "discutida;"),
    (r"Largo and Andante arranged from", "Largo y Andante arreglados de"), (r"Psalm (\d+)", r"salmo \1"),
    (r"Now (Anh\. \S+)", r"hoy \1"), (r"Manuscript in damaged condition", "manuscrito dañado"),
    (r"New text on an aria from", "texto nuevo sobre un aria de"), (r"Introduction to (?:the|a) ", "introducción a "),
    (r"; only libretto remains", "; solo queda el libreto"), (r"Lost pasticcio, possibly with some music by Vivaldi", "pasticcio perdido, quizá con algo de música de Vivaldi"),
    (r"Lost pasticcio", "pasticcio perdido"), (r"^Pasticcio; act (\d) only by Vivaldi", r"pasticcio; solo el acto \1 es de Vivaldi"),
    (r"^Pasticcio; only act (\d) by Vivaldi", r"pasticcio; solo el acto \1 es de Vivaldi"), (r"Pasticcio arranged by Vivaldi", "pasticcio arreglado por Vivaldi"),
    (r"^Pasticcio$", "pasticcio"), (r"1 aria preserved", "se conserva un aria"), (r"Partly survives; reworked in", "se conserva en parte; reelaborada en"),
    (r"Reworked as", "reelaborada como"), (r"; mentioned in Vivaldi's autograph thematic catalog", "; citada en el catálogo temático autógrafo de Vivaldi"), (r"Reworking of", "reelaboración de"), (r"reworking of", "reelaboración de"),
    (r"arias drawn from", "arias tomadas de"), (r"Seven arias rediscovered in Regensburg", "siete arias redescubiertas en Ratisbona"),
    (r"Lost; moved", "perdida; pasó"), (r"Egloga pescatoria", "égloga pescatoria"), (r"Serenata a quattro voci", "serenata a cuatro voces"),
    (r"Serenata a 3 voci", "serenata a tres voces"),
]

# ---------------------------------------------------------------- VIVALDI
def load_vivaldi():
    rows = []
    for f in sorted(glob.glob(os.path.join(SRC, "*.txt"))):
        for line in open(f, encoding="utf-8"):
            p = line.rstrip("\n").split("|")
            if len(p) < 4: continue
            rows.append(p)
    out = []
    NICK = {"269": "La primavera", "315": "L'estate", "293": "L'autunno", "297": "L'inverno", "253": "La tempesta di mare",
            "433": "La tempesta di mare", "98": "La tempesta di mare", "570": "La tempesta di mare", "180": "Il piacere", "362": "La caccia",
            "428": "Il gardellino", "90": "Il gardellino", "439": "La notte", "104": "La notte", "501": "La notte", "270": "Il riposo",
            "271": "L'amoroso", "234": "L'inquietudine", "199": "Il sospetto", "208": "Grosso Mogul", "335": "Il cucù", "335a": "Il rosignuolo",
            "579": "Concerto funebre", "151": "Alla rustica", "129": "Madrigalesco", "95": "La pastorella", "572": "Il Proteo, o il mondo al rovescio",
            "544": "Il Proteo, o sia il mondo al rovescio", "277": "Il favorito", "256": "Il ritiro", "294": "Il ritiro", "363": "Il cornetto da posta",
            "366": "Il Carbonelli", "763": "L'ottavina", "309": "Il mare tempestoso", "431a": "Il Gran Mogol", "164": "Concerto di Parigi",
            "163": "Conca", "821": "La Francia", "822": "L'Inghilterra", "823": "L'Olanda", "824": "La Germania", "825": "La Spania",
            "826": "L'Italia", "169": "Al Santo Sepolcro", "130": "Al Santo Sepolcro", "63": "La follia", "802": "Improvvisata",
            "558": "Con molti istromenti", "552": "Per eco in lontano", "581": "Per la Santissima Assunzione di Maria Vergine",
            "582": "Per la Santissima Assunzione di Maria Vergine", "212": "Per la solennità della Santa Lingua di Sant'Antonio",
            "286": "Per la solennità di San Lorenzo", "556": "Per la solennità di San Lorenzo", "171": "Per Sua Maestà Cesarea Cattolica",
            "153": "Originale", "577": "Per l'orchestra di Dresda", "595": "Di Praga", "81": "Di Lund", "798": "Bergamo"}
    SKEY = {"589": "D major", "588": "D major", "621": "F minor", "608": "G minor", "610": "G minor", "611": "G minor",
            "626": "C minor", "601": "G major", "594": "D major", "595": "D major"}
    NOTE_OV = {
        "690": "serenata a tres voces para dos sopranos y tenor, con dos oboes, dos trompas, violín solista y cuerdas",
        "693": "serenata a tres voces para bajo, soprano y contralto, con flautas, oboes y cuerdas",
        "687": "serenata de bodas para Luis XV, para soprano, contralto y cuerdas",
        "601": "salmo 112, para voz, flauta, dos oboes y cuerdas",
        "626": "motete para voz solista y cuerdas",
        "54": "Il pastor fido, no auténtica: de Nicolas Chédeville", "55": "Il pastor fido, no auténtica: de Nicolas Chédeville",
        "56": "Il pastor fido, no auténtica: de Nicolas Chédeville", "57": "Il pastor fido, no auténtica: de Nicolas Chédeville",
        "58": "Il pastor fido, no auténtica: de Nicolas Chédeville", "59": "Il pastor fido, no auténtica: de Nicolas Chédeville",
        "801": "del Signore Hendel", "558": "con molti istromenti", "552": "con violino principale con altro per eco in lontano",
        "335": "relacionado con RV 518", "212": "", "750": "número antiguo de los conciertos de las naciones, hoy RV 821 a 826; perdidos",
    }
    for p in rows:
        rv, c = p[0], p[1]
        r = {"id": rv, "c": c, "T": "", "K": "", "F": "", "y": "", "N": ""}
        if c in ("C", "S", "O", "N", "T"):
            instr, key, note = p[2], p[3], p[4]
            r["K"] = key_es(key)
            sol = [x.strip() for x in instr.split(",")]
            has_str = "strings" in [s.lower() for s in sol] or "double string orchestra" in instr.lower()
            solo = [s for s in sol if s.lower() != "strings"]
            r["inst"] = instr
            if c == "C":
                if not solo: t = "Concierto para cuerdas"
                else: t = "Concierto para " + inst_es(", ".join(solo))
                dso = "double string orchestra" in instr.lower()
                sl = inst_list(", ".join(x for x in solo if x.lower() != "double string orchestra"))
                tail = ["doble orquesta de cuerdas" if dso else ("cuerdas" if has_str else ""), "continuo"]
                if sl:
                    lab = join_es(sl) + (" solistas" if len(sl) > 1 or re.match(r"(dos|tres|cuatro) ", sl[0]) else " solista")
                    r["F"] = join_es([lab] + tail)
                else:
                    r["F"] = join_es(tail)
            elif c == "S":
                t = "Sinfonía para cuerdas" if not solo or solo == ["Unknown"] else ("Sinfonía para " + inst_es(", ".join(solo)) + (" y cuerdas" if has_str else ""))
                if solo == ["Unknown"]: t, r["F"] = "Sinfonía", "plantilla desconocida"
                elif instr == "2 violins, viola, double bass": r["F"] = "dos violines, viola, contrabajo y continuo"
                else: r["F"] = "cuerdas y continuo"
            elif c == "O":
                t, r["F"] = "Pieza para órgano", "órgano solo"
            elif c == "N":
                lbl = "musette u otro instrumento (zanfona, flauta dulce, flauta, oboe o violín)" if instr.startswith("Musette") else inst_es(instr)
                t = "Sonata para " + lbl
                r["F"] = join_es((["musette u otro instrumento (zanfona, flauta dulce, flauta, oboe o violín)"] if instr.startswith("Musette") else inst_list(instr)) + ["continuo"])
            else:
                t = "Sonata en trío para " + inst_es(instr)
                r["F"] = join_es(inst_list(instr) + ["continuo"])
            if key: t += " en " + key_es(key)
            if rv in NICK: t += f" «{NICK[rv]}»"
            r["T"] = t
            r["N"] = note
        elif c == "OP":
            r["T"], r["F"], r["y"], r["N"] = p[2], "ópera · libreto de " + p[3].replace(" and ", " y "), tr(p[4], PLACE), p[5]
        elif c in ("SA", "MO", "OR"):
            r["T"], r["N"] = p[2], p[3]
            r["F"] = {"SA": "música sacra", "MO": "motete", "OR": "oratorio"}[c]
            r["K"] = key_es(SKEY.get(rv, ""))
        elif c == "CA":
            r["T"] = p[2]
            r["F"] = "cantata para " + join_es(inst_list(p[3]) + ["continuo"])
        elif c == "SE":
            r["T"], r["N"], r["F"] = p[2], p[3], "serenata"
        if rv in NICK and c in ("C", "S", "N", "T"):
            # no repetir el sobrenombre en la nota
            for nk in (NICK[rv], NICK[rv].replace("Il Proteo, o sia", "Il Proteo o sia"), "Sinfonia " + NICK[rv].lower(), "Sonata " + NICK[rv].lower()):
                r["N"] = re.sub(r"(?i)^(?:per )?" + re.escape(re.sub(r"^Per ", "", nk)) + r"(?:[,.;:]\s*|\s+(?=\()|\s*$)", "", r["N"]).strip()
        if rv in NOTE_OV: r["N"] = NOTE_OV[rv]
        else: r["N"] = tr(r["N"], COMMON)
        r["N"] = re.sub(r"\.\s*$", "", r["N"]).strip(" ,;.")
        if r["N"][:1].isupper() and not re.match(r"^(Op\.|La |L'|Il |Le |RV|Ryom|No |Anh|Largo)", r["N"]): r["N"] = r["N"][0].lower() + r["N"][1:]
        out.append(r)
    return out

def viv_cat(r):
    c = r["c"]
    if c in ("OP",): return "operas"
    if c in ("SA", "MO", "OR"): return "sacra"
    if c in ("CA", "SE"): return "cantatas"
    if c in ("N", "T", "O"): return "sonatas"
    if c == "S": return "cuerdas"
    i = r["inst"]
    if i == "Strings": return "cuerdas"
    if i in ("Violin, strings", "Violin in tromba marina, strings"):
        return "violin-1" if rvnum(r["id"]) <= 280 else "violin-2"
    solo = [s.strip() for s in i.split(",") if s.strip().lower() != "strings"]
    WIND = ("Bassoon", "Oboe", "Flute", "Flautino", "Recorder", "2 oboes", "2 flutes", "2 trumpets", "2 horns", "2 clarinets, 2 oboes")
    OTH = ("Cello", "2 cellos", "Viola d'amore", "Mandolin", "2 mandolins", "Harpsichord")
    if "strings" in i.lower() and len(solo) == 1 and solo[0] in WIND: return "vientos"
    if i == "2 clarinets, 2 oboes, strings": return "vientos"
    if "strings" in i.lower() and len(solo) == 1 and solo[0] in OTH: return "otros-solistas"
    return "varios"

def rvnum(s):
    m = re.match(r"(?:Anh )?(\d+)", s)
    return int(m.group(1)) if m else 9999

V_CATS = [
    ("violin-1", "Conciertos para violín I (RV 170 a 280)", "Violín I", "Los conciertos para violín solista y cuerdas, de do mayor a mi menor según el orden del catálogo, con La primavera y las demás estaciones salvo El verano y El invierno, que están en la segunda página."),
    ("violin-2", "Conciertos para violín II (RV 281 a 391 y adiciones)", "Violín II", "El resto de los conciertos para violín, de fa mayor a si menor, con El verano, El invierno y los conciertos hallados o renumerados después."),
    ("cuerdas", "Conciertos para cuerdas y sinfonías", "Cuerdas y sinfonías", "Los conciertos sin solista (concerti ripieni) y las sinfonías para orquesta de cuerdas."),
    ("vientos", "Conciertos para instrumentos de viento", "Vientos", "Fagot, oboe, flauta, flauta dulce, flautín, trompetas, trompas y clarinetes como solistas."),
    ("otros-solistas", "Conciertos para violonchelo, viola d'amore, mandolina y clave", "Chelo y otros solistas", "Los conciertos para otros solistas de cuerda y teclado."),
    ("varios", "Conciertos para varios solistas y de cámara", "Varios solistas", "Conciertos dobles y para cuatro violines, los de doble orquesta, los de muchos instrumentos y los conciertos de cámara sin orquesta."),
    ("sonatas", "Sonatas y sonatas en trío", "Sonatas", "Sonatas para violín, violonchelo, flauta, oboe y flauta dulce con continuo, y sonatas en trío."),
    ("operas", "Óperas", "Óperas", "Las óperas de Vivaldi según la lista de Wikipedia, en orden de estreno. Muchas se han perdido."),
    ("sacra", "Música sacra, motetes y oratorios", "Música sacra", "Misas y Gloria, salmos, himnos y antífonas, los motetes para voz solista y los oratorios."),
    ("cantatas", "Cantatas y serenatas", "Cantatas y serenatas", "Cantatas de cámara para soprano o contralto y las serenatas, obras vocales de ocasión."),
]

def viv_sub(r, cat):
    if cat in ("violin-1", "violin-2"):
        if rvnum(r["id"]) >= 700: return "Fragmentos, conciertos perdidos y adiciones"
        return r["K"][:1].upper() + r["K"][1:] if r["K"] else "Sin tonalidad"
    if cat == "cuerdas": return "Sinfonías" if r["c"] == "S" else "Conciertos para cuerdas"
    if cat in ("vientos", "otros-solistas", "varios"):
        return "Para " + inst_es(", ".join(s for s in [x.strip() for x in r["inst"].split(",")] if s.lower() != "strings"))
    if cat == "sonatas":
        return {"N": "Sonatas con continuo", "T": "Sonatas en trío", "O": "Órgano"}[r["c"]]
    if cat == "sacra": return {"SA": "Misas, salmos, himnos y antífonas", "MO": "Motetes e introducciones", "OR": "Oratorios"}[r["c"]]
    if cat == "cantatas": return {"CA": "Cantatas de cámara", "SE": "Serenatas"}[r["c"]]
    return ""

# ---------------------------------------------------------------- HÄNDEL
H_TT = [
    (r"^Organ concerto\b", "Concierto para órgano"), (r"^Harp concerto, later organ", "Concierto para arpa, luego para órgano"),
    (r"^Oboe concerto\b", "Concierto para oboe"), (r"^Sonata a 5 for violin", "Sonata a 5 para violín"), (r"^Adagio for two organs", "Adagio para dos órganos"),
    (r"^Concerto a due cori", "Concerto a due cori"), (r"^Concerto \(version of the Fireworks overture\)", "Concierto (versión de la obertura de los Fuegos artificiales)"),
    (r"^Concerto \(Alexander's Feast\)", "Concerto grosso «Alexander's Feast»"), (r"^Concerto$", "Concierto"),
    (r"^Water Music, suite variant (\d)", r"Música acuática, variante de suite \1"), (r"^Water Music, suite no\. (\d)", r"Música acuática (Water Music), suite n.º \1"),
    (r"^Music for the Royal Fireworks", "Música para los reales fuegos de artificio (Music for the Royal Fireworks)"),
    (r"^Overture \(Fitzwilliam\)", "Obertura «Fitzwilliam»"), (r"^Overture to (.+), arranged$", r"Obertura de \1, arreglo"),
    (r"^Overture$", "Obertura"), (r"^Sinfonia$", "Sinfonía"), (r"^Suite for two harpsichords", "Suite para dos claves"),
    (r"^Adagio and Allegro for violin", "Adagio y Allegro para violín"), (r"^Adagio and Allegro", "Adagio y Allegro"),
    (r"^Allegro for violin", "Allegro para violín"), (r"^Andante for (recorder|violin)", lambda m: "Andante para " + ("flauta dulce" if m.group(1) == "recorder" else "violín")),
    (r"^Allegro for clock organ", "Allegro para órgano de reloj"), (r"^Sonata for clock organ", "Sonata para órgano de reloj"),
    (r"^Eleven pieces for clock organ", "Once piezas para órgano de reloj"), (r"^Seven pieces for clock organ", "Siete piezas para órgano de reloj"),
    (r"^Chorus and Minuet", "Coro y minueto"), (r"^March for winds", "Marcha para vientos"), (r"^Marche lentement for winds", "Marche lentement para vientos"),
    (r"^March for fife", "Marcha para pífano"), (r"^March in Judas Maccabaeus", "Marcha en Judas Maccabaeus"), (r"^March$", "Marcha"),
    (r"^Minuet$", "Minueto"), (r"^62 minuets", "62 minuetos"), (r"^37 minuets arranged from opera arias", "37 minuetos arreglados de arias de ópera"),
    (r"^Hornpipe aria", "Aria hornpipe"), (r"^Air and two doubles", "Aire con dos dobles"), (r"^Air and minuet", "Aire y minueto"),
    (r"^Air lentement", "Aire lentement"), (r"^Air \((\w+)\)", r"Aire (\1)"), (r"^Air$", "Aire"), (r"^Aria$", "Aria"),
    (r"^Chorale Jesu, meine Freude", "Coral «Jesu, meine Freude»"), (r"^Chaconne with 49 variations", "Chacona con 49 variaciones"),
    (r"^Chaconne$", "Chacona"), (r"Chaconne", "Chacona"), (r"^Lesson$", "Lección"), (r"^Gigue$", "Giga"), (r"^Toccata$", "Tocata"),
    (r"^Fugue no\. (\d) \(Six Fugues or Voluntarys\)", r"Fuga n.º \1 (Six Fugues or Voluntarys)"), (r"^Fugue$", "Fuga"),
    (r"\(fragment\)", "(fragmento)"), (r"Prelude and Chacona", "Preludio y chacona"), (r"\(March\)", "(marcha)"), (r"\(Fugue\)", "(fuga)"), (r"^Gavotte$", "Gavota"),
    (r"^Prelude and ", "Preludio y "), (r"^Prelude", "Preludio"), (r"^Fantaisie pour le clavecin", "Fantaisie pour le clavecin"),
    (r"^Impertinence \(Bourrée\)", "Impertinence (bourrée)"), (r"^Arrangement of the organ concerto (HWV \d+)", r"Arreglo del concierto para órgano \1"),
    (r"^Aria (.+) from (.+), arranged$", r"Aria «\1» de \2, arreglo"),
    (r"^Trio sonata \(Dresden\)", "Sonata en trío «de Dresde»"), (r"^Trio sonata", "Sonata en trío"),
    (r"^Violin sonata", "Sonata para violín"), (r"^Flute sonata \(Halle (\d)\)", r"Sonata para flauta «de Halle» n.º \1"), (r"^Flute sonata", "Sonata para flauta"),
    (r"^Recorder sonata", "Sonata para flauta dulce"), (r"^Oboe sonata", "Sonata para oboe"), (r"^Viola da gamba sonata", "Sonata para viola da gamba"),
    (r"^Sonata \(Fitzwilliam\), instrument unspecified", "Sonata «Fitzwilliam», instrumento sin especificar"),
    (r"^Sonata \(Fantasia\) pour le clavecin", "Sonata (Fantasia) pour le clavecin"),
    (r"^Concerto grosso", "Concerto grosso"), (r"^Organ concerto \(fragment\)", "Concierto para órgano (fragmento)"),
    (r"^First draft of the Peace Anthem", "Primer borrador del Peace Anthem"), (r"\bno\. ", "n.º "),
    (r"Suite de pièces vol\. (\d) n\.º (\d)", r"Suite de pièces, vol. \1 n.º \2"),
    (r"^Oratorio \(benefit pasticcio\)", "Oratorio (pasticcio para su beneficio)"),
    (r"^Water Music chamber suite", "Suite de cámara de la Música acuática"), (r"^Sans y penser \(second version\)", "Sans y penser (segunda versión)"),
    (r"\(first version\)", "(primera versión)"), (r"Chandos Anthem (\d+)", r"Chandos Anthem n.º \1"), (r"Coronation Anthem (\d)", r"himno de coronación n.º \1"),
]
H_ALT = {"56": "Messiah (El Mesías)", "54": "Israel in Egypt (Israel en Egipto)", "63": "Judas Maccabaeus (Judas Macabeo)",
         "67": "Solomon (Salomón)", "17": "Giulio Cesare (Julio César)", "40": "Serse (Jerjes)"}
H_NOTE = [
    (r"Singspiel", "Singspiel"), (r"Music lost", "música perdida"), (r"Only libretto, suite and 1 aria preserved", "solo se conservan el libreto, una suite y un aria"),
    (r"Suite, 1 chorus and 1 aria preserved", "se conservan una suite, un coro y un aria"), (r"Revised 1734 with the prologue Terpsicore", "revisada en 1734 con el prólogo Terpsicore"),
    (r"^5 acts$", "en cinco actos"), (r"Music reused in Amadigi", "su música pasó a Amadigi"), (r"Only act 3 by Handel", "solo el acto 3 es de Händel"),
    (r"Unfinished draft; only part of act 1", "borrador sin terminar, solo parte del acto 1"), (r"Unfinished; only the first scenes", "sin terminar, solo las primeras escenas"),
    (r"Reconstruction of the first draft of Sosarme", "reconstrucción del primer borrador de Sosarme"),
    (r"Pasticcio, music entirely by Handel", "pasticcio, con música toda de Händel"), (r"Pasticcio arranged by Handel", "pasticcio arreglado por Händel"),
    (r"Pasticcio by Handel on music by Leonardo Vinci", "pasticcio de Händel sobre música de Leonardo Vinci"),
    (r"Incidental music for Ben Jonson's play; arrangement from Rodrigo by an anonymous composer", "música de escena para la obra de Ben Jonson, arreglo anónimo de música de Rodrigo"),
    (r"Three songs and a trio for Milton's masque", "tres canciones y un trío para la mascarada de Milton"),
    (r"Masque for an unproduced play by Tobias Smollett", "mascarada para una obra de Tobias Smollett que no se estrenó"),
    (r"Song for Congreve's The Way of the World", "canción para The Way of the World de Congreve"), (r"Originally a masque", "al principio, una mascarada"),
    (r"Opera catalogued as an oratorio", "ópera catalogada como oratorio"), (r"No autograph, authenticity uncertain", "sin autógrafo, autoría incierta"),
    (r"Insertion in Cecilia, volgi un sguardo for Alexander's Feast", "añadido a Cecilia, volgi un sguardo para Alexander's Feast"),
    (r"Played between the two parts of Alexander's Feast", "se tocaba entre las dos partes de Alexander's Feast"),
    (r"No autograph; no source attributed to Handel", "sin autógrafo; ninguna fuente la atribuye a Händel"), (r"^No autograph$", "sin autógrafo"),
    (r"Partly lost", "perdida en parte"), (r"^Fragment$", "fragmento"), (r"Probably discarded from Alexander's Feast", "probablemente descartada de Alexander's Feast"),
    (r"Version of Dimmi, o mio cor", "versión de Dimmi, o mio cor"), (r"Italian version of Horace, Beatus ille", "versión italiana del Beatus ille de Horacio"),
    (r"Spurious, by Reinhard Keiser", "espuria, de Reinhard Keiser"), (r"Ideas used in Messiah", "ideas que pasaron a Messiah"), (r"Idea used in Messiah", "una idea que pasó a Messiah"),
    (r"Authenticity uncertain; probably by Johann Adolph Hasse", "autoría incierta, probablemente de Johann Adolph Hasse"), (r"Authenticity uncertain", "autoría incierta"),
    (r"Nine German Arias, text by Brockes", "Nueve arias alemanas, texto de Brockes"), (r"Hymn, text by Charles Wesley", "himno, texto de Charles Wesley"),
    (r"Song on the victory at Culloden", "canción por la victoria de Culloden"), (r"Song for the Gentlemen Volunteers of the City of London", "canción para los voluntarios de la City de Londres"),
    (r"^Music lost$", "música perdida"), (r"Spurious; by Giovanni Battista Ferrandini", "espuria, de Giovanni Battista Ferrandini"),
    (r"Motet for the feast of St Anthony of Padua", "motete para la fiesta de san Antonio de Padua"), (r"Psalm (\d+); earliest dated autograph", r"salmo \1, su autógrafo fechado más antiguo"),
    (r"Psalm (\d+); earliest surviving autograph", r"salmo \1, su autógrafo más antiguo conservado"), (r"Psalm (\d+)", r"salmo \1"),
    (r"^Antiphon$", "antífona"), (r"Motet for Pentecost", "motete para Pentecostés"), (r"^Motet$", "motete"),
    (r"Misattributed; by Antonio Lotti, copied by Handel", "mal atribuida: es de Antonio Lotti, copiada por Händel"), (r"Probably a vocal study", "probablemente un estudio vocal"),
    (r"Jubilate, salmo 100", "Jubilate, salmo 100"), (r"Organ and continuo only", "solo órgano y continuo"), (r"Spurious; by Maurice Greene", "espuria, de Maurice Greene"),
    (r"Coronation of George II", "coronación de Jorge II"), (r"Wedding of Princess Anne", "boda de la princesa Ana"), (r"Wedding of Frederick, Prince of Wales", "boda de Federico, príncipe de Gales"),
    (r"Peace of Aix-la-Chapelle", "paz de Aquisgrán"), (r"^Incomplete$", "incompleto"), (r"Pasticcio arranged by Handel", "pasticcio arreglado por Händel"),
    (r"Arranged from the Concerto a due cori HWV 334", "arreglado del Concerto a due cori HWV 334"), (r"Arranged from Op\. 6 no\. (\d+)", r"arreglado del Op. 6 n.º \1"),
    (r"Handel's last orchestral work", "su última obra orquestal"), (r"Assembled after Handel's death by J\. C\. Smith", "reunido tras su muerte por J. C. Smith"),
    (r"Fragmentary outline", "esbozo fragmentario"), (r"No autograph", "sin autógrafo"), (r"Arranged, perhaps by Walsh", "arreglo, quizá de Walsh"),
    (r"Related to the Water Music", "relacionado con la Música acuática"), (r"Almost certainly spurious", "casi seguro espuria"),
    (r"Composed for Vauxhall Gardens", "para los jardines de Vauxhall"), (r"One of Handel's earliest surviving works", "de sus obras más antiguas conservadas"),
    (r"Published as an oboe sonata", "publicada como sonata para oboe"), (r"Transcription of HWV 364a", "transcripción de HWV 364a"),
    (r"Probably spurious", "probablemente espuria"), (r"Handel's last chamber work", "su última obra de cámara"), (r"Now considered authentic", "hoy se considera auténtica"),
    (r"Six marches, instruments unspecified", "seis marchas, sin instrumentos indicados"), (r"Variant of Op\. 2 no\. 1", "variante del Op. 2 n.º 1"),
    (r"Handel's earliest datable composition", "su obra fechable más antigua"), (r"Unlikely to be Handel's work", "poco probable que sea de Händel"),
    (r"Improvised at St Giles", "improvisada en St Giles"), (r"Includes The Harmonious Blacksmith", "incluye The Harmonious Blacksmith (El herrero armonioso)"),
    (r"Ends with a passacaglia", "termina con una passacaglia"), (r"Its air is the theme of Brahms's Handel Variations", "su aria es el tema de las Variaciones Händel de Brahms"),
    (r"^(\d+) variations$", r"\1 variaciones"), (r"Its sarabande was used in the film Barry Lyndon", "su zarabanda suena en la película Barry Lyndon"),
    (r"Includes a chaconne", "incluye una chacona"), (r"Only one part survives", "solo se conserva una parte"), (r"For Princess Louisa", "para la princesa Luisa"),
    (r"Allemande and courante only", "solo allemande y courante"), (r"Version of an air from the Water Music", "versión de un aire de la Música acuática"),
    (r"Based on the first chorus of Acis and Galatea", "basado en el primer coro de Acis and Galatea"), (r"Authorship uncertain", "autoría incierta"),
    (r"Tunes for Clay's musical clock", "melodías para el reloj musical de Clay"), (r"Includes A Voluntary for a Flight of Angels", "incluye A Voluntary for a Flight of Angels"),
    (r"Probably authentic", "probablemente auténtica"),
    (r"Aria reworked from Ottone, possibly by Handel himself", "aria reelaborada de Ottone, quizá por el propio Händel"),
    (r"Reworked final aria of the Spanish cantata HWV 140", "reelaboración del aria final de la cantata española HWV 140"),
    (r"Song based on Acis and Galatea", "canción basada en Acis and Galatea"),
    (r"Latin cantata for soprano, identified in 2001; manuscript not in Handel's hand", "cantata latina para soprano, identificada en 2001; el manuscrito no es de su mano"),
    (r"Italian aria for soprano", "aria italiana para soprano"), (r"Italian aria for alto", "aria italiana para contralto"),
    (r"Wind version of the march from Judas Maccabaeus", "versión para vientos de la marcha de Judas Maccabaeus"),
    (r"Wind version of the Dead March from Samson", "versión para vientos de la marcha fúnebre de Samson"),
    (r"Reworked aria from Almira", "aria reelaborada de Almira"), (r"Pasticcio with music by Handel", "pasticcio con música de Händel"),
    (r"Bilingual pasticcio", "pasticcio bilingüe"), (r"Oratorio pasticcio, compiled after Handel's death", "oratorio pasticcio, reunido tras su muerte"),
    (r"Oratorio pasticcio", "oratorio pasticcio"), (r"Short aria in gavotte style", "aria breve en estilo de gavota"),
    (r"Arranged by Lampugnani from Alessandro", "arreglo de Lampugnani sobre Alessandro"), (r"Version of HWV 155", "versión de HWV 155"),
    (r"Oratorio compiled by J\. C\. Smith from Handel's music", "oratorio reunido por J. C. Smith con música de Händel"),
]
H_CATS = [
    ("operas", "Óperas y pasticcios", "Óperas", "Las 42 óperas, de Almira (Hamburgo, 1705) a Deidamia (Londres, 1741), con los borradores y los pasticcios que Händel armó."),
    ("oratorios", "Oratorios, odas y música de escena", "Oratorios y odas", "Los oratorios italianos e ingleses, de La resurrezione a Jephtha, las odas y mascaradas, y la música de escena."),
    ("cantatas", "Cantatas italianas", "Cantatas", "Las cantatas de cámara, casi todas escritas en Italia entre 1706 y 1710, con sus versiones posteriores."),
    ("duos-arias", "Dúos, tríos, arias y canciones", "Dúos, arias y canciones", "Dúos y tríos italianos, las Nueve arias alemanas, arias sueltas, himnos y canciones inglesas."),
    ("sacra", "Música sacra: latín, anthems y Te Deum", "Música sacra", "Las cantatas de iglesia alemanas perdidas, las sacras italianas, la música en latín de Roma (con el Dixit Dominus), los Chandos Anthems, los himnos de coronación y los Te Deum."),
    ("conciertos", "Conciertos y música orquestal", "Conciertos y orquesta", "Los conciertos para órgano y oboe, los Concerti grossi Op. 3 y Op. 6, los Concerti a due cori, la Música acuática y los Fuegos artificiales."),
    ("camara", "Música de cámara", "Cámara", "Sonatas para un instrumento con continuo, sonatas en trío Op. 2 y Op. 5 y piezas para conjunto de vientos."),
    ("teclado", "Música para teclado", "Teclado", "Las suites de 1720 y 1733 (con El herrero armonioso), chaconas, preludios, fugas y piezas para órgano de reloj."),
    ("sin-numero", "Obras sin número HWV", "Sin número HWV", "Obras halladas o atribuidas que no figuran en el catálogo HWV, según la lista de Wikipedia."),
]
H_CATMAP = {"OP": "operas", "PA": "operas", "IN": "oratorios", "ORA": "oratorios", "ODE": "oratorios", "CA": "cantatas",
            "DU": "duos-arias", "TR": "duos-arias", "GA": "duos-arias", "HY": "duos-arias", "AR": "duos-arias", "SO": "duos-arias",
            "GC": "sacra", "IS": "sacra", "LA": "sacra", "AN": "sacra", "TE": "sacra", "CO": "conciertos", "CG": "conciertos", "OR": "conciertos",
            "SS": "camara", "TS": "camara", "WI": "camara", "KB": "teclado", "SN": "sin-numero"}
H_SUB = {"OP": "Óperas", "PA": "Pasticcios arreglados por Händel", "IN": "Música de escena", "ORA": "Oratorios", "ODE": "Odas, mascaradas y serenatas",
         "CA": "", "DU": "Dúos italianos", "TR": "Tríos italianos", "GA": "Nueve arias alemanas", "HY": "Himnos", "AR": "Arias italianas",
         "SO": "Canciones inglesas", "GC": "Cantatas de iglesia alemanas (perdidas)", "IS": "Cantatas sacras italianas", "LA": "Música sacra en latín",
         "AN": "Anthems", "TE": "Te Deum y Jubilate", "CO": "Conciertos para órgano, oboe y violín", "CG": "Concerti grossi y concerti a due cori",
         "OR": "Música orquestal", "SS": "Sonatas para un instrumento", "TS": "Sonatas en trío", "WI": "Para conjunto de vientos", "KB": "", "SN": ""}
H_F = {"OP": "ópera", "PA": "pasticcio", "IN": "música de escena", "ORA": "oratorio", "ODE": "oda o mascarada", "CA": "cantata", "DU": "dúo",
       "TR": "trío", "GA": "aria alemana para soprano", "HY": "himno", "AR": "aria", "SO": "canción", "GC": "cantata de iglesia", "IS": "cantata sacra",
       "LA": "", "AN": "anthem", "TE": "", "CO": "", "CG": "", "OR": "", "SS": "", "TS": "", "WI": "conjunto de vientos", "KB": "teclado", "SN": ""}

def hwvnum(s):
    m = re.match(r"(?:A|s/n )?(\d+)", s)
    return (1 if s.startswith(("A", "s/n")) else 0, int(m.group(1)) if m else 9999, s)

def load_handel():
    out = []
    for f in sorted(glob.glob(os.path.join(SRC, "*.txt"))):
        for line in open(f, encoding="utf-8"):
            p = line.rstrip("\n").split("|")
            if len(p) != 6: continue
            hid, c, t, k, y, n = p
            if c in ("CO", "CG", "OR", "SS", "TS", "WI", "KB", "AN", "TE", "SN"): t = tr(t, H_TT)
            t = H_ALT.get(hid, t)
            r = {"id": hid, "c": c, "T": t, "K": key_es(k), "F": H_F[c], "y": tr(y, PLACE), "N": tr(n, H_NOTE)}
            if r["N"][:1].isupper() and not re.match(r"^(Nueve|Op\.|The |Messiah|Jubilate|Cecilia|Singspiel|Il |La |Rodrigo)", r["N"]): r["N"] = r["N"][0].lower() + r["N"][1:]
            out.append(r)
    return out

# ---------------------------------------------------------------- SCARLATTI
def knum(s):
    m = re.match(r"(\d+)", s)
    return int(m.group(1))

S_CATS = [
    ("k001-030", "Sonatas K 1 a 30: los Essercizi per gravicembalo", "K 1–30", "Las treinta sonatas que Scarlatti publicó en Londres en 1738 con el título Essercizi per gravicembalo, las únicas que imprimió él mismo. La K 30 es la llamada Fuga del gato."),
    ("k031-150", "Sonatas K 31 a 150", "K 31–150", "Sonatas que circularon en copias y ediciones tempranas, varias en varios movimientos, con minuetos y piezas lentas."),
    ("k151-300", "Sonatas K 151 a 300", "K 151–300", "Muchas sonatas forman parejas en la misma tonalidad, y Kirkpatrick propuso tocarlas así, de dos en dos."),
    ("k301-450", "Sonatas K 301 a 450", "K 301–450", "Más parejas de sonatas, con los cruces de manos, las notas repetidas y los ecos de guitarra española de todo su estilo."),
    ("k451-555", "Sonatas K 451 a 555", "K 451–555", "Las últimas sonatas del catálogo, copiadas en sus años finales en Madrid."),
]
def load_scarlatti():
    out = []
    for line in open(os.path.join(SRC, "scarlatti-k.txt"), encoding="utf-8"):
        p = line.rstrip("\n").split("|")
        if len(p) != 5: continue
        k, l, pp, key, tempo = p
        K = "re menor / re mayor" if k == "459" else key_es(key)
        t = "Sonata en " + K
        if k == "30": t += " «Fuga del gato»"
        y = " · ".join(x for x in ((f"L {l}" if l else ""), (f"P {pp}" if pp else "")) if x)
        n = knum(k)
        cat = "k001-030" if n <= 30 else "k031-150" if n <= 150 else "k151-300" if n <= 300 else "k301-450" if n <= 450 else "k451-555"
        lo = 1 if n <= 30 else ((n - 1) // 50) * 50 + 1
        sub = "" if n <= 30 else f"K {max(lo, {'k031-150': 31, 'k151-300': 151, 'k301-450': 301, 'k451-555': 451}[cat])} a {min(lo + 49, {'k031-150': 150, 'k151-300': 300, 'k301-450': 450, 'k451-555': 555}[cat])}"
        out.append({"id": k, "c": "S", "T": t, "K": K, "F": tempo, "y": y, "N": "", "cat": cat, "sub": sub})
    return out

# ---------------------------------------------------------------- común
if WHO == "scarlatti":
    rows = load_scarlatti()
    CATS, PFX, NAME, FULLNAME, QWHO, OWN = S_CATS, "K", "Scarlatti", "Domenico Scarlatti", "Scarlatti", "domenico-scarlatti"
    SRC_NOTE = ("Catálogo de Ralph Kirkpatrick (K, 1953), con las concordancias de Alessandro Longo (L, 1906; S indica su suplemento) y de Giorgio Pestelli (P, 1967), "
                "tomado de la lista de sonatas para teclado de Domenico Scarlatti de la Wikipedia en inglés (diciembre de 2026). El tempo es la indicación de la fuente; un guion significa que no la trae.")
    SEARCH = ("Catálogo completo de las 555 sonatas para teclado de Domenico Scarlatti (K) en español, con su tonalidad, su tempo, los números de Longo y Pestelli "
              "y enlaces para escuchar cada sonata en YouTube, Spotify y YouTube Music.")
    INTRO = ("Las 555 sonatas para teclado de Scarlatti, número por número según el catálogo de Ralph Kirkpatrick (K). Cada sonata trae su tonalidad, su tempo "
             "y sus números en los catálogos antiguos de Longo (L) y Pestelli (P), por si una grabación usa esos números. Toca cualquier sonata para buscarla en "
             "YouTube, Spotify o YouTube Music. Si buscas por dónde empezar, la <a href=\"../domenico-scarlatti.html\">lista de escucha de Scarlatti</a> trae sus sonatas esenciales en orden.")
    numkey = lambda r: (knum(r["id"]), r["id"])
elif WHO == "vivaldi":
    rows = load_vivaldi()
    for r in rows: r["cat"] = viv_cat(r); r["sub"] = viv_sub(r, r["cat"])
    CATS, PFX, NAME, FULLNAME, QWHO, OWN = V_CATS, "RV", "Vivaldi", "Antonio Vivaldi", "Vivaldi", "antonio-vivaldi"
    ORDER_SUB = None
    SRC_NOTE = ("Catálogo según el índice de Peter Ryom (RV), tomado de la lista de composiciones de Antonio Vivaldi de la Wikipedia en inglés (diciembre de 2026). "
                "Esa lista no recoge cada número del catálogo, así que puede faltar alguna obra menor.")
    SEARCH = ("Catálogo de las obras de Antonio Vivaldi (RV) en español, con más de 850 entradas: conciertos para violín, viento y varios solistas, sinfonías, sonatas, "
              "óperas, música sacra y cantatas, cada una con tonalidad, plantilla y enlaces para escucharla en YouTube, Spotify y YouTube Music.")
    INTRO = ("Todo el catálogo de Vivaldi, número por número, agrupado por géneros. El catálogo de Peter Ryom (RV) ordena los conciertos por instrumento solista y tonalidad, "
             "y así van aquí. Cada obra trae su tonalidad y su plantilla, y las obras dudosas, perdidas o de otros autores van en gris. Toca cualquier obra para buscarla en "
             "YouTube, Spotify o YouTube Music. Si buscas por dónde empezar, la <a href=\"../antonio-vivaldi.html\">lista de escucha de Vivaldi</a> trae sus obras esenciales en orden.")
    numkey = lambda r: (rvnum(r["id"]) if not r["id"].startswith("Anh") else 9000 + rvnum(r["id"]), r["id"])
else:
    rows = load_handel()
    for r in rows: r["cat"] = H_CATMAP[r["c"]]; r["sub"] = H_SUB[r["c"]]
    CATS, PFX, NAME, FULLNAME, QWHO, OWN = H_CATS, "HWV", "Händel", "Georg Friedrich Händel", "Handel", "georg-friedrich-handel"
    SRC_NOTE = ("Catálogo según el Händel-Werke-Verzeichnis (HWV) de Bernd Baselt, tomado de la lista de composiciones de Händel de la Wikipedia en inglés (diciembre de 2026). "
                "Los números con A son obras del apéndice y las obras sin número HWV van al final.")
    SEARCH = ("Catálogo completo de las obras de Georg Friedrich Händel (HWV) en español, con más de 650 entradas: óperas, oratorios como Messiah, cantatas, anthems, "
              "conciertos, Música acuática, sonatas y teclado, cada una con enlaces para escucharla en YouTube, Spotify y YouTube Music.")
    INTRO = ("Todo el catálogo de Händel, número por número, agrupado como en el índice HWV. Cada obra trae su tonalidad cuando se conoce, para qué es y cuándo y dónde la escribió, "
             "y las obras dudosas, perdidas o de otros autores van en gris. Toca cualquier obra para buscarla en YouTube, Spotify o YouTube Music. Si buscas por dónde empezar, "
             "la <a href=\"../georg-friedrich-handel.html\">lista de escucha de Händel</a> trae sus obras esenciales en orden.")
    numkey = lambda r: hwvnum(r["id"])

DUB = re.compile(r"no auténtica|espuri|dudos|discutid|incierta|mal atribuida|poco probable|atribuido a|\bde (?:Nicolas|Johann|Reinhard|Maurice|Giovanni|Andrea|Domenico|Johann)|quizá de")
LOST = re.compile(r"perdid|fragmento|solo queda el libreto|esbozo")
for r in rows:
    r["dub"] = bool(DUB.search(r["N"])) and "versión anónima" not in r["N"]
    r["lost"] = bool(LOST.search(r["N"])) and "en parte" not in r["N"] and "se conserva" not in r["N"]

def label(r):
    i = r["id"]
    if i.startswith("s/n"): return "sin HWV"
    return f"{PFX} {i}"


CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "estilo.css"), encoding="utf-8").read()
JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "obra.js"), encoding="utf-8").read().replace("__WHO__", QWHO)
FOOT = (f"<footer>{E(SRC_NOTE)} Las obras dudosas o de otros autores van en gris y pueden ocultarse. "
        "Toca una obra (▶) para buscarla en YouTube, Spotify o YouTube Music. Las obras perdidas no tienen grabación.</footer>")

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
    k = f'<span class="k">{E(r["K"])}</span>' if r["K"] and r["K"] not in r["T"] else ""
    note = f'<span class="n">{E(r["N"])}</span>' if r["N"] else ""
    fy = " · ".join(x for x in (r["F"], r["y"]) if x)
    f = f'<span class="f">{E(fy)}</span>' if fy else ""
    return f'<li{cls}><b>{E(label(r))}</b><span class="t">{E(r["T"])}</span>{k}{note}{f}</li>'

cat_rows = []
for slug, title, short, desc in CATS:
    rs = [r for r in rows if r["cat"] == slug]
    subs = []
    for r in rs:
        if r["sub"] not in subs: subs.append(r["sub"])
    if WHO == "vivaldi" and slug in ("violin-1", "violin-2"):
        rs.sort(key=lambda r: (1 if rvnum(r["id"]) >= 700 else 0, numkey(r)))
    elif WHO == "vivaldi" and slug == "operas":
        pass  # orden de estreno, como en los datos
    else:
        rs.sort(key=lambda r: (subs.index(r["sub"]), numkey(r)) if slug != "operas" else (subs.index(r["sub"]),))
    cat_rows.append((slug, title, short, desc, rs))
assert sum(len(c[4]) for c in cat_rows) == len(rows), (sum(len(c[4]) for c in cat_rows), len(rows))

def toc(cur):
    return '<ul class="toc">' + "".join(f'<li><a href="{s}.html"{" class=on" if s == cur else ""}>{E(sh)}</a></li>' for s, t, sh, _, _ in cat_rows) + "</ul>"

for slug, title, short, desc, rs in cat_rows:
    secs, cur, items = [], None, []
    for r in rs:
        if r["sub"] != cur:
            if items: secs.append((cur, items))
            cur, items = r["sub"], []
        items.append(r)
    if items: secs.append((cur, items))
    ndub = sum(1 for r in rs if r["dub"] or r["lost"])
    body = (f'<p class="crumb"><a href="index.html">← Obra completa de {NAME}</a> · <a href="../{OWN}.html">Lista de escucha de {NAME}</a></p>'
            f'<h1>{E(title)}</h1><p class="meta">{len(rs)} entradas del catálogo {PFX} · {ndub} dudosas, de otros autores o perdidas</p>'
            f'<p class="intro">{E(desc)}</p>{toc(slug)}'
            '<div class="bar"><input id="f" type="search" placeholder="Filtrar por título, número o tonalidad…" aria-label="Filtrar">'
            '<label><input id="d" type="checkbox" checked> Mostrar dudosas y perdidas</label></div>')
    for h, items in secs:
        body += "<section>" + (f"<h2>{E(h)}</h2>" if h else "") + '<ul class="c">' + "".join(li(r) for r in items) + "</ul></section>"
    open(os.path.join(OUT, slug + ".html"), "w", encoding="utf-8").write(page(f"{NAME}, {title} · Obra completa", body))

cards = "".join(f'<a class="card" href="{s}.html"><b>{E(t)}</b><span>{len(rs)} entradas</span></a>' for s, t, _, _, rs in cat_rows)
body = (f'<p class="crumb"><a href="../index.html">← El barroco por compositor</a> · <a href="../{OWN}.html">Lista de escucha de {NAME}</a></p>'
        f'<h1>{FULLNAME}: obra completa</h1>'
        f'<p class="meta">{len(rows)} entradas del catálogo {PFX}</p>'
        f'<p class="intro">{INTRO}</p>'
        f'<div class="bar"><input id="g" type="search" placeholder="Buscar en todo el catálogo: título, {PFX} o tonalidad…" aria-label="Buscar en todo el catálogo"></div>'
        '<ul class="c" id="res"></ul>'
        f'<h2>Por categorías</h2><div class="grid">{cards}</div>')
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(page(f"{NAME}: obra completa (catálogo {PFX})", body))
catalog = [[label(r), r["T"], r["K"], s, 1 if (r["dub"] or r["lost"]) else 0, sh] for s, t, sh, _, rs in cat_rows for r in rs]
json.dump(catalog, open(os.path.join(OUT, "catalogo.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)))
