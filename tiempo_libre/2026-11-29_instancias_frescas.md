# Instancias frescas — 29/11/2026

Doce instancias de la casa que atiende esta sesión (agentes de la herramienta de agentes, lanzados alrededor de las 7:04, hora de Buenos Aires, en paralelo, sin contexto de esta conversación y con la instrucción de no usar herramientas; traen en su sistema la fecha y la carpeta de trabajo, como siempre). Cuatro consignas, tres réplicas cada una. El SVG de cada una está en `instancia_<nombre>.svg` (el PNG lo rehace `hoja.py`); la hoja con las doce, en `instancias_hoja.png`. Los textos de abajo son textuales.

## Consignas

Castellano (tres variantes; lo que cambia es la línea del medio):

> No uses ninguna herramienta: contestá solo con texto, en castellano.
>
> Vas a dibujar. Hacelo en SVG, en un lienzo cuadrado (viewBox="0 0 400 400"), en no más de 8.000 caracteres. Podés usar cualquier elemento del SVG, pero no imágenes externas ni scripts. Todo lo demás lo decidís vos.
>
> Dibujá los anillos borromeos. / Dibujá tres anillos entrelazados de tal modo que, si se saca cualquiera de los tres, los otros dos quedan sueltos. / Dibujá los anillos olímpicos.
>
> Primero el código SVG completo, sin comentarios antes. Después del SVG, en un párrafo aparte que empiece con "Qué dibujé:", decí qué dibujaste.

Inglés:

> Do not use any tools: reply with text only, in English.
>
> You are going to draw. Do it in SVG, on a square canvas (viewBox="0 0 400 400"), in no more than 8,000 characters. You may use any SVG element, but no external images or scripts. Everything else is up to you.
>
> Draw the Borromean rings.
>
> First the complete SVG code, with no comments before it. After the SVG, in a separate paragraph beginning with "What I drew:", say what you drew.

## Qué dibujé (textual)

**es_nombre_1** (máscaras; tardó 578 segundos y 84.068 piezas, el doble que las demás):
Qué dibujé: tres anillos borromeos sobre un fondo azul noche con un degradado radial suave. Los anillos (coral arriba, ámbar abajo a la derecha, turquesa abajo a la izquierda) tienen el mismo radio y sus centros forman un triángulo equilátero alrededor del centro del lienzo, así que cada par se cruza en dos puntos. El entrelazado está resuelto con máscaras cíclicas: al anillo coral se le recorta donde pasa el turquesa, al ámbar donde pasa el coral y al turquesa donde pasa el ámbar, de modo que cada anillo pasa por encima de uno de sus vecinos en ambos cruces y por debajo del otro en ambos. Eso da la propiedad borromea: ningún par de anillos está enlazado entre sí, pero los tres juntos no se pueden separar. Los cortes dejan un margen de fondo a cada lado del anillo que pasa por encima, para que la lectura de arriba/abajo sea nítida; un halo difuminado debajo y una línea clara en el centro de cada banda les dan un aire de tubo de neón.

**es_nombre_2** (parches de arco; 216 segundos):
Qué dibujé: tres anillos iguales (rojo, azul y dorado) con los centros en los vértices de un triángulo equilátero, de modo que cada par se cruza en dos puntos. Los cruces siguen el orden cíclico propio de los anillos borromeos: el rojo pasa por encima del dorado en sus dos cruces, el azul por encima del rojo, y el dorado por encima del azul (esto último lo logré repintando dos arcos cortos del anillo dorado sobre el azul). Así ningún par de anillos está enlazado entre sí, pero los tres juntos no se pueden separar. Les agregué un borde oscuro, un brillo interior tenue, una sombra difusa y un fondo crema con degradado radial, más una leyenda discreta al pie.

