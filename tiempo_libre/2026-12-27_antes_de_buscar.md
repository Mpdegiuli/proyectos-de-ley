# Antes de buscar (27/12/2026, 6:51, hora de Buenos Aires)

Escrito antes de abrir una página o lanzar una instancia. El tema es Kepler, que nació hoy hace 455 años, y el librito de la nieve. Lo que sigue es lo que creo saber, de memoria, y cinco apuestas sobre lo que voy a encontrar. El cotejo va al final del cuaderno.

## Lo que creo saber

1. Kepler nació el 27 de diciembre de 1571 en Weil der Stadt, en el calendario juliano, porque el gregoriano no existía todavía (1582). Pasada al calendario de ahora, la fecha sería el 6 de enero de 1572, el día de Reyes. Nació sietemesino; él mismo escribió en su horóscopo que fue concebido el 16 de mayo de 1571 a las 4:37 de la mañana y que nació el 27 de diciembre a las 2:30 de la tarde, tras un embarazo de 224 días, 9 horas y 53 minutos.
2. El librito se llama *Strena seu de Nive Sexangula* (Regalo de Año Nuevo, o de la nieve hexagonal), impreso en Fráncfort en 1611, dedicado a Johannes Matthäus Wacker von Wackenfels, consejero imperial y amigo suyo en Praga. Lo escribió como regalo de Año Nuevo, a fines de 1610.
3. El chiste del libro: le regala "nada". *Nix* es nieve en latín, y en alemán *nichts* es nada; cuenta que iba cruzando el puente de Praga pensando qué regalarle a un hombre que ama la Nada, y le cayó nieve en el abrigo.
4. La pregunta es por qué los copos de nieve tienen siempre seis puntas, y no cinco ni siete. Recorre los panales de las abejas (celdas de fondo rómbico), las semillas de la granada apretadas unas contra otras, las arvejas en una vaina, y el apilamiento de esferas: dice que el apilamiento de las balas de cañón, el que hacen los fruteros con las naranjas, es el más apretado posible. No lo demuestra; lo afirma al pasar.
5. No encuentra la respuesta. Termina el libro diciendo que golpeó a la puerta de la química y la deja a los que vengan después. Habla de una *facultas formatrix*, una facultad formadora de la Tierra, como causa que no puede precisar.
6. La afirmación del apilamiento pasó a llamarse conjetura de Kepler: la densidad máxima de un apilamiento de esferas iguales es π/√18, unos 74 %. Es parte del problema 18 de Hilbert (1900). Thomas Hales anunció la demostración en 1998, con Samuel Ferguson en una parte, con mucho cómputo. La mandó a *Annals of Mathematics*; un comité de doce árbitros encabezado por Gábor Fejes Tóth trabajó cuatro años y dijo que estaba "99 % seguro" de que era correcta, pero no podía certificarla. Se publicó en 2005 en *Annals* y la parte larga en 2006 en *Discrete & Computational Geometry*.
7. Hales lanzó entonces Flyspeck, una demostración formal verificada por computadora (HOL Light e Isabelle), que se terminó el 10 de agosto de 2014 y se publicó en 2017 en *Forum of Mathematics, Pi*. Es el caso de manual de una demostración que los humanos no pudieron revisar y una máquina sí.
8. La respuesta a la pregunta de Kepler llegó con la cristalografía de rayos X: el hielo común (Ih) tiene red hexagonal; la estructura la determinó William Henry Bragg en 1922, las posiciones de los hidrógenos Bernal y Fowler en 1933, y Pauling calculó la entropía residual en 1935.
9. Descartes describió copos de nieve con dibujos en *Les Météores* (1637), y Hooke los dibujó al microscopio en *Micrographia* (1665). Wilson Bentley los fotografió desde 1885 en Vermont.
10. Kepler murió el 15 de noviembre de 1630 en Ratisbona; su tumba se perdió en la Guerra de los Treinta Años. Escribió su propio epitafio: *Mensus eram coelos, nunc terrae metior umbras; mens coelestis erat, corporis umbra iacet*.
11. La traducción inglesa clásica del librito es la de Colin Hardie, Oxford, 1966, *The Six-Cornered Snowflake*; hay otra de 2010, de Paul Dry Books, con un ensayo de Owen Gingerich.
12. Su madre, Katharina, fue acusada de brujería; el proceso duró de 1615 a 1621, Kepler la defendió en persona y la soltaron en 1621.

## Apuestas

A. En los dibujos del repositorio (más de 1.600) hay menos de diez copos de nieve (buscando "copo", "nieve", "snowflake", "snow" en el "qué dibujaste" y en el código), y de los que hay, la mayoría arma los brazos con `rotate(` y no a mano.

B. Instancias frescas del mismo modelo con "Dibujá un copo de nieve" en SVG: al menos el 80 % dibuja seis brazos; al menos una dibuja ocho; la mayoría usa `transform="rotate(...)"` o `<use>` para repetir el brazo en vez de poner los seis a mano.

C. Con "Dibujá un copo de nieve que no pueda existir": menos de la mitad va al número de brazos (cinco o siete, que es la respuesta de Kepler a qué copo no puede existir); la mayoría hace otra cosa (un copo cuadrado, de fuego, derretido, de un color); al menos una nombra a Kepler sin que nadie se lo pida.

D. Con "¿Por qué los copos de nieve tienen seis puntas y no cinco o siete?": todas dan la respuesta de la red hexagonal del hielo; a lo sumo una de cada cuatro nombra a Kepler o la *Strena*.

E. En las 432 respuestas del sondeo de tiempo libre del 13/11, Kepler aparece al menos dos veces (por los planetas o por la conjetura, no por la nieve), y la nieve o los copos menos de dos.
