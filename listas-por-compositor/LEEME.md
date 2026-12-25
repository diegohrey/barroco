# Listas del barroco por compositor

Abre `index.html` en el navegador. Hay una lista de escucha para cada uno de los 232 compositores y compositoras del mapa del barroco, con 1.286 obras en orden de escucha, su número de catálogo cuando hay uno fiable y una línea sobre por qué escuchar cada una.

- 20 compositores tienen página propia (Bach, Vivaldi, Händel, Monteverdi, Corelli, Purcell, Telemann, Rameau, Couperin, Lully, Charpentier, los dos Scarlatti, Buxtehude, Schütz, Biber, Pergolesi, Zelenka, Marais y Barbara Strozzi).
- El resto está en páginas por escuela, partidas para que ninguna pase de 40 KB.
- Al tocar una obra aparecen enlaces para buscarla en YouTube, Spotify o YouTube Music. Los enlaces se crean al tocar y no se carga ningún reproductor, así que las páginas siguen livianas.

`bach-obra-completa/` tiene el catálogo BWV completo de Bach (1.511 entradas, de BWV 1 a 1179 y el apéndice) en 15 páginas por categoría, con un buscador que carga `catalogo.json` solo al escribir. La página de Bach enlaza a él.

`vivaldi-obra-completa/` (catálogo RV, 860 entradas en 10 páginas) y `handel-obra-completa/` (catálogo HWV, 662 entradas en 9 páginas) siguen el mismo modelo, con datos tomados de las listas de composiciones de la Wikipedia en inglés. Sus páginas de compositor enlazan a ellos. `scarlatti-obra-completa/` trae las 555 sonatas de Domenico Scarlatti (catálogo K, con los números de Longo y Pestelli) en 5 páginas.

Los otros 16 compositores con página propia también tienen su obra completa, con el mismo modelo (páginas por género que se parten solas para no pasar de 40 KB, buscador y obras dudosas o perdidas en gris): Corelli (`corelli-obra-completa/`), Purcell (catálogo Z), Monteverdi (SV), Schütz (SWV), Buxtehude (BuxWV), Biber (C.), Telemann (TWV), Zelenka (ZWV), Pergolesi, Alessandro Scarlatti (`ascarlatti-obra-completa/`), Barbara Strozzi, Lully (LWV), Charpentier (H), Couperin, Marais y Rameau (RCT). El pie de cada página dice de dónde salen los datos y si la lista de la fuente está incompleta (el caso más grande: las cantatas de Alessandro Scarlatti).

Sus datos están en `_datos/obra-<compositor>/` (`meta.json` y `obras.txt`, formato en `_datos/obra-generica/FORMATO.md`) y se generan con `python3 -I _datos/gen_generico.py _datos/obra-<compositor> .`.

`_datos/` tiene los datos y los generadores: `python3 -I _datos/gen_compositores.py _datos .` y `python3 -I _datos/gen_bach.py _datos/bach-bwv.txt bach-obra-completa` vuelven a crear las páginas. Para Vivaldi y Händel: `python3 -I _datos/gen_obra.py vivaldi _datos/vivaldi-rv vivaldi-obra-completa` `python3 -I _datos/gen_obra.py handel _datos/handel-hwv handel-obra-completa` y `python3 -I _datos/gen_obra.py scarlatti _datos/scarlatti-k scarlatti-obra-completa`.
