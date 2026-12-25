# Formato de datos para "obra completa" (generador gen_generico.py)

Una carpeta por compositor: `_datos/obra-<slug>/` con dos archivos UTF-8.

## meta.json
{
 "slug": "claudio-monteverdi",            # nombre de su página: claudio-monteverdi.html
 "carpeta": "monteverdi-obra-completa",  # carpeta de salida
 "nombre": "Monteverdi",                 # nombre corto
 "nombre_completo": "Claudio Monteverdi",
 "busqueda": "Monteverdi",               # palabra que se antepone en la búsqueda de YouTube/Spotify
 "prefijo": "SV",                        # sigla del catálogo; "" si no hay catálogo numerado
 "sin_numero": "sin SV",                 # cómo mostrar las obras sin número
 "catalogo": "Stattkus-Verzeichnis (SV)",# nombre del catálogo en español
 "fuente": "Una frase: de dónde salen los datos (sitio, página, fecha de consulta: diciembre de 2026).",
 "fuente_url": "https://...",
 "incompleto": "Una frase si la lista de la fuente no cubre todo el catálogo; si no, cadena vacía.",
 "intro": "Dos o tres frases en español para la portada: qué hay y cómo está ordenado.",
 "categorias": [ {"id": "madrigales", "titulo": "Madrigales", "corto": "Madrigales", "desc": "Una frase."} ]
}
(los comentarios con # no van en el JSON real)

## obras.txt
Una obra por línea, 8 campos separados por |  (ningún campo puede llevar |):
NUM|CAT|SUB|TITULO|TONALIDAD|FECHA|NOTA|ESTADO
- NUM: número de catálogo sin la sigla (ej. "1", "51:A1", "230/3", "H 12" NO: solo "12"). "s/n" si no tiene número.
- CAT: id de una categoría de meta.json.
- SUB: subtítulo de sección en español dentro de la categoría (puede quedar vacío).
- TITULO: título original (italiano, latín, alemán, francés, inglés) tal como lo da la fuente; los títulos genéricos se traducen ("Sonata en re mayor", "Concierto para dos violines").
- TONALIDAD: en español: "re mayor", "si bemol menor", "fa sostenido menor"; vacío si no se sabe.
- FECHA: año o rango tal como la fuente ("1610", "c. 1680", "1729–31"); vacío si no hay.
- NOTA: breve, en español: plantilla (instrumentos/voces), libretista, colección a la que pertenece, etc.
- ESTADO: vacío = auténtica; D = dudosa, espuria o de otro autor; P = perdida o fragmentaria.
El orden de las líneas es el orden en que se mostrarán (orden del catálogo dentro de cada categoría).
