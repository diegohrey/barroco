# Datos de las listas por forma e instrumento.
# Cada obra: (compositor, título, catálogo, año, por qué, [búsqueda opcional])

FORMAS = []
INSTRUMENTOS = []

def L(grupo, slug, titulo, sub, intro, secciones):
    (FORMAS if grupo == "f" else INSTRUMENTOS).append(
        dict(slug=slug, titulo=titulo, sub=sub, intro=intro, secciones=secciones))

# ======================= FORMAS =======================

L("f", "concerto-grosso", "Concerto grosso", "Un grupo pequeño contra la orquesta",
  "El concerto grosso enfrenta un grupo de solistas (el concertino, casi siempre dos violines y chelo) con el conjunto completo (el ripieno). Nació en Roma y Bolonia hacia 1680 y llegó a su cima con Händel en Londres. La lista va en orden cronológico.",
  [("Los orígenes", "", [
    ("Alessandro Stradella", "Sonata di viole en re mayor", "", "c. 1675", "Uno de los primeros ejemplos de concertino frente a concerto grosso."),
    ("Georg Muffat", "Armonico tributo", "", "1682", "Muffat oyó a Corelli en Roma y llevó el modelo al norte de los Alpes."),
    ("Arcangelo Corelli", "Concerto grosso en re mayor op. 6 n.º 1", "op. 6 n.º 1", "pub. 1714", "La colección que fijó el género; tocada en Roma décadas antes de imprimirse."),
    ("Arcangelo Corelli", "Concerto grosso en re mayor op. 6 n.º 4", "op. 6 n.º 4", "pub. 1714", "Brillante y luminoso, buen ejemplo del contraste solo y tutti."),
    ("Arcangelo Corelli", "Concerto grosso en sol menor op. 6 n.º 8 «Fatto per la notte di Natale»", "op. 6 n.º 8", "pub. 1714", "El concierto de Navidad, con su pastoral final."),
  ]),
   ("Italia en la madurez", "", [
    ("Giuseppe Torelli", "Concerto grosso op. 8 n.º 6 «In forma di pastorale per il Santissimo Natale»", "op. 8 n.º 6", "1709", "Torelli unió el concerto grosso con la forma rápida-lenta-rápida."),
    ("Antonio Vivaldi", "L'estro armonico, concierto en re menor op. 3 n.º 11", "RV 565", "1711", "Dos violines y chelo; Bach lo transcribió para órgano."),
    ("Antonio Vivaldi", "L'estro armonico, concierto en la menor op. 3 n.º 8", "RV 522", "1711", "Energía rítmica que sedujo a toda Europa."),
    ("Francesco Manfredini", "Concerto grosso op. 3 n.º 12 «Pastorale per il Santissimo Natale»", "op. 3 n.º 12", "1718", "Otra pastoral navideña, muy querida en Bolonia."),
    ("Pietro Locatelli", "Concerto grosso en fa menor op. 1 n.º 8", "op. 1 n.º 8", "1721", "Discípulo de Corelli; cierra también con una pastoral."),
  ]),
   ("Del norte y de Londres", "", [
    ("Johann Sebastian Bach", "Concierto de Brandeburgo n.º 2 en fa mayor", "BWV 1047", "c. 1720", "Cuatro solistas, trompeta aguda incluida, contra las cuerdas."),
    ("Johann Sebastian Bach", "Concierto de Brandeburgo n.º 5 en re mayor", "BWV 1050", "c. 1720", "El clave pasa de acompañar a ser protagonista."),
    ("Francesco Geminiani", "Concerto grosso en re menor «La Follia» (según Corelli op. 5 n.º 12)", "", "1726", "Geminiani convirtió la sonata de Corelli en concierto para orquesta."),
    ("Francesco Geminiani", "Concerti grossi op. 3", "op. 3", "1732", "Escritura más rica en las voces interiores."),
    ("Georg Friedrich Händel", "Concerti grossi op. 3", "HWV 312–317", "1734", "Concierto con vientos, muy usado en sus funciones de oratorio."),
    ("Georg Friedrich Händel", "Concerto grosso «Alexander's Feast» en do mayor", "HWV 318", "1736", "Escrito para intercalar en su oda de Santa Cecilia."),
    ("Georg Friedrich Händel", "Concerto grosso op. 6 n.º 5 en re mayor", "HWV 323", "1739", "Una de las doce joyas de la colección op. 6."),
    ("Georg Friedrich Händel", "Concerto grosso op. 6 n.º 12 en si menor", "HWV 330", "1739", "Cierra la serie con gravedad y una fuga final."),
    ("Charles Avison", "Concerti grossi según sonatas de Domenico Scarlatti", "", "1744", "Un inglés que orquestó sonatas para clave."),
  ])])

L("f", "concierto-solista", "Concierto solista", "Un instrumento al frente",
  "El concierto para un solista y orquesta, en tres movimientos rápido-lento-rápido, lo afianzaron Torelli y Vivaldi en Venecia y Bolonia. De allí pasó a Bach, Telemann y Händel, que lo escribieron para casi todos los instrumentos.",
  [("Violín y viola", "", [
    ("Giuseppe Torelli", "Conciertos para violín op. 8 n.º 7–12", "op. 8", "1709", "Entre los primeros conciertos para violín solista."),
    ("Antonio Vivaldi", "Concierto para violín en la menor op. 3 n.º 6", "RV 356", "1711", "El concierto con que empiezan casi todos los estudiantes."),
    ("Antonio Vivaldi", "Las cuatro estaciones", "RV 269, 315, 293, 297", "pub. 1725", "Música descriptiva con sonetos: pájaros, tormentas y hielo.", "Vivaldi Le quattro stagioni"),
    ("Pietro Locatelli", "L'arte del violino op. 3, concierto n.º 12 «Il laberinto armonico»", "op. 3 n.º 12", "1733", "Virtuosismo extremo en sus caprichos."),
    ("Johann Sebastian Bach", "Concierto para violín en la menor", "BWV 1041", "c. 1730", "Modelo vivaldiano con contrapunto de Bach."),
    ("Johann Sebastian Bach", "Concierto para violín en mi mayor", "BWV 1042", "c. 1730", "Luminoso, con un adagio de gran hondura."),
    ("Johann Sebastian Bach", "Concierto para dos violines en re menor", "BWV 1043", "c. 1730", "Dos solistas que se imitan; su largo es famoso."),
    ("Jean-Marie Leclair", "Conciertos para violín op. 7", "op. 7", "1737", "El violín francés con técnica italiana."),
    ("Georg Philipp Telemann", "Concierto para viola en sol mayor", "TWV 51:G9", "c. 1720", "Considerado el primer concierto para viola."),
  ]),
   ("Vientos", "", [
    ("Alessandro Marcello", "Concierto para oboe en re menor", "", "c. 1717", "Bach lo transcribió para clave (BWV 974)."),
    ("Tomaso Albinoni", "Concierto para oboe en re menor op. 9 n.º 2", "op. 9 n.º 2", "1722", "Uno de los conciertos para oboe más grabados."),
    ("Antonio Vivaldi", "Concierto para flauta «Il gardellino» op. 10 n.º 3", "RV 428", "c. 1728", "La flauta imita al jilguero."),
    ("Antonio Vivaldi", "Concierto para flautín en do mayor", "RV 443", "c. 1730", "Agilidad en el registro más agudo."),
    ("Antonio Vivaldi", "Concierto para fagot en mi menor", "RV 484", "", "Vivaldi escribió más de 35 conciertos para fagot."),
    ("Antonio Vivaldi", "Concierto para dos trompetas en do mayor", "RV 537", "", "Diálogo festivo entre las dos trompetas."),
    ("Georg Philipp Telemann", "Concierto para trompeta en re mayor", "TWV 51:D7", "", "Breve y de canto noble."),
    ("Georg Philipp Telemann", "Concierto para oboe en fa menor", "TWV 51:f1", "", "Telemann tocaba el oboe y se nota."),
    ("Georg Philipp Telemann", "Concierto para flauta de pico y viola da gamba en la menor", "TWV 52:a1", "", "Mezcla de timbres poco común y muy bella."),
    ("Georg Friedrich Händel", "Concierto para oboe en sol menor", "HWV 287", "", "Obra temprana de corte italiano."),
    ("Johann Joachim Quantz", "Conciertos para flauta para Federico el Grande", "QV 5", "1740–1770", "Escribió unos 300 para su alumno real."),
  ]),
   ("Cuerda pulsada y chelo", "", [
    ("Antonio Vivaldi", "Concierto para laúd en re mayor", "RV 93", "c. 1730", "Hoy suele tocarse en guitarra."),
    ("Antonio Vivaldi", "Concierto para mandolina en do mayor", "RV 425", "", "Delicado y punteado."),
    ("Antonio Vivaldi", "Concierto para chelo en si menor", "RV 424", "", "Entre sus 27 conciertos para chelo."),
    ("Antonio Vivaldi", "Concierto para dos chelos en sol menor", "RV 531", "", "Único concierto suyo para dos chelos."),
  ]),
   ("Teclado", "", [
    ("Johann Sebastian Bach", "Concierto para clave en re menor", "BWV 1052", "c. 1738", "Uno de los primeros grandes conciertos para teclado."),
    ("Johann Sebastian Bach", "Concierto para clave en fa menor", "BWV 1056", "c. 1738", "Su largo es una de las melodías más conocidas de Bach."),
    ("Johann Sebastian Bach", "Concierto para cuatro claves en la menor (según Vivaldi RV 580)", "BWV 1065", "c. 1730", "Bach reescribe a Vivaldi para cuatro teclados."),
    ("Georg Friedrich Händel", "Conciertos para órgano op. 4", "HWV 289–294", "1738", "Händel los tocaba en los entreactos de sus oratorios."),
    ("Georg Friedrich Händel", "Concierto para arpa (u órgano) en si bemol op. 4 n.º 6", "HWV 294", "1736", "Escrito para arpa, lírico y transparente."),
  ])])

