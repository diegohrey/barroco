# barroco
Mapas mentales y listas de reproducción de música barroca, en español

## Mapas mentales

La carpeta `mapas-mentales/` tiene un mapa mental en HTML por escuela barroca, más uno de compositoras y uno de ideas de listas de reproducción. Abre `mapas-mentales/index.html` en el navegador para ver todos. Cada archivo funciona solo. Al tocar una obra aparecen enlaces para buscarla en YouTube, Spotify o YouTube Music; no se carga ningún reproductor, así que las páginas siguen livianas.

## Línea de tiempo

`linea-de-tiempo/index.html` muestra en una sola línea a todos los compositores que tienen lista de escucha, cada uno con sus fechas, su escuela (por color) y un enlace a su página en `listas-por-compositor/`. Se puede buscar, filtrar por escuela, ver solo a los 20 con obra completa o solo a las compositoras, y elegir un año para ver quién vivía entonces. La página se genera con `linea-de-tiempo/generador/gen.py` a partir de `compositores.json`, que `extraer.py` saca del índice de compositores.
