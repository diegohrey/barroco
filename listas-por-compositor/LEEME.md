# Listas del barroco por compositor

Abre `index.html` en el navegador. Hay una lista de escucha para cada uno de los 232 compositores y compositoras del mapa del barroco, con 1.286 obras en orden de escucha, su número de catálogo cuando hay uno fiable y una línea sobre por qué escuchar cada una.

- 20 compositores tienen página propia (Bach, Vivaldi, Händel, Monteverdi, Corelli, Purcell, Telemann, Rameau, Couperin, Lully, Charpentier, los dos Scarlatti, Buxtehude, Schütz, Biber, Pergolesi, Zelenka, Marais y Barbara Strozzi).
- El resto está en páginas por escuela, partidas para que ninguna pase de 40 KB.
- Al tocar una obra aparecen enlaces para buscarla en YouTube, Spotify o YouTube Music. Los enlaces se crean al tocar y no se carga ningún reproductor, así que las páginas siguen livianas.

`bach-obra-completa/` tiene el catálogo BWV completo de Bach (1.511 entradas, de BWV 1 a 1179 y el apéndice) en 15 páginas por categoría, con un buscador que carga `catalogo.json` solo al escribir. La página de Bach enlaza a él.

`_datos/` tiene los datos y los generadores: `python3 -I _datos/gen_compositores.py _datos .` y `python3 -I _datos/gen_bach.py _datos/bach-bwv.txt bach-obra-completa` vuelven a crear las páginas.