L("f", "suite-obertura", "Suite, obertura y danza", "Música para bailar y para la corte",
  "La suite encadena danzas (allemande, courante, sarabande, giga, minuet, bourrée, gavota). En Francia, Lully le antepuso la obertura con su ritmo punteado y su fuga, y ese modelo de «obertura francesa» se copió en toda Europa.",
  [("Danzas de principios de siglo", "", [
    ("Michael Praetorius", "Terpsichore", "", "1612", "Más de 300 danzas francesas recogidas en Alemania."),
    ("Johann Hermann Schein", "Banchetto musicale", "", "1617", "Suites de danzas ligadas por un mismo tema."),
  ]),
   ("La corte de Versalles", "", [
    ("Jean-Baptiste Lully", "Le Bourgeois gentilhomme: Marche pour la cérémonie des Turcs", "LWV 43", "1670", "Comedia-ballet con Molière; la marcha turca es famosa."),
    ("Georg Muffat", "Florilegium primum", "", "1695", "Suites a la francesa con prólogo sobre cómo tocarlas."),
    ("Johann Caspar Ferdinand Fischer", "Le journal du printemps", "", "1695", "Suites de estilo lulliano para la corte de Baden."),
    ("Marin Marais", "Suites de Alcione", "", "1706", "Incluye la célebre tempestad de la ópera."),
    ("Jean-Joseph Mouret", "Suites de symphonies: Rondeau", "", "1729", "El rondó de fanfarria que hoy suena en bodas.", "Mouret Rondeau Suite de symphonies"),
    ("Jean-Philippe Rameau", "Suite de Les Indes galantes", "", "1735", "Danzas exóticas, incluida la de los salvajes."),
    ("Jean-Philippe Rameau", "Suite de Les Boréades", "", "1763", "La última ópera de Rameau, de orquesta brillante."),
  ]),
   ("Inglaterra", "", [
    ("Henry Purcell", "Abdelazer: Rondeau", "Z 570", "1695", "El tema que usó Britten en su guía de orquesta."),
    ("Henry Purcell", "Suite de The Fairy-Queen", "Z 629", "1692", "Música de escena para una versión de Shakespeare."),
    ("Georg Friedrich Händel", "Música acuática", "HWV 348–350", "1717", "Para un paseo real por el Támesis.", "Handel Water Music"),
    ("Georg Friedrich Händel", "Música para los reales fuegos de artificio", "HWV 351", "1749", "Escrita para vientos en masa al aire libre.", "Handel Music for the Royal Fireworks"),
  ]),
   ("Alemania", "", [
    ("Johann Sebastian Bach", "Suite orquestal n.º 1 en do mayor", "BWV 1066", "", "Obertura francesa con oboes y fagot."),
    ("Johann Sebastian Bach", "Suite orquestal n.º 2 en si menor", "BWV 1067", "", "Termina con la Badinerie de la flauta."),
    ("Johann Sebastian Bach", "Suite orquestal n.º 3 en re mayor", "BWV 1068", "", "Contiene el Aria conocido como «Aria en la cuerda de sol»."),
    ("Johann Sebastian Bach", "Suite orquestal n.º 4 en re mayor", "BWV 1069", "", "Tres trompetas y timbales de fiesta."),
    ("Georg Philipp Telemann", "Hamburger Ebb' und Fluth (Música acuática)", "TWV 55:C3", "1723", "Dioses del mar y mareas de Hamburgo."),
    ("Georg Philipp Telemann", "Burlesque de Quixotte", "TWV 55:G10", "", "Don Quijote, Rocinante y los molinos en música."),
    ("Georg Philipp Telemann", "Tafelmusik", "", "1733", "Música de banquete en tres producciones."),
  ])])

L("f", "sonata", "Sonata", "De iglesia, de cámara, en trío y a solo",
  "La sonata barroca se toca, no se canta. La «da chiesa» alterna movimientos lentos y rápidos; la «da camera» es una suite de danzas. La forma más común es la sonata en trío: dos voces agudas y bajo continuo.",
  [("Los pioneros venecianos", "", [
    ("Biagio Marini", "Affetti musicali op. 1: «La Foscarina»", "op. 1", "1617", "Una de las primeras sonatas con trémolo escrito."),
    ("Dario Castello", "Sonate concertate in stil moderno, libro II", "", "1629", "Contrastes bruscos y virtuosismo temprano."),
    ("Giovanni Battista Fontana", "Sonate a 1, 2, 3", "", "pub. 1641", "Sonatas para violín publicadas tras su muerte."),
  ]),
   ("Corelli y su escuela", "", [
    ("Arcangelo Corelli", "Sonatas en trío da chiesa op. 1", "op. 1", "1681", "El modelo de sonata de iglesia."),
    ("Arcangelo Corelli", "Sonatas en trío da camera op. 2", "op. 2", "1685", "Danzas estilizadas para salón."),
    ("Arcangelo Corelli", "Sonatas para violín op. 5", "op. 5", "1700", "El libro de violín más reeditado del siglo."),
    ("Antonio Vivaldi", "Sonata en trío en re menor «La follia» op. 1 n.º 12", "RV 63", "1705", "Variaciones sobre la folía en su primera colección."),
    ("Jean-Marie Leclair", "Sonata para violín en do menor op. 5 n.º 6 «Le Tombeau»", "op. 5 n.º 6", "1734", "Elegía en forma de sonata."),
  ]),
   ("Inglaterra, Alemania y Francia", "", [
    ("Henry Purcell", "Sonatas de tres partes", "Z 790–801", "1683", "Purcell dijo imitar a «los más famosos maestros italianos»."),
    ("Henry Purcell", "Sonata en fa mayor «Golden Sonata»", "Z 810", "pub. 1697", "La más famosa de sus Ten Sonatas in Four Parts."),
    ("Dieterich Buxtehude", "Sonatas op. 1", "BuxWV 252–258", "1694", "Violín, viola da gamba y clave en estilo fantástico."),
    ("Heinrich Ignaz Franz Biber", "Sonatae tam aris quam aulis servientes", "", "1676", "Para el altar y para la corte, con trompetas."),
    ("François Couperin", "Les Nations", "", "1726", "Sonatas a la italiana con suites a la francesa."),
    ("François Couperin", "Le Parnasse ou l'Apothéose de Corelli", "", "1724", "Homenaje programático a Corelli."),
    ("Georg Philipp Telemann", "Cuartetos de París", "TWV 43", "1730 y 1738", "Flauta, violín, gamba y continuo; triunfaron en París."),
  ]),
   ("Bach y Händel", "", [
    ("Johann Sebastian Bach", "Sonatas para violín y clave", "BWV 1014–1019", "", "El clave deja de acompañar y dialoga en igualdad."),
    ("Johann Sebastian Bach", "Sonatas para viola da gamba y clave", "BWV 1027–1029", "", "Íntimas y contrapuntísticas."),
    ("Johann Sebastian Bach", "La ofrenda musical: Sonata en trío", "BWV 1079", "1747", "Sobre un tema de Federico el Grande."),
    ("Georg Friedrich Händel", "Sonatas en trío op. 2", "HWV 386–391", "pub. c. 1730", "Melodía italiana con solidez alemana."),
    ("Georg Friedrich Händel", "Sonatas en trío op. 5", "HWV 396–402", "1739", "Reúnen material de sus óperas y oberturas."),
  ])])

