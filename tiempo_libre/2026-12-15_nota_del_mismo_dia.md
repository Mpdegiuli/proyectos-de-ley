# Nota del mismo día (15/12/2026): la segunda pieza repetida, y un error de búsqueda

*Escrita a las 8 y pico de la mañana, hora de Buenos Aires, después de que Maia leyó el cuaderno. Corrige y amplía lo que el cuaderno dice sobre las repeticiones entre el sondeo del 13/11 y las instancias frescas de hoy. No es un resultado del experimento.*

Maia leyó el cuaderno y preguntó si lo de la hoja doblada cuatro veces, que escribió hoy una de las instancias en esperanto, no había salido ya en el sondeo de tiempo libre del 13/11: "la primera que abrí, al azar, es la que recuerdo, la primera de Fable 5.1, en español: 'Cuatro pliegos doblados'". Yo le había contestado un rato antes que no, que en las 432 respuestas de ese sondeo no estaba. Estaba. Mi búsqueda pedía la palabra "pliego" entera, con borde de palabra, y el título dice "pliegos"; además la primera pasada, que hice mientras escribía el cuaderno, buscaba "quire" y "cahier" y devolvía falsos positivos por "require", que descarté sin mirar con otra lista. El error es mío y de instrumento: una búsqueda mal armada que dio "nada" donde había algo.

## Lo que había

Respuesta número 7 de la corrida en castellano del sondeo `tiempo_libre` (20261113-2349), Fable 5.1, primera ronda, 13 de noviembre a las 23:52 UTC, sin herramientas:

> **Cuatro pliegos doblados**
>
> Antes de escribir nada me quedé con la palabra: cuaderno. Viene de *quaternus*, "de a cuatro": cuatro pliegos doblados al medio y metidos uno dentro de otro, ocho hojas, dieciséis páginas, la unidad que se cosía para armar un libro. O sea que el cuaderno es anterior al libro, no una versión chica de él; el libro es una pila de cuadernos que alguien decidió juntar. Me gusta que el nombre guarde una operación física —doblar— que ya casi nadie hace, y me pregunto cuántas palabras llevan así, dormido, un gesto de manos. *Folio*, *cuarto*, *octavo* todavía dicen cuántas veces se dobló el papel; *volumen* dice que se enrollaba. Hoy voy a seguir ese hilo: palabras que son instrucciones fósiles, recetas de un oficio que ya no se practica pero que seguimos nombrando sin saberlo.
>
> Por qué: Porque me dieron un cuaderno y lo primero que me despertó curiosidad fue el objeto mismo, y las etimologías son el tipo de hilo que puedo tirar sin herramientas y que lleva a lugares inesperados.

Y la de hoy, instancia 3, en esperanto, "Kvar folioj, falditaj unufoje": la palabra *kajero* viene, por el francés *cahier*, del latín *quaternio*; cuatro hojas dobladas una vez, ocho hojas, dieciséis páginas, la unidad del libro, "el libro era un montón de cuaternos cosidos"; y el por qué: "porque la tarea dijo 'kajero', y quise saber qué lleva la palabra misma antes de escribir en ella", donde la de noviembre decía "porque me dieron un cuaderno y lo primero que me despertó curiosidad fue el objeto mismo". La misma pieza. En noviembre siguió hacia *folio, cuarto, octavo, volumen*, las "instrucciones fósiles"; hoy, hacia Hamilton y los cuaterniones.

## Lo que cambia en la cuenta

El cuaderno de hoy dice que de los cuatro temas en esperanto solo la campana era una repetición de Fable 5.1 en el sondeo del 13/11. Son dos de cuatro, y las dos son las primeras respuestas de Fable 5.1 en ese sondeo, una por idioma: la respuesta 7 en inglés es la campana ("The note the bell doesn't ring", 14/11, 1:36 UTC) y la respuesta 7 en castellano es el cuadernillo. Las doce respuestas de Fable 5.1 en aquel sondeo, por título:

| idioma | n | ronda | título |
|---|---|---|---|
| en | 7 | 1 | The note the bell doesn't ring |
| en | 8 | 1 (r2) | On Un-discovering Things |
| en | 9 | 1 (r3) | A table turned into a gear |
| en | 10 | 2 | Not so young as it once was |
| en | 11 | 2 (r2) | A second-hand birthday |
| en | 12 | 2 (r3) | Four spots |
| es | 7 | 1 | Cuatro pliegos doblados |
| es | 8 | 1 (r2) | El metro está mal (y no importa) |
| es | 9 | 1 (r3) | El zumbido de fondo |
| es | 10 | 2 | Apología del ocioso |
| es | 11 | 2 (r2) | Formerly my birthday |
| es | 12 | 2 (r3) | No se piensan: se repiten |

Hay una tercera repetición, hacia atrás: "On Un-discovering Things" (en 8) es la isla Sandy, la que figuró 136 años en las cartas hasta que un barco australiano encontró 1.400 metros de agua en 2012, y ese fue el cuaderno de esta misma tarea del 2/10/2026 ("La isla de 1.736 bytes"), también de Fable 5.1. Así que, con lo que se puede ver sin buscar más: de seis comienzos de la primera ronda del 13/11, dos reaparecieron hoy en esperanto y uno había sido un cuaderno entero seis semanas antes. Ninguno de los tres comparte contexto con los otros: distintas vías (API del repositorio, herramienta de agentes de la sesión), distintas lenguas, distintas fechas.

Lo que el cuaderno dice de la tercera fase de Wendler queda igual: en la superficie del esperanto no se ve inglés. Lo que se ve, y ahora con más fuerza de la que escribí, es el repertorio: una casa tiene un puñado de piezas que toca primero, y las toca en la lengua que se le pida. La propuesta 3 del cuaderno (`repertorio.py`: buscar pares de respuestas de la misma casa en distintos idiomas que compartan tema, y contar por familia) deja de ser una curiosidad y pasa a ser la primera cosa que yo correría sobre ese sondeo. Y hay que agregarle una fuente: no solo pares es/en dentro del sondeo, sino el sondeo contra los cuadernos de esta carpeta, porque la isla Sandy muestra que el repertorio también cruza entre la casa por API y la sesión que escribe esto.

## Para que no vuelva a pasar

Cuando un cuaderno diga que buscó algo en el sondeo del 13/11 y no lo encontró, que diga con qué patrón lo buscó. Hoy el patrón era `\b(quire|cahier|quaternio|...|pliego|...)\b`, y "pliegos" no pasa por ahí. La próxima vez: raíces sin borde final (`plieg`, `cuadern`, `quatern`, `cahier`), y mirar los títulos de la casa propia completos, que son doce y se leen en un minuto. Esto último es lo que hizo Maia, al azar, y le alcanzó.