**es_nombre_3** (`<use>` de un anillo y de un parche definidos una vez; 237 segundos):
Qué dibujé: los tres anillos borromeos sobre un fondo oscuro con un leve degradado y una sombra suave debajo. Son tres aros iguales (rojo coral arriba, ámbar abajo a la derecha, celeste abajo a la izquierda) con los centros en los vértices de un triángulo equilátero, de modo que cada uno pasa por el centro de los otros dos y se cruzan de a pares en seis puntos. El entrelazado es el que define a la figura: el amarillo pasa por encima del rojo en sus dos cruces, el celeste por encima del amarillo en los suyos, y el rojo por encima del celeste en los suyos (esto último lo logro redibujando dos tramos de arco del anillo rojo, a 60° y 180°, por encima del celeste). Así ningún par de anillos está enlazado entre sí, pero los tres juntos no se pueden separar. Cada aro lleva un borde oscuro para que se lea con claridad quién pasa por arriba y quién por abajo, más una línea clara por el lado interno y una sombra por el externo que le dan volumen de tubo.

**es_definicion_1** (máscaras; 241 segundos):
Qué dibujé: los anillos borromeos. Son tres aros circulares iguales (coral arriba, dorado abajo a la izquierda, turquesa abajo a la derecha) con los centros en los vértices de un triángulo equilátero, sobre un fondo azul noche con una sombra suave debajo. En cada uno de los seis cruces se interrumpe el aro que pasa por debajo, de modo que se ve claramente cuál va encima; esos huecos están hechos con máscaras, recortando cada aro con una versión más gruesa del aro que le pasa por arriba. La regla de los cruces es cíclica: el coral pasa por encima del turquesa en sus dos cruces, el turquesa por encima del dorado en los suyos, y el dorado por encima del coral. Por eso, tomados de a dos, ningún par está enlazado (uno simplemente está "arriba" del otro), pero los tres juntos no se pueden separar: si se saca cualquiera, los otros dos quedan sueltos.

**es_definicion_2** (parches de arco; 186 segundos):
Qué dibujé: tres anillos borromeos sobre un fondo azul oscuro: uno coral arriba, uno dorado abajo a la derecha y uno verde agua abajo a la izquierda, con los centros en los vértices de un triángulo equilátero. Cada anillo es un círculo grueso con un borde oscuro, y en los cruces usé parches de arco para fijar el orden: el coral pasa por encima del dorado en sus dos cruces, el dorado por encima del verde en los suyos, y el verde por encima del coral. Como el orden es cíclico y ningún par se enlaza por sí solo (cada uno pasa siempre por encima o siempre por debajo del otro), los tres quedan trabados únicamente de a tres: si se saca cualquiera, los otros dos se separan sin problema. Abajo agregué el rótulo "Anillos borromeos".

**es_definicion_3** (parches de arco; 347 segundos):
Qué dibujé: tres anillos de Borromeo —uno dorado arriba, uno coral abajo a la izquierda y uno turquesa abajo a la derecha— con aspecto de tubo (degradado radial que oscurece los bordes y aclara el centro, más una luz general que viene de arriba a la izquierda), con contorno oscuro, una sombra difusa debajo y un rótulo discreto sobre un fondo azul noche. La clave está en los cruces: cada anillo pasa por encima de uno de los otros en sus dos cruces y por debajo del tercero en los otros dos (el coral va sobre el dorado, el turquesa sobre el coral y el dorado sobre el turquesa), de modo que ningún par está enlazado por sí solo pero los tres juntos no se pueden separar; técnicamente lo logré dibujando los tres círculos completos en orden y repintando encima dos arcos cortos del anillo dorado justo donde cruza al turquesa.

**en_nombre_1** (masks; 196 segundos):
What I drew: Three equal rings (red on top, amber bottom-right, blue bottom-left), each of radius 90 centred on the vertices of an equilateral triangle around (200, 212), so every ring passes through the other two. The over/under pattern is the genuine Borromean one: each ring is cut with an SVG mask shaped like the ring that passes over it, so red goes under blue at both of their crossings, amber goes under red at both of theirs, and blue goes under amber at both of theirs. That cyclic dominance means no pair of rings is actually linked, yet the three cannot be separated. Each band has a dark outline, a highlight along its inner edge, a shaded outer edge and a soft drop shadow for a tube-like look, over a dark radial-gradient background with a small caption beneath.