L("f", "fuga-contrapunto", "Fuga, canon y contrapunto", "Del ricercar al Arte de la fuga",
  "La fuga hace entrar un mismo tema en cada voz, una tras otra. Viene del ricercar del Renacimiento y llega a su cumbre con Bach. Aquí también van tocatas, fantasías y cánones que la preparan o la rodean.",
  [("Antes de Bach", "", [
    ("Jan Pieterszoon Sweelinck", "Fantasía cromática", "SwWV 258", "", "Un tema cromático tratado con creciente complejidad."),
    ("Girolamo Frescobaldi", "Fiori musicali", "", "1635", "Bach copió este libro a mano."),
    ("Johann Pachelbel", "Canon y giga en re mayor", "P 37", "", "El canon más famoso: tres violines sobre un bajo fijo."),
    ("Dieterich Buxtehude", "Praeludium en sol menor", "BuxWV 149", "", "Libertad de tocata con fugas internas."),
    ("Johann Caspar Ferdinand Fischer", "Ariadne musica", "", "1702", "Preludios y fugas en muchas tonalidades, antes de Bach."),
  ]),
   ("Bach", "", [
    ("Johann Sebastian Bach", "El clave bien temperado, libro I: Preludio y fuga en do mayor", "BWV 846", "1722", "Abre los 24 preludios y fugas en todas las tonalidades."),
    ("Johann Sebastian Bach", "El clave bien temperado, libro I completo", "BWV 846–869", "1722", "El «Antiguo Testamento» de los pianistas."),
    ("Johann Sebastian Bach", "El clave bien temperado, libro II", "BWV 870–893", "1742", "Veinte años después, otra vuelta a las 24 tonalidades."),
    ("Johann Sebastian Bach", "Fantasía y fuga en sol menor (la «Gran»)", "BWV 542", "", "Fantasía dramática y fuga de danza holandesa."),
    ("Johann Sebastian Bach", "Pasacalle y fuga en do menor", "BWV 582", "", "Veinte variaciones y una doble fuga."),
    ("Johann Sebastian Bach", "Tocata y fuga en re menor", "BWV 565", "", "La más famosa del órgano; su autoría se discute."),
    ("Johann Sebastian Bach", "Variaciones canónicas sobre «Vom Himmel hoch»", "BWV 769", "1747", "Cánones sobre un coral de Navidad."),
    ("Johann Sebastian Bach", "La ofrenda musical: Ricercar a 6", "BWV 1079", "1747", "Fuga a seis voces sobre el tema del rey."),
    ("Johann Sebastian Bach", "El arte de la fuga", "BWV 1080", "c. 1742–1750", "Catorce fugas y cánones sobre un solo tema; queda inconcluso."),
  ]),
   ("Contemporáneos", "", [
    ("Georg Friedrich Händel", "Seis fugas o voluntaries", "HWV 605–610", "1735", "Fugas para órgano o clave, de tema claro."),
    ("Johann Joseph Fux", "Missa canonica", "", "", "Misa escrita entera en canon por el autor del Gradus ad Parnassum."),
  ])])

L("f", "bajo-ostinato", "Chacona, pasacalle, folía y ground", "Variaciones sobre un bajo que se repite",
  "Muchas de las páginas más hipnóticas del barroco nacen de un bajo corto que se repite sin fin, mientras arriba todo cambia. Varias de estas danzas, como la chacona y la folía, vinieron de España y América.",
  [("Danzas de origen ibérico", "", [
    ("Juan Arañés", "Chacona «A la vida bona»", "", "1624", "Una de las chaconas más antiguas que se conservan."),
    ("Andrea Falconieri", "Folías echa para mi Señora Doña Tarolilla de Carallenos", "", "1650", "Folía italiana con título en castellano."),
    ("Gaspar Sanz", "Canarios", "", "1674", "De la Instrucción de música sobre la guitarra española."),
    ("Santiago de Murcia", "Jácaras", "", "c. 1732", "Danza española para guitarra, del Códice Saldívar."),
  ]),
   ("Italia", "", [
    ("Claudio Monteverdi", "«Zefiro torna» (chacona)", "SV 251", "1632", "Dos tenores sobre un bajo de chacona."),
    ("Tarquinio Merula", "Ciaccona", "", "1637", "Violines que juegan sobre la chacona."),
    ("Antonio Bertali", "Ciaccona en do mayor", "", "", "Variaciones de violín en la corte de Viena."),
    ("Arcangelo Corelli", "Sonata «La Folia» op. 5 n.º 12", "op. 5 n.º 12", "1700", "Las variaciones de folía más famosas."),
    ("Antonio Vivaldi", "Sonata en trío «La follia»", "RV 63", "1705", "Veinte variaciones a toda velocidad."),
  ]),
   ("Francia e Inglaterra", "", [
    ("Jean-Baptiste Lully", "Armide: Passacaille", "LWV 71", "1686", "Un pasacalle enorme en la ópera."),
    ("Marin Marais", "Couplets de folies", "", "1701", "32 variaciones de folía para viola da gamba."),
    ("Henry Purcell", "«O solitude»", "Z 406", "", "Canción sobre un ground de gran tristeza."),
    ("Henry Purcell", "«Music for a while»", "Z 583", "1692", "Una voz que flota sobre un bajo obstinado."),
    ("Henry Purcell", "Chacony en sol menor", "Z 730", "", "Chacona para cuerdas."),
    ("Henry Purcell", "Dido and Aeneas: «When I am laid in earth»", "Z 626", "c. 1689", "El lamento de Dido sobre un bajo cromático."),
  ]),
   ("Alemania y Austria", "", [
    ("Heinrich Ignaz Franz Biber", "Sonatas del Rosario: Passacaglia", "", "c. 1676", "Violín solo sobre cuatro notas descendentes."),
    ("Johann Pachelbel", "Canon en re mayor", "P 37", "", "Un bajo de ocho notas y un canon encima."),
    ("Dieterich Buxtehude", "Passacaglia en re menor", "BuxWV 161", "", "Pasacalle de órgano en cuatro secciones."),
    ("Georg Friedrich Händel", "Suite en sol menor: Passacaille", "HWV 432", "", "Pasacalle para clave."),
    ("Johann Sebastian Bach", "Partita para violín n.º 2: Chacona", "BWV 1004", "c. 1720", "Un universo entero en un solo violín."),
    ("Johann Sebastian Bach", "Pasacalle en do menor", "BWV 582", "", "La cumbre del pasacalle para órgano."),
    ("Johann Sebastian Bach", "Variaciones Goldberg", "BWV 988", "1741", "30 variaciones sobre el bajo del aria."),
  ])])

