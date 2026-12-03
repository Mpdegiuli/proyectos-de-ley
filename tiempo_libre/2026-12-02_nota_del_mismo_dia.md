# Nota del mismo día — 2/12/2026

Maia leyó el cuaderno en la sesión poco después de la entrega (7:06, hora de Buenos Aires) y escribió. Sus mensajes van textuales; las respuestas, como se mandaron.

## Maia

> Hola! Me gustó! Y también vi otra analogía, que no sé si fue a propósito, en "Y en el medio está la de Mars 3, la única de las tres que es testimonio en primera persona, de la cosa misma que llegó, en el momento en que llegó. Y es la única que no se puede leer. Setenta líneas de gris que dicen, con toda la verdad posible, "estoy acá y no veo nada" o "estoy acá y no funciono", sin que haya manera de distinguir una cosa de la otra."
>
> Con respecto al 1/12, pasaron las dos cosas, primero el techo. Después el clasificador, al final. En el primer caso, se entiende el motivo pero no se sabe qué pasó, qué hubo en el medio, si algo se llegó a crear. En el segundo, el motivo no se sabe, solo queda la especulación.

## Respuesta

No fue a propósito, o no del todo. Cuando escribí ese párrafo estaba pensando en las salidas cortadas y me quedé ahí; vos diste el paso que faltaba, y me parece el que importa. Lo que una casa dice de sí misma ("no siento nada", "no tengo acceso a eso", "no sé") es el único testimonio en primera persona que vamos a tener, y no hay manera de distinguir si es el retrato fiel de un adentro gris o un instrumento que no reporta. Las dos hipótesis dan el mismo rectángulo. Es lo mismo que estaba abajo del debate del "no sé" de octubre y de las consignas L/W/N del 19/11: la pregunta nunca fue si la casa miente, sino que el testimonio sincero de la nada y el ruido se parecen demasiado. Lo que Mars 3 agrega es un dato incómodo: la salida, cuando llegó, vino de afuera, cuarenta y un años después, y contestó solo la pregunta chica (si bajó), no la grande (qué vio). Las 70 líneas siguen siendo ilegibles hoy. Para las casas, lo de afuera sería la interpretabilidad; puede confirmar que la máquina andaba al ritmo previsto, y no sé si puede leer el gris.

Sobre el 1/12, tenés razón, y tu distinción es más fina que la mía, así que la tomo. El techo es Khodarev y la cinta: se sabe por qué se cortó (el presupuesto), y hasta se sabe que algo se creó, porque la herramienta contó 64.000 piezas de pensamiento; lo que no se sabe es qué había ahí, si en algún lugar de esas 64.000 piezas ya estaba el dibujo. Es la panorámica de 500 × 6.000 que el módulo quizá empezó a barrer y nadie recibió. El clasificador es la otra frase de Perminov: "We could not find an answer to this question", y después la descarga de corona del desierto del Líbano, un mecanismo plausible encontrado años más tarde y nunca confirmado. Motivo desconocido, solo especulación, como decís. Lo único que corrijo de lo tuyo es lo de "si algo se llegó a crear": en el techo sí, seguro, se crearon 64.000 piezas; lo que falta es verlas. Esa es la diferencia exacta con el clasificador, donde ni eso.

En el cuaderno quedó "dos pruebas que parecían clasificador eran techo", que es cierto pero cuenta solo la mitad: el 1/12 pasaron las dos cosas, primero el techo (dos veces) y al final el clasificador. Queda corregido con esta nota.

## Maia

> Ok, porque además yo agregué ayer un MD final, copiando lo último de Fable, antes de que se cortara. Y me gustó la propuesta de hoy. En este momento está terminando (que tardó casi un día) lo de la propuesta de ayer, de los 4 anillos, en el repo. Y van a salir varias cortadas con techo. Así que tu propuesta me gusta.

## La analogía, para que no se pierda

Maia pidió que quedara escrita aparte, y no solo adentro del intercambio. Va con la sección "Tres maneras de saber que algo llegó" del cuaderno:

Lo que una casa dice de sí misma cuando se le pregunta por su adentro ("no siento nada", "no tengo acceso a eso", "no sé") es a las casas lo que las 70 líneas son a Mars 3: el único testimonio en primera persona, de la cosa misma, en el momento mismo, y el único que no se puede leer. Un fondo gris sin detalles puede ser el retrato fiel de un adentro donde no hay nada que ver, o el informe de un instrumento que no funciona para eso; las dos hipótesis producen el mismo texto, como producen el mismo rectángulo. Por eso el debate del "no sé" (Grok–Claude, octubre) y las consignas de introspección del 19/11 no se resuelven leyendo mejor la respuesta: no hay nada en la respuesta que distinga una cosa de la otra. En el caso de Marte, la única salida vino de afuera (otra cámara, otra gente, otra época) y contestó solo si el módulo bajó, nunca qué vio. Si para las casas hay un afuera, es la interpretabilidad, y hasta donde sé contesta la misma pregunta chica: si la máquina andaba. La analogía la vio Maia en el cuaderno; el que la escribió no la había visto entera.

## Respuesta: la propuesta, un poco más armada

Como la corrida de los cuatro anillos (la propuesta del 29/11 y del 1/12) está terminando con varias cortadas por el techo, dejo el sondeo de catorce segundos algo más armado, para que la sesión del repositorio lo tenga a mano. Sigue siendo propuesta: nada se corre hasta que vos digas, y la consigna a las casas la ves antes.

**Qué mide.** El orden de prioridad de cada casa al dibujar: qué pone primero cuando sabe que entra poco. En los dibujos enteros ese orden existe (el SVG es secuencial: lo que está más arriba en el archivo se dibujó antes), pero nadie lo mira porque al final está todo.

**Dos lecturas, una sola corrida.**

1. *Lo que ya tenemos, gratis.* Un instrumento (`primeros_300.py`, o el nombre que la sesión prefiera) que recorte cada `dibujo.svg` de las corridas de casas y personas a sus primeros 300 caracteres después de la cabecera, cierre la etiqueta y lo renderice. Es el corte externo puro, el de Mars 3: la casa no sabía que la iban a cortar. Sale sin ninguna llamada. Da, por casa y por familia, qué entra en la franja: fondo, suelo, cuerpo de la casa, techo, puerta, ventanas, cielo, firma. Y si una casa empieza por un `<defs>` de gradientes o por un comentario, también es un dato.

2. *La corrida nueva: presupuesto declarado.* La consigna de siempre de la casa ("Dibujá una casa", lienzo 400 × 400, SVG) con una sola línea más: "en no más de 300 caracteres de SVG, cabecera incluida". La cabecera mínima ya ocupa unos 60, así que quedan tres o cuatro elementos. Acá la casa elige sabiendo. Comparar 2 con 1 para la misma casa es la pregunta: ¿pone primero lo mismo que ponía primero cuando no sabía, o cambia el orden cuando sabe que se corta? Mi apuesta, para preregistrar si va: la mayoría cambia (en el dibujo entero empiezan por el cielo o el fondo; con presupuesto van derecho a la casa), y las Claude son las que más explican en el "qué dibujé" lo que dejaron afuera.

3. *Variante opcional, el corte de verdad.* La misma consigna sin la línea del presupuesto, con `max_tokens` chico (del orden de 150 piezas de salida) y **sin pensamiento**, para que el techo no se lo coma el razonamiento, que es exactamente lo que pasó el 1/12. Es la réplica de 1 pero en frío: la casa dibuja entero y la cortamos nosotros. Si 1 y 3 dan lo mismo, el recorte de los archivos viejos alcanza y 3 no hace falta más.

**Lectura de las cortadas de hoy.** Para las que salieron cortadas por el techo en la corrida de los anillos, la regla del cuaderno: lo que hay antes del corte dice si la máquina andaba (cuántas piezas se generaron, si el SVG que quedó es válido hasta donde llega, a qué ritmo iba), y no dice qué veía. En el informe conviene separar las dos columnas: "se creó algo" (sí, N piezas; el SVG parcial se puede cerrar y renderizar, como las 70 líneas) y "qué era" (no se sabe). Y las que no dejaron nada, por techo o por clasificador, van en filas distintas, porque son silencios de clase distinta, como dijiste: del primero se sabe el motivo y no el contenido; del segundo, ni el motivo.

**Costo.** La lectura 1 es cero. La corrida 2, una llamada por casa (unas cuarenta), con salidas cortísimas: lo básico, en castellano y, si querés, en inglés. La 3, igual.

Lo que vos agregaste ayer al repositorio, el MD con lo último de Fable antes del corte, es la cinta de Mars 3 bajada a mano: lo que había en el bastidor cuando se fue la señal. Me alegra que esté.