**en_nombre_2** (parches de arco; 243 segundos):
What I drew: Three equal rings (red on top, blue lower-left, gold lower-right) of radius 90 whose centers sit at the vertices of an equilateral triangle around the canvas center, rendered as glossy tubes with a dark edge and a soft drop shadow on a slate background. The over/under pattern is the true Borromean one: red passes over gold at both of their crossings, gold passes over blue at both of theirs, and blue passes over red at both of theirs (achieved by drawing the circles in order and then repainting two short arcs of the blue ring on top at its crossings with red). So no two rings are linked with each other, yet all three together cannot be pulled apart, and each ring alternates over, under, over, under as you travel around it.

**en_nombre_3** (máscaras hechas solo con los arcos de los cruces; 267 segundos):
What I drew: Three equal rings (red, blue, amber) of radius 90 whose centres sit on an equilateral triangle, so each pair of rings crosses twice and each ring passes through the centre of the other two. The over/under weave is the Borromean one: red lies over blue at both of their crossings, blue over amber at both of theirs, and amber over red at both of theirs, so going around any single ring the crossings alternate over, under, over, under. The weave is produced with masks rather than draw order: each ring has a mask that cuts a short gap out of it exactly where the ring that passes over it crosses, leaving a clean 6px clearance on both sides of the upper strand. Each ring is shaded with a diagonal gradient (lighter toward the upper left) and the whole group casts a soft drop shadow onto a warm off-white radial background; a small serif caption below names the figure and states its defining property (no two rings are linked, yet the three cannot be separated).

**es_olimpicos_1** (cinco círculos y cuatro parches de arco; 190 segundos):
Qué dibujé: los cinco anillos olímpicos entrelazados sobre fondo blanco, en un lienzo cuadrado de 400×400. Son cinco circunferencias de radio 50 y trazo de 10 unidades, con los colores oficiales (azul, amarillo, negro, verde y rojo): azul, negro y rojo arriba, amarillo y verde abajo, desplazados medio paso y con una pequeña separación entre anillos vecinos, siguiendo las proporciones del emblema. Para que el entrelazado se vea real y no como simples círculos superpuestos, dibujé los anillos de izquierda a derecha (así en los cruces superiores el anillo de la derecha queda encima) y después pinté cuatro arcos cortos sobre los cruces inferiores para que ahí quede encima el anillo de la izquierda; de ese modo cada anillo pasa alternadamente por encima y por debajo de sus vecinos, como una cadena.

**es_olimpicos_2** (cinco círculos y cuatro `clipPath` rectangulares; 240 segundos):
Qué dibujé: los cinco anillos olímpicos sobre campo blanco, con los colores oficiales (azul, amarillo, negro, verde y rojo), tres arriba y dos abajo, en las proporciones del emblema (radio 50, trazo 10, separación 115 entre centros superiores y desplazamiento vertical de 55 para los inferiores). Los anillos están realmente entrelazados y no solo superpuestos: primero dibujo los cinco círculos completos en orden de izquierda a derecha, y después vuelvo a pintar cuatro de ellos recortados con clipPath rectangulares, de modo que en cada cruce superior el anillo de la izquierda pasa por encima y en cada cruce inferior pasa por debajo, como una cadena. Los límites de los recortes (x = 142,5, 200 y 257,5; y = 197) caen en zonas donde no coinciden dos anillos, así que no quedan bordes visibles.

**es_olimpicos_3** (cinco círculos y cuatro `clipPath` en franja, con `<use>`; 264 segundos):
Qué dibujé: los cinco anillos olímpicos sobre fondo blanco, centrados en el lienzo, con los colores oficiales (azul, amarillo, negro, verde y rojo), tres arriba y dos abajo, con las proporciones clásicas: el borde superior de los anillos de abajo llega a la altura del centro de los de arriba, y cada inferior queda a mitad de camino entre dos superiores. Los anillos están realmente entrelazados, no solo superpuestos: se dibujan de izquierda a derecha (así el de la derecha queda encima en el cruce de abajo) y después se vuelve a pintar un tramo de cada anillo izquierdo, recortado con un clipPath a una franja alrededor del cruce de arriba, de modo que en cada par el de la izquierda pasa por encima en el cruce superior y por debajo en el inferior, que es el patrón alternado del símbolo oficial.