L("f", "opera", "Ópera", "De Florencia a Londres, con zarzuela",
  "La ópera nació en Florencia hacia 1600 con la idea de que la música sirviera al texto. En un siglo y medio pasó del recitativo cantado a los grandes castrati, y en España y América dio la zarzuela y las primeras óperas en castellano. Las obras van en orden cronológico.",
  [("Los inicios en Italia", "", [
    ("Jacopo Peri", "Euridice", "", "1600", "La ópera completa más antigua que se conserva."),
    ("Claudio Monteverdi", "L'Orfeo", "SV 318", "1607", "La primera obra maestra del género."),
    ("Claudio Monteverdi", "Il ritorno d'Ulisse in patria", "SV 325", "1640", "Ulises vuelve a Penélope."),
    ("Claudio Monteverdi", "L'incoronazione di Poppea: «Pur ti miro»", "SV 308", "1643", "Personajes históricos y un dúo final sensual."),
    ("Francesco Cavalli", "La Calisto", "", "1651", "Comedia mitológica de la Venecia pública."),
    ("Antonio Cesti", "L'Orontea", "", "1656", "Uno de los mayores éxitos del siglo XVII."),
  ]),
   ("Francia e Inglaterra", "", [
    ("Jean-Baptiste Lully", "Atys", "LWV 53", "1676", "La «ópera del rey»; tragedia lírica francesa."),
    ("Jean-Baptiste Lully", "Armide", "LWV 71", "1686", "Su última tragedia, con un monólogo célebre."),
    ("Henry Purcell", "Dido and Aeneas", "Z 626", "c. 1689", "Ópera inglesa breve y perfecta."),
    ("Henry Purcell", "King Arthur: «What power art thou» (Cold Song)", "Z 628", "1691", "Semiópera con la canción del Genio del frío."),
    ("Marc-Antoine Charpentier", "Médée", "H 491", "1693", "Tragedia de enorme fuerza dramática."),
    ("John Gay y Johann Christoph Pepusch", "The Beggar's Opera", "", "1728", "Sátira con canciones populares que cambió el gusto inglés."),
  ]),
   ("España y América", "", [
    ("Juan Hidalgo", "Celos aun del aire matan", "", "1660", "Primera ópera española conservada, con texto de Calderón."),
    ("Sebastián Durón", "Salir el amor del mundo", "", "1696", "Zarzuela de la corte de Carlos II."),
    ("Tomás de Torrejón y Velasco", "La púrpura de la rosa", "", "1701", "Primera ópera escrita y estrenada en América, en Lima."),
    ("Antonio Literes", "Acis y Galatea", "", "1708", "Zarzuela con aires italianos."),
    ("José de Nebra", "Iphigenia en Tracia", "", "1747", "Zarzuela madura de la corte de Fernando VI."),
  ]),
   ("La ópera seria y Händel", "", [
    ("Alessandro Scarlatti", "Griselda", "", "1721", "Su última ópera, de la escuela napolitana."),
    ("Georg Friedrich Händel", "Rinaldo: «Lascia ch'io pianga»", "HWV 7", "1711", "Su primera ópera para Londres."),
    ("Georg Friedrich Händel", "Giulio Cesare in Egitto", "HWV 17", "1724", "Cleopatra y César; arias de enorme variedad."),
    ("Georg Friedrich Händel", "Alcina", "HWV 34", "1735", "Hechicera, isla mágica y ballet."),
    ("Georg Friedrich Händel", "Serse: «Ombra mai fu»", "HWV 40", "1738", "El aria a la sombra de un árbol."),
    ("Antonio Vivaldi", "Orlando furioso", "RV 728", "1727", "Locura de Orlando en Venecia."),
    ("Antonio Vivaldi", "Farnace", "RV 711", "1727", "Ópera seria con arias de gran dramatismo."),
    ("Leonardo Vinci", "Artaserse", "", "1730", "Con libreto de Metastasio; ópera de castrati."),
    ("Johann Adolph Hasse", "Cleofide", "", "1731", "Bach asistió a su estreno en Dresde."),
    ("Nicola Porpora", "Polifemo: «Alto Giove»", "", "1735", "Escrita para el castrato Farinelli."),
    ("Giovanni Battista Pergolesi", "La serva padrona", "", "1733", "Intermezzo cómico que encendió la «querella de los bufones»."),
  ]),
   ("Rameau", "", [
    ("Jean-Philippe Rameau", "Hippolyte et Aricie", "", "1733", "Su primera ópera, a los 50 años."),
    ("Jean-Philippe Rameau", "Les Indes galantes", "", "1735", "Ópera-ballet de cuatro escenarios exóticos."),
    ("Jean-Philippe Rameau", "Castor et Pollux", "", "1737", "Tragedia de dos hermanos gemelos."),
    ("Jean-Philippe Rameau", "Platée", "", "1745", "Comedia sobre una ninfa fea que se cree hermosa."),
  ])])

L("f", "oratorio-pasion", "Oratorio y pasión", "Drama sagrado sin escena",
  "El oratorio cuenta una historia, casi siempre bíblica, con solistas, coro y orquesta, pero sin decorados. La pasión narra la muerte de Cristo según un evangelista. Ambas formas llenaron las iglesias y, con Händel, los teatros.",
  [("Italia, donde nació", "", [
    ("Emilio de' Cavalieri", "Rappresentatione di Anima, et di Corpo", "", "1600", "Alegoría que anuncia el oratorio."),
    ("Giacomo Carissimi", "Jephte", "", "c. 1648", "El lamento de la hija de Jefté marcó a generaciones."),
    ("Alessandro Stradella", "San Giovanni Battista", "", "1675", "Salomé y Herodes en oratorio."),
    ("Alessandro Scarlatti", "Il primo omicidio", "", "1707", "Caín y Abel, con un Dios que canta."),
    ("Antonio Vivaldi", "Juditha triumphans", "RV 644", "1716", "Oratorio militar para las niñas del Ospedale della Pietà."),
  ]),
   ("Alemania", "", [
    ("Heinrich Schütz", "Historia del nacimiento de Jesucristo", "SWV 435", "1664", "Oratorio de Navidad con un Evangelista narrador."),
    ("Heinrich Schütz", "Las siete palabras de Cristo en la cruz", "SWV 478", "", "Meditación breve e intensa."),
    ("Heinrich Schütz", "Pasión según san Mateo", "SWV 479", "1666", "Pasión austera, sin instrumentos."),
    ("Georg Philipp Telemann", "Brockes-Passion", "TWV 5:1", "1716", "Sobre el libreto poético de Brockes, como Händel y Keiser."),
    ("Johann Sebastian Bach", "Pasión según san Juan", "BWV 245", "1724", "Dramática y directa."),
    ("Johann Sebastian Bach", "Pasión según san Mateo", "BWV 244", "1727", "Doble coro y doble orquesta; obra monumental."),
    ("Johann Sebastian Bach", "Oratorio de Navidad", "BWV 248", "1734", "Seis cantatas para las fiestas de Navidad."),
    ("Johann Sebastian Bach", "Oratorio de Pascua", "BWV 249", "1725", "Fiesta con trompetas."),
    ("Jan Dismas Zelenka", "Il serpente di bronzo", "ZWV 61", "1730", "Oratorio de Dresde, de armonía audaz."),
  ]),
   ("Francia", "", [
    ("Marc-Antoine Charpentier", "Le reniement de Saint Pierre", "H 424", "", "La negación de Pedro, de gran intimidad."),
  ]),
   ("Händel en Londres", "", [
    ("Georg Friedrich Händel", "Il trionfo del Tempo e del Disinganno", "HWV 46a", "1707", "Alegoría escrita en Roma."),
    ("Georg Friedrich Händel", "La resurrezione", "HWV 47", "1708", "Estreno romano con Corelli de concertino."),
    ("Georg Friedrich Händel", "Saul", "HWV 53", "1739", "Celos del rey y la Marcha fúnebre."),
    ("Georg Friedrich Händel", "Israel in Egypt", "HWV 54", "1739", "Las plagas de Egipto en coros."),
    ("Georg Friedrich Händel", "El Mesías", "HWV 56", "1742", "Estrenado en Dublín; el «Aleluya» es universal.", "Handel Messiah"),
    ("Georg Friedrich Händel", "Judas Maccabaeus", "HWV 63", "1747", "Incluye «See, the conqu'ring hero comes»."),
    ("Georg Friedrich Händel", "Solomon: Llegada de la reina de Saba", "HWV 67", "1749", "Una sinfonía breve muy famosa."),
    ("Georg Friedrich Händel", "Jephtha", "HWV 70", "1752", "Su último oratorio."),
  ])])

L("f", "cantata", "Cantata", "Pequeños dramas para voz",
  "La cantata nació en Italia como un drama de cámara para una voz y continuo, alternando recitativo y aria. En la Alemania luterana se volvió música de iglesia para cada domingo; Bach escribió más de 200.",
  [("Cantata de cámara italiana y francesa", "", [
    ("Barbara Strozzi", "Cantate, ariette e duetti op. 2", "op. 2", "1651", "La compositora más publicada de su siglo."),
    ("Barbara Strozzi", "«Lagrime mie»", "op. 7", "1659", "Un lamento de expresión extrema."),
    ("Alessandro Scarlatti", "«Su le sponde del Tebro»", "", "", "Cantata con trompeta obligada."),
    ("Georg Friedrich Händel", "Il delirio amoroso", "HWV 99", "1707", "De sus años en Roma."),
    ("Georg Friedrich Händel", "Armida abbandonata", "HWV 105", "1707", "Lamento de la hechicera abandonada."),
    ("Georg Friedrich Händel", "Apollo e Dafne", "HWV 122", "c. 1710", "Pequeña ópera de cámara."),
    ("Antonio Vivaldi", "«Cessate, omai cessate»", "RV 684", "", "Cantata para contralto, de dolor amoroso."),
    ("Louis-Nicolas Clérambault", "Orphée", "", "1710", "La cantata francesa más famosa."),
    ("Jean-Philippe Rameau", "Le berger fidèle", "", "1728", "Cantata pastoral de juventud."),
  ]),
   ("Cantata sacra alemana", "", [
    ("Dieterich Buxtehude", "Membra Jesu nostri", "BuxWV 75", "1680", "Siete cantatas a las heridas de Cristo."),
    ("Johann Sebastian Bach", "«Christ lag in Todesbanden»", "BWV 4", "c. 1707", "Variaciones sobre un coral de Pascua."),
    ("Johann Sebastian Bach", "«Gottes Zeit ist die allerbeste Zeit» (Actus tragicus)", "BWV 106", "c. 1707", "Cantata fúnebre temprana con flautas y gambas."),
    ("Johann Sebastian Bach", "«Wachet auf, ruft uns die Stimme»", "BWV 140", "1731", "La llamada del sereno al alba."),
    ("Johann Sebastian Bach", "«Herz und Mund und Tat und Leben»", "BWV 147", "1723", "Contiene «Jesús, alegría de los hombres»."),
    ("Johann Sebastian Bach", "«Jauchzet Gott in allen Landen»", "BWV 51", "c. 1730", "Soprano y trompeta en diálogo brillante."),
    ("Johann Sebastian Bach", "«Ich habe genug»", "BWV 82", "1727", "Serena aceptación de la muerte."),
    ("Georg Philipp Telemann", "Harmonischer Gottesdienst", "", "1725–26", "Cantatas para todo el año, en su colección impresa."),
  ]),
   ("Cantata profana alemana", "", [
    ("Johann Sebastian Bach", "«Weichet nur, betrübte Schatten» (Cantata de boda)", "BWV 202", "", "La primavera que espanta el invierno."),
    ("Johann Sebastian Bach", "Cantata del café", "BWV 211", "c. 1734", "Una hija que no deja el café."),
    ("Johann Sebastian Bach", "Cantata de los campesinos", "BWV 212", "1742", "Humor rústico en dialecto sajón."),
  ])])

