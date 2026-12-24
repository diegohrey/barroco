# Listas del barroco por compositor

Abre `index.html` en el navegador. Hay una lista de escucha para cada uno de los 232 compositores y compositoras del mapa del barroco, con 1.286 obras en orden de escucha, su número de catálogo cuando hay uno fiable y una línea sobre por qué escuchar cada una.

- 20 compositores tienen página propia (Bach, Vivaldi, Händel, Monteverdi, Corelli, Purcell, Telemann, Rameau, Couperin, Lully, Charpentier, los dos Scarlatti, Buxtehude, Schütz, Biber, Pergolesi, Zelenka, Marais y Barbara Strozzi).
- El resto está en páginas por escuela, partidas para que ninguna pase de 40 KB.
- Al tocar una obra aparecen enlaces para buscarla en YouTube, Spotify o YouTube Music. Los enlaces se crean al tocar y no se carga ningún reproductor, así que las páginas siguen livianas.

`_datos/` tiene los datos en JSON y el generador: `python3 -I _datos/gen_compositores.py _datos .` vuelve a crear las páginas.