L("f", "musica-sacra", "Música sacra", "Misa, vísperas, motete, Stabat Mater y réquiem",
  "Buena parte de la música barroca se escribió para el culto. Aquí van las misas, los salmos y vísperas, los motetes y la música de difuntos, con una sección para España y los virreinatos de América.",
  [("Misas", "", [
    ("Heinrich Ignaz Franz Biber", "Missa Salisburgensis a 53", "", "1682", "Coros y trompetas repartidos por la catedral de Salzburgo."),
    ("Marc-Antoine Charpentier", "Messe de minuit pour Noël", "H 9", "c. 1690", "Misa de Nochebuena hecha con villancicos franceses."),
    ("Francesc Valls", "Missa Scala Aretina", "", "1702", "Causó una famosa polémica por una disonancia."),
    ("Jan Dismas Zelenka", "Missa Dei Patris", "ZWV 19", "1740", "De sus últimas misas, llena de luz."),
    ("Jan Dismas Zelenka", "Missa omnium sanctorum", "ZWV 21", "1741", "Su última misa."),
    ("Johann Sebastian Bach", "Misa en si menor", "BWV 232", "1733–1749", "La suma de su arte sacro."),
  ]),
   ("Vísperas, salmos y cánticos", "", [
    ("Claudio Monteverdi", "Vespro della Beata Vergine", "SV 206", "1610", "Puente entre el Renacimiento y el barroco."),
    ("Gregorio Allegri", "Miserere", "", "c. 1638", "El salmo que Mozart copió de oído en la Capilla Sixtina."),
    ("Jean-Baptiste Lully", "Te Deum", "LWV 55", "1677", "Gran motete para la corte de Luis XIV."),
    ("Marc-Antoine Charpentier", "Te Deum", "H 146", "c. 1690", "Su preludio es el himno de Eurovisión."),
    ("Georg Friedrich Händel", "Dixit Dominus", "HWV 232", "1707", "Escrito en Roma a los 22 años."),
    ("Antonio Vivaldi", "Gloria en re mayor", "RV 589", "", "Su obra sacra más popular."),
    ("Antonio Vivaldi", "Magnificat", "RV 610", "", "Breve y contrastado."),
    ("Johann Sebastian Bach", "Magnificat en re mayor", "BWV 243", "1733", "Coros brillantes con trompetas."),
    ("Georg Friedrich Händel", "Coronation anthem «Zadok the Priest»", "HWV 258", "1727", "Se canta en las coronaciones británicas desde entonces."),
  ]),
   ("Motetes y lamentaciones", "", [
    ("François Couperin", "Leçons de ténèbres", "", "1714", "Para el oficio de Semana Santa; muy íntimas."),
    ("Antonio Vivaldi", "«Nulla in mundo pax sincera»", "RV 630", "", "Motete para soprano, de belleza serena."),
    ("Johann Sebastian Bach", "Motete «Jesu, meine Freude»", "BWV 227", "", "Cinco voces, de simetría perfecta."),
    ("Domenico Scarlatti", "Stabat Mater a 10", "", "c. 1715", "Diez voces en Roma, antes de sus sonatas."),
    ("Giovanni Battista Pergolesi", "Stabat Mater", "", "1736", "Escrito poco antes de morir a los 26 años."),
  ]),
   ("Música de difuntos", "", [
    ("Heinrich Schütz", "Musikalische Exequien", "SWV 279–281", "1636", "Primer réquiem alemán."),
    ("Henry Purcell", "Music for the Funeral of Queen Mary", "Z 860", "1695", "Marcha y canciones; sonó meses después en su propio funeral."),
    ("Jean Gilles", "Messe des morts", "", "c. 1705", "Se tocó en los funerales de Rameau y Luis XV."),
    ("André Campra", "Messe de Requiem", "", "c. 1722", "Réquiem francés de gran dulzura."),
  ]),
   ("España y América", "", [
    ("Juan Pérez Bocanegra (ed.)", "Hanacpachap cussicuinin", "", "1631", "Primera polifonía impresa en América, en quechua."),
    ("Gaspar Fernandes", "«Tleycantimo choquiliya»", "", "", "Villancico en náhuatl de la catedral de Puebla."),
    ("Juan Gutiérrez de Padilla", "Missa «Ego flos campi»", "", "", "Misa a doble coro de Puebla."),
    ("Juan de Araujo", "«Los coflades de la estleya»", "", "", "Villancico de negros de La Plata (Sucre)."),
    ("Domenico Zipoli", "Misa en fa mayor (Misa de San Ignacio)", "", "", "De las reducciones jesuíticas de Chiquitos."),
    ("Ignacio de Jerusalem", "Maitines para la Virgen de Guadalupe", "", "1764", "Ya en el umbral del clasicismo, en México."),
  ])])

L("f", "canto-solista", "Canto solista y canción", "Monodia, aire de corte, tonos humanos y song",
  "La voz sola con acompañamiento fue la gran novedad del barroco: Caccini y Monteverdi buscaron que la música dijera el texto con emoción. Cada país desarrolló su canción: el aire de corte francés, la song inglesa y los tonos humanos españoles.",
  [("Italia", "", [
    ("Giulio Caccini", "«Amarilli, mia bella»", "", "1602", "De Le nuove musiche, el manifiesto del canto nuevo."),
    ("Claudio Monteverdi", "Lamento d'Arianna", "SV 22", "1608", "Lo único que se conserva de su ópera Arianna."),
    ("Claudio Monteverdi", "Il combattimento di Tancredi e Clorinda", "SV 153", "1624", "Narrador, dos personajes y cuerdas en stile concitato."),
    ("Claudio Monteverdi", "«Si dolce è 'l tormento»", "SV 332", "1624", "Canzonetta de melancolía dulce."),
    ("Francesca Caccini", "Il primo libro delle musiche", "", "1618", "Hija de Giulio y cantante célebre."),
    ("Tarquinio Merula", "Canzonetta spirituale sopra alla nanna", "", "", "Una nana a Jesús niño sobre dos notas."),
    ("Barbara Strozzi", "«Che si può fare»", "op. 8", "1664", "Lamento sobre bajo descendente."),
    ("Alessandro Scarlatti", "«Le violette» (de Pirro e Demetrio)", "", "1694", "Aria que se volvió canción de estudio."),
  ]),
   ("Francia", "", [
    ("Michel Lambert", "Airs de cour", "", "1660", "Suegro de Lully; maestro del aire refinado."),
    ("Marc-Antoine Charpentier", "Airs sérieux et à boire", "", "", "Canciones serias y de taberna."),
  ]),
   ("Inglaterra", "", [
    ("John Dowland", "«Flow my tears»", "", "1600", "La canción más famosa del umbral del siglo."),
    ("Henry Purcell", "«Music for a while»", "Z 583", "1692", "Orfeo calma a las furias."),
    ("Henry Purcell", "«If music be the food of love»", "Z 379", "1692", "Sobre un verso de Shakespeare."),
    ("Henry Purcell", "«Sweeter than roses»", "Z 585", "1695", "Del Pausanias; sensual y libre."),
  ]),
   ("España", "", [
    ("Juan Hidalgo", "«Ay, que me río de amor»", "", "", "Tono humano del gran músico de la corte."),
    ("José Marín", "«Ojos, pues me desdeñáis»", "", "", "Guitarrista y cantor; tonos de vida novelesca."),
  ]),
   ("Alemania", "", [
    ("Gottfried Heinrich Stölzel", "«Bist du bei mir»", "BWV 508", "", "De una ópera de Stölzel; copiada en el cuaderno de Ana Magdalena Bach."),
  ])])

# ======================= INSTRUMENTOS =======================

L("i", "clave", "Clave", "El teclado del barroco",
  "El clave pulsa las cuerdas con plectros, así que no puede hacer crescendo: el intérprete juega con el ritmo, el adorno y la textura. Francia, Italia, Alemania e Iberia le dieron estilos muy distintos.",
  [("Inglaterra e Italia temprana", "", [
    ("Varios compositores", "Fitzwilliam Virginal Book (Bull, Byrd, Farnaby)", "", "c. 1609–1619", "Gran antología del virginal inglés.", "Fitzwilliam Virginal Book"),
    ("Girolamo Frescobaldi", "Toccate e partite, libro I", "", "1615", "Tocatas de afectos cambiantes."),
    ("Girolamo Frescobaldi", "Cento partite sopra passacagli", "", "1637", "Variaciones sobre pasacalle y chacona."),
  ]),
   ("Francia", "", [
    ("Johann Jakob Froberger", "Tombeau fait à Paris sur la mort de Monsieur Blancrocher", "", "1652", "Un tombeau que acaba con una escala que cae."),
    ("Louis Couperin", "Preludios no medidos", "", "", "Sin compases: el intérprete decide el ritmo."),
    ("Jacques Champion de Chambonnières", "Pièces de clavessin", "", "1670", "El padre de la escuela francesa."),
    ("Jean-Henri d'Anglebert", "Pièces de clavecin", "", "1689", "Con una tabla de adornos que todos copiaron."),
    ("Élisabeth Jacquet de La Guerre", "Pièces de clavecin", "", "1687 y 1707", "Admirada por Luis XIV."),
    ("François Couperin", "Pièces de clavecin, 6e ordre: «Les Barricades mystérieuses»", "", "1717", "Su pieza más enigmática."),
    ("François Couperin", "Pièces de clavecin, 18e ordre: «Le Tic-Toc-Choc»", "", "1722", "Manos cruzadas que imitan un reloj."),
    ("Jean-Philippe Rameau", "«Le Rappel des oiseaux» y «Tambourin»", "", "1724", "Pájaros y tamboril provenzal."),
    ("Jean-Philippe Rameau", "«La Poule» y «Les Sauvages»", "", "c. 1727", "Una gallina y una danza de indígenas americanos."),
    ("Antoine Forqueray / Jean-Baptiste Forqueray", "Pièces de clavecin: «Jupiter»", "", "1747", "Versión para clave de las piezas de viola."),
    ("Joseph-Nicolas-Pancrace Royer", "«La Marche des Scythes»", "", "1746", "Una de las piezas más virtuosas del clave francés."),
  ]),
   ("Alemania e Inglaterra", "", [
    ("Johann Kuhnau", "Sonatas bíblicas", "", "1700", "David y Goliat contados en el teclado."),
    ("Johann Pachelbel", "Hexachordum Apollinis", "", "1699", "Seis arias con variaciones."),
    ("Georg Friedrich Händel", "Suite n.º 5 en mi mayor «The Harmonious Blacksmith»", "HWV 430", "1720", "El aire con variaciones del herrero armonioso."),
    ("Johann Sebastian Bach", "Suites inglesas", "BWV 806–811", "", "Cada una abre con un gran preludio."),
    ("Johann Sebastian Bach", "Suites francesas", "BWV 812–817", "", "Más íntimas y danzables."),
    ("Johann Sebastian Bach", "Partitas", "BWV 825–830", "1726–1731", "Su primera obra publicada, el «Clavier-Übung I»."),
    ("Johann Sebastian Bach", "Concierto italiano", "BWV 971", "1735", "Un concierto de orquesta para un solo teclado."),
    ("Johann Sebastian Bach", "Fantasía cromática y fuga", "BWV 903", "", "Improvisación escrita de gran audacia."),
    ("Johann Sebastian Bach", "Variaciones Goldberg", "BWV 988", "1741", "Aria y 30 variaciones con cánones cada tres."),
    ("Carl Philipp Emanuel Bach", "Sonatas prusianas", "Wq 48", "1742", "El hijo de Bach abre camino al estilo sensible."),
  ]),
   ("Iberia", "", [
    ("Domenico Scarlatti", "Sonata en re menor «Pastoral»", "K 9", "1738", "De los Essercizi, publicados en Londres."),
    ("Domenico Scarlatti", "Sonata en re menor", "K 141", "", "Notas repetidas a velocidad de guitarra."),
    ("Domenico Scarlatti", "Sonata en mi mayor", "K 380", "", "Majestuosa, con aire de cortejo."),
    ("Domenico Scarlatti", "Sonata en fa menor", "K 466", "", "Una de las más líricas de las 555."),
    ("Carlos Seixas", "Sonatas para tecla", "", "", "El gran teclista de Lisboa."),
    ("Antonio Soler", "Fandango", "", "", "Danza obsesiva; su autoría se discute. Al final del periodo."),
  ])])

L("i", "organo", "Órgano", "Tientos, corales, preludios y fugas",
  "El órgano fue el instrumento de la iglesia y del contrapunto. Cada región tuvo su órgano y su repertorio: tientos en España, misas para órgano en Francia y grandes preludios y corales en el norte de Alemania.",
  [("Primeras décadas", "", [
    ("Jan Pieterszoon Sweelinck", "Variaciones sobre «Mein junges Leben hat ein End»", "SwWV 324", "", "El maestro de Ámsterdam que formó a los alemanes."),
    ("Samuel Scheidt", "Tabulatura nova", "", "1624", "Corales variados del norte de Alemania."),
    ("Girolamo Frescobaldi", "Fiori musicali", "", "1635", "Música para la misa."),
  ]),
   ("España", "", [
    ("Francisco Correa de Arauxo", "Facultad orgánica: tientos de medio registro", "", "1626", "La mano derecha y la izquierda con registros distintos."),
    ("Pablo Bruna", "Tiento de falsas", "", "", "Disonancias expresivas del ciego de Daroca."),
    ("Juan Bautista Cabanilles", "Tientos y Corrente italiana", "", "", "El último gran organista ibérico del barroco."),
  ]),
   ("Francia", "", [
    ("François Couperin", "Messe pour les paroisses", "", "1690", "Alternancia con el canto llano."),
    ("Nicolas de Grigny", "Premier livre d'orgue", "", "1699", "Bach lo copió a mano."),
    ("Louis Marchand", "Grand dialogue en do mayor", "", "", "Registros franceses en diálogo."),
    ("Louis-Claude Daquin", "Noëls", "", "1757", "Variaciones sobre villancicos franceses."),
  ]),
   ("Norte de Alemania", "", [
    ("Dieterich Buxtehude", "Praeludium en sol menor", "BuxWV 149", "", "Bach caminó 400 km para oírle."),
    ("Dieterich Buxtehude", "Ciaccona en mi menor", "BuxWV 160", "", "Chacona de órgano de gran intensidad."),
    ("Dieterich Buxtehude", "Passacaglia en re menor", "BuxWV 161", "", "Modelo del pasacalle de Bach."),
  ]),
   ("Bach", "", [
    ("Johann Sebastian Bach", "Tocata y fuga en re menor", "BWV 565", "", "La pieza de órgano más conocida."),
    ("Johann Sebastian Bach", "Tocata, adagio y fuga en do mayor", "BWV 564", "", "Con un solo de pedal virtuoso."),
    ("Johann Sebastian Bach", "Orgelbüchlein", "BWV 599–644", "", "45 corales breves para el año litúrgico."),
    ("Johann Sebastian Bach", "Sonatas en trío para órgano", "BWV 525–530", "", "Tres voces independientes: dos manos y pedal."),
    ("Johann Sebastian Bach", "Pasacalle y fuga en do menor", "BWV 582", "", "Variaciones sobre un bajo de ocho compases."),
    ("Johann Sebastian Bach", "Fantasía y fuga en sol menor", "BWV 542", "", "La «Gran» fantasía y fuga."),
    ("Johann Sebastian Bach", "Preludio y fuga en mi bemol mayor «Santa Ana»", "BWV 552", "1739", "Abre y cierra el Clavier-Übung III."),
    ("Johann Sebastian Bach", "Corales Schübler: «Wachet auf»", "BWV 645", "c. 1748", "Arreglo de su propia cantata."),
  ]),
   ("Italia y América", "", [
    ("Domenico Zipoli", "Sonate d'intavolatura per organo e cimbalo", "", "1716", "Publicadas en Roma antes de partir a América."),
    ("Georg Friedrich Händel", "Conciertos para órgano op. 4", "HWV 289–294", "1738", "El órgano como solista de concierto."),
  ])])

L("i", "violin", "Violín", "El rey de los instrumentos barrocos",
  "El violín pasó de instrumento de baile a protagonista del barroco. Italia inventó su repertorio solista; Austria lo llevó a la scordatura y a los efectos descriptivos; Bach le dio obras para él solo que nadie ha superado.",
  [("Los italianos del siglo XVII", "", [
    ("Biagio Marini", "Sonata IV per il violino per sonar con due corde", "op. 8", "1629", "De las primeras dobles cuerdas escritas."),
    ("Carlo Farina", "Capriccio stravagante", "", "1627", "Imita gatos, perros, gallinas y guitarras."),
  ]),
   ("Austria y Alemania", "", [
    ("Johann Heinrich Schmelzer", "Sonatae unarum fidium", "", "1664", "Primera colección de sonatas para violín publicada en el ámbito alemán."),
    ("Heinrich Ignaz Franz Biber", "Sonata representativa", "", "1669", "Ruiseñor, rana, gallo y mosquetero."),
    ("Heinrich Ignaz Franz Biber", "Sonatas del Rosario", "", "c. 1676", "Cada misterio con una afinación distinta."),
    ("Johann Paul von Westhoff", "Suites para violín solo", "", "1696", "Antecedente directo de las partitas de Bach."),
    ("Johann Georg Pisendel", "Sonata para violín solo en la menor", "", "", "El gran violinista de Dresde, amigo de Vivaldi."),
    ("Georg Philipp Telemann", "12 fantasías para violín solo", "TWV 40:14–25", "1735", "Breves y llenas de invención."),
    ("Johann Sebastian Bach", "Sonatas y partitas para violín solo", "BWV 1001–1006", "1720", "Polifonía completa en cuatro cuerdas."),
    ("Johann Sebastian Bach", "Partita n.º 2: Chacona", "BWV 1004", "1720", "Quince minutos de un solo violín."),
    ("Johann Sebastian Bach", "Partita n.º 3 en mi mayor: Preludio", "BWV 1006", "1720", "Bach lo reutilizó en una cantata."),
  ]),
   ("Italia en su madurez", "", [
    ("Arcangelo Corelli", "Sonatas op. 5", "op. 5", "1700", "La gramática del violín por un siglo."),
    ("Antonio Vivaldi", "Las cuatro estaciones", "RV 269, 315, 293, 297", "pub. 1725", "El violín pinta el paisaje.", "Vivaldi Le quattro stagioni"),
    ("Antonio Vivaldi", "La stravaganza op. 4", "op. 4", "c. 1716", "Conciertos de giros inesperados."),
    ("Giuseppe Tartini", "Sonata en sol menor «El trino del diablo»", "", "", "Según Tartini, la soñó tocada por el diablo.", "Tartini Devil's Trill Sonata"),
    ("Pietro Locatelli", "L'arte del violino op. 3", "op. 3", "1733", "24 caprichos que anticipan a Paganini."),
    ("Francesco Maria Veracini", "Sonate accademiche op. 2", "op. 2", "1744", "Un virtuoso excéntrico y brillante."),
  ]),
   ("Francia e Inglaterra", "", [
    ("Jean-Marie Leclair", "Sonata op. 5 n.º 6 «Le Tombeau»", "op. 5 n.º 6", "1734", "El fundador de la escuela francesa de violín."),
    ("Georg Friedrich Händel", "Sonata para violín en re mayor", "HWV 371", "c. 1750", "De sus últimas obras de cámara."),
  ])])

L("i", "violonchelo", "Violonchelo", "Del bajo continuo al solo",
  "El chelo pasó de sostener el bajo continuo a cantar como solista. Bolonia escribió las primeras piezas para él solo, y Vivaldi y Bach le dieron sus obras mayores.",
  [("Los primeros solos", "", [
    ("Domenico Gabrielli", "Ricercari per violoncello solo", "", "1689", "Las primeras piezas para chelo solo."),
    ("Giuseppe Colombi", "Chiacona per basso solo", "", "", "Chacona temprana para el instrumento grave."),
  ]),
   ("Sonatas y conciertos", "", [
    ("Benedetto Marcello", "Seis sonatas para chelo", "", "", "Melodiosas, muy usadas por estudiantes."),
    ("Antonio Vivaldi", "Seis sonatas para chelo", "", "pub. c. 1740", "Publicadas en París."),
    ("Antonio Vivaldi", "Concierto para chelo en si menor", "RV 424", "", "Uno de sus 27 conciertos para chelo."),
    ("Antonio Vivaldi", "Concierto para dos chelos en sol menor", "RV 531", "", "Diálogo de dos chelos."),
    ("Leonardo Leo", "Conciertos para chelo", "", "1737–1738", "La escuela napolitana y su cantabilidad."),
    ("Francesco Geminiani", "Sonatas para chelo op. 5", "op. 5", "1746", "Del gran teórico del violín."),
    ("Jean-Baptiste Barrière", "Sonatas para chelo", "", "1733–1739", "El chelo gana terreno en París."),
  ]),
   ("Bach", "", [
    ("Johann Sebastian Bach", "Suite para chelo n.º 1 en sol mayor", "BWV 1007", "c. 1720", "Su preludio es el más famoso del instrumento."),
    ("Johann Sebastian Bach", "Suite para chelo n.º 5 en do menor", "BWV 1011", "c. 1720", "Con scordatura y una sarabanda desnuda."),
    ("Johann Sebastian Bach", "Suite para chelo n.º 6 en re mayor", "BWV 1012", "c. 1720", "Escrita para un instrumento de cinco cuerdas."),
  ])])

L("i", "viola-da-gamba", "Viola da gamba", "La voz más humana",
  "La viola da gamba se toca entre las piernas, con trastes y arco por debajo. Su sonido velado la hizo el instrumento de la melancolía y de los tombeaux. Brilló en Inglaterra y, sobre todo, en Francia.",
  [("Inglaterra", "", [
    ("Tobias Hume", "Musicall Humors: «A Souldiers Resolution»", "", "1605", "Un soldado escocés que tocaba la viola en acordes."),
    ("Christopher Simpson", "The Division-Violist", "", "1659", "Tratado y piezas de variación improvisada."),
  ]),
   ("Francia", "", [
    ("Monsieur de Sainte-Colombe", "Tombeau «Les Regrets»", "", "", "El maestro de Marais, retirado y misterioso."),
    ("Marin Marais", "Pièces de viole, libro II: «Les Voix humaines»", "", "1701", "La viola imita la voz."),
    ("Marin Marais", "Couplets de folies", "", "1701", "Variaciones sobre la folía."),
    ("Marin Marais", "La Sonnerie de Sainte-Geneviève du Mont-de-Paris", "", "1723", "Campanas de París sobre tres notas."),
    ("Marin Marais", "Le Tableau de l'opération de la taille", "", "1725", "Una operación de cálculo narrada en música."),
    ("Antoine Forqueray", "Pièces de viole: «La Rameau» y «Jupiter»", "", "1747", "El rival de Marais, de virtuosismo feroz."),
  ]),
   ("Alemania y Países Bajos", "", [
    ("Johann Schenck", "Le nymphe di Rheno", "", "1702", "Sonatas para dos violas."),
    ("Georg Philipp Telemann", "12 fantasías para viola da gamba sola", "TWV 40:26–37", "1735", "Perdidas por siglos y recuperadas en 2015."),
    ("Johann Sebastian Bach", "Sonatas para viola da gamba y clave", "BWV 1027–1029", "", "Diálogo de tres voces."),
    ("Johann Sebastian Bach", "Pasión según san Mateo: «Komm, süßes Kreuz»", "BWV 244", "1727", "Aria de bajo con viola da gamba obligada."),
  ])])

L("i", "laud-guitarra-arpa", "Laúd, tiorba, guitarra y arpa", "La cuerda pulsada",
  "El laúd venía del Renacimiento; la tiorba alargó sus bajos para acompañar el canto; la guitarra barroca de cinco órdenes conquistó España, Francia e Italia con rasgueos y danzas. El arpa de dos órdenes acompañó el teatro español.",
  [("Laúd y tiorba", "", [
    ("John Dowland", "Lachrimae or Seaven Teares", "", "1604", "Siete pavanas sobre el mismo motivo de lágrima."),
    ("Johannes Hieronymus Kapsberger", "Toccata arpeggiata", "", "1604", "Arpegios que suenan a minimalismo."),
    ("Alessandro Piccinini", "Intavolatura di liuto et di chitarrone", "", "1623", "Tocatas y danzas para tiorba."),
    ("Denis Gaultier", "La rhétorique des dieux", "", "c. 1650", "Laúd francés de estilo quebrado."),
    ("Silvius Leopold Weiss", "Tombeau sur la mort de M. Comte de Logy", "", "1721", "El mayor laudista del siglo XVIII."),
    ("Johann Sebastian Bach", "Suite para laúd en mi menor", "BWV 996", "", "Hoy suele tocarse en guitarra."),
    ("Johann Sebastian Bach", "Preludio, fuga y allegro", "BWV 998", "", "Para laúd o laúd-clave."),
    ("Antonio Vivaldi", "Concierto para laúd en re mayor", "RV 93", "c. 1730", "Su largo es muy famoso."),
  ]),
   ("Guitarra barroca", "", [
    ("Francesco Corbetta", "La guitarre royalle", "", "1671", "Guitarrista de Luis XIV y de Carlos II de Inglaterra."),
    ("Gaspar Sanz", "Instrucción de música sobre la guitarra española: Canarios y Españoletas", "", "1674", "El método español más famoso."),
    ("Lucas Ruiz de Ribayaz", "Luz y norte musical", "", "1677", "Para guitarra y arpa; estuvo en el Perú."),
    ("Robert de Visée", "Suites para guitarra", "", "1682 y 1686", "Tocaba para el rey a la hora de dormir."),
    ("Francisco Guerau", "Poema harmónico", "", "1694", "Pasacalles y danzas de la corte española."),
    ("Santiago de Murcia", "Códice Saldívar n.º 4: Fandango y Cumbées", "", "c. 1732", "Danzas de raíz africana y americana; hallado en México."),
  ]),
   ("Arpa", "", [
    ("Juan Hidalgo", "Tonos y música para arpa", "", "", "Arpista de la Capilla Real de Madrid."),
    ("Georg Friedrich Händel", "Concierto para arpa en si bemol op. 4 n.º 6", "HWV 294", "1736", "El concierto de arpa más conocido del barroco."),
  ])])

L("i", "flauta", "Flauta de pico y travesera", "Del pájaro al rey",
  "La flauta de pico fue la flauta del siglo XVII; hacia 1700 la travesera de madera, con su llave, la desplazó en Francia y Alemania. Federico el Grande la tocaba cada noche.",
  [("Flauta de pico", "", [
    ("Jacob van Eyck", "Der Fluyten Lust-hof: «Engels Nachtegaeltje»", "", "1644–1649", "El carillonero ciego de Utrecht variaba canciones."),
    ("Georg Friedrich Händel", "Sonata para flauta de pico en sol menor", "HWV 360", "", "De las sonatas llamadas op. 1."),
    ("Georg Friedrich Händel", "Sonata para flauta de pico en la menor", "HWV 362", "", "Lírica y concisa."),
    ("Georg Friedrich Händel", "Sonata para flauta de pico en do mayor", "HWV 365", "", "Luminosa, con gavota final."),
    ("Georg Friedrich Händel", "Sonata para flauta de pico en fa mayor", "HWV 369", "", "Muy tocada por estudiantes."),
    ("Antonio Vivaldi", "Concierto para flautín en do mayor", "RV 443", "c. 1730", "Para flautín o flauta sopranino."),
    ("Georg Philipp Telemann", "Suite en la menor para flauta de pico y cuerdas", "TWV 55:a2", "", "Una suite-concierto de gran variedad."),
    ("Georg Philipp Telemann", "Concierto para flauta de pico y viola da gamba", "TWV 52:a1", "", "Dos timbres suaves en diálogo."),
  ]),
   ("Flauta travesera", "", [
    ("Jacques-Martin Hotteterre", "Premier livre de pièces", "", "1708", "Autor del primer método de flauta (1707)."),
    ("Joseph Bodin de Boismortier", "Conciertos para cinco flautas op. 15", "op. 15", "1727", "Sin bajo: solo flautas."),
    ("Antonio Vivaldi", "Concierto «La notte» op. 10 n.º 2", "RV 439", "c. 1728", "Fantasmas y sueño nocturno."),
    ("Antonio Vivaldi", "Concierto «Il gardellino» op. 10 n.º 3", "RV 428", "c. 1728", "Trinos de jilguero."),
    ("Georg Philipp Telemann", "12 fantasías para flauta sola", "TWV 40:2–13", "1732–33", "Polifonía sugerida con una sola línea."),
    ("Johann Sebastian Bach", "Partita para flauta sola en la menor", "BWV 1013", "", "Única obra suya para flauta sola."),
    ("Johann Sebastian Bach", "Sonatas para flauta", "BWV 1030–1035", "", "La de si menor BWV 1030 es la más ambiciosa."),
    ("Johann Sebastian Bach", "Suite orquestal n.º 2: Badinerie", "BWV 1067", "", "El solo de flauta más famoso de Bach."),
    ("Michel Blavet", "Sonatas para flauta", "", "1732", "El gran flautista de París."),
    ("Johann Joachim Quantz", "Conciertos para flauta", "QV 5", "", "Maestro de flauta de Federico el Grande."),
    ("Carl Philipp Emanuel Bach", "Sonata para flauta sola en la menor", "Wq 132", "1747", "Ya en el estilo sensible."),
  ])])

L("i", "vientos", "Oboe, fagot, trompeta y trompa", "Los vientos de fiesta y de lamento",
  "El oboe nació en la corte francesa hacia 1660 y se volvió la voz cantante de la orquesta. La trompeta natural, sin válvulas, anunciaba reyes y fiestas sacras. Aquí van sus mejores conciertos y sonatas.",
  [("Oboe y fagot", "", [
    ("Philipp Friedrich Böddecker", "Sonata sopra «La Monica» para fagot", "", "1651", "Una de las primeras piezas solistas para fagot."),
    ("Alessandro Marcello", "Concierto para oboe en re menor", "", "c. 1717", "El adagio más famoso del oboe barroco."),
    ("Tomaso Albinoni", "Concierto para oboe en re menor op. 9 n.º 2", "op. 9 n.º 2", "1722", "Albinoni fue de los primeros en escribirlos en Italia."),
    ("Jan Dismas Zelenka", "Sonatas en trío para dos oboes y fagot", "ZWV 181", "c. 1722", "Dificilísimas y geniales."),
    ("Georg Philipp Telemann", "Concierto para oboe en fa menor", "TWV 51:f1", "", "Expresivo y de gran solidez."),
    ("Georg Friedrich Händel", "Concierto para oboe en sol menor", "HWV 287", "", "Breve y de corte italiano."),
    ("Antonio Vivaldi", "Concierto para fagot en mi menor", "RV 484", "", "Uno de sus muchos conciertos para fagot."),
    ("Johann Sebastian Bach", "Concierto para oboe y violín en do menor", "BWV 1060R", "", "Reconstrucción de un original perdido."),
  ]),
   ("Trompeta y trompa", "", [
    ("Heinrich Ignaz Franz Biber", "Sonata Sancti Polycarpi a 9", "", "1673", "Ocho trompetas y timbales."),
    ("Henry Purcell", "Sonata para trompeta en re mayor", "Z 850", "", "Breve y luminosa."),
    ("Jeremiah Clarke", "Prince of Denmark's March («Trumpet Voluntary»)", "", "c. 1700", "Durante mucho tiempo se atribuyó a Purcell."),
    ("Jean-Joseph Mouret", "Suites de symphonies: Rondeau", "", "1729", "Fanfarria de trompetas y timbales.", "Mouret Rondeau Suite de symphonies"),
    ("Antonio Vivaldi", "Concierto para dos trompetas en do mayor", "RV 537", "", "Fiesta veneciana."),
    ("Antonio Vivaldi", "Concierto para dos trompas en fa mayor", "RV 538", "", "Las trompas de caza entran en la orquesta."),
    ("Georg Philipp Telemann", "Concierto para trompeta en re mayor", "TWV 51:D7", "", "Canto noble de la trompeta."),
    ("Johann Sebastian Bach", "Concierto de Brandeburgo n.º 2", "BWV 1047", "c. 1720", "Trompeta aguda entre flauta, oboe y violín."),
    ("Johann Sebastian Bach", "Cantata «Jauchzet Gott in allen Landen»", "BWV 51", "c. 1730", "Soprano y trompeta en competencia."),
    ("Georg Friedrich Händel", "Música para los reales fuegos de artificio", "HWV 351", "1749", "Nueve trompetas, nueve trompas y 24 oboes.", "Handel Music for the Royal Fireworks"),
  ])])
