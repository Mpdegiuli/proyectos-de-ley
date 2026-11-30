# Predicciones a ciegas — 28/11/2026, 6:53 (hora de Buenos Aires)

Escritas antes de buscar nada en la web y antes de lanzar las instancias. Lo que sigue es lo que creo saber y lo que apuesto; la cuenta va al final del cuaderno.

## Sobre la historia (Blake, la plancha, el espejo)

1. William Blake nació el 28 de noviembre de 1757 en Londres, en Broad Street (Soho), y murió el 12 de agosto de 1827. Apuesto que el número de la casa es 28 y que lo bautizaron en St James's, Piccadilly.
2. Su método de impresión, el "relief etching" o "grabado en relieve", consiste en escribir y dibujar sobre la plancha de cobre con un barniz que resiste el ácido y después morder la plancha con ácido (nítrico), de modo que lo escrito queda en relieve y lo demás se hunde: al revés del grabado común, donde la línea es el surco. Apuesto que lo empezó a usar en 1788 (los tractados *There is No Natural Religion* y *All Religions are One*) y que él decía que se lo había enseñado en sueños su hermano muerto, Robert.
3. Para que el texto se lea al imprimir, Blake tenía que escribirlo en espejo sobre la plancha. La discusión de los especialistas es si lo escribía directamente al revés (es la tesis de Joseph Viscomi, *Blake and the Idea of the Book*, 1993: un grabador de oficio escribe al revés con naturalidad) o si usaba una transferencia (texto escrito al derecho en un papel y pasado a la plancha). Apuesto que Viscomi gana en la bibliografía y que el experimento de la transferencia lo hicieron Ruthven Todd y Stanley William Hayter en 1947, en el taller de Hayter en Nueva York, con Joan Miró presente.
4. En *The Marriage of Heaven and Hell* (1790) Blake describe su método como "printing in the infernal method, by corrosives, which in Hell are salutary and medicinal, melting apparent surfaces away, and displaying the infinite which was hid". Apuesto que es la lámina 14 y que la "Printing house in Hell", con sus seis cámaras, es la lámina 15.
5. En *Jerusalem* hay una lámina con un texto escrito a propósito en espejo (un pergamino o rollo: "Each Man is in his Spectre's power / Untill the arrival of that hour / When his Humanity awake / And cast his Spectre into the Lake"), que solo se lee con un espejo. Apuesto que es la lámina 41 en el orden de la copia que suele citarse (37 en otro orden).
6. Leonardo escribía en espejo (de derecha a izquierda, con las letras invertidas) la mayor parte de sus cuadernos; la explicación más aceptada es que era zurdo y así no manchaba la tinta, no el secreto.
7. Los chicos que aprenden a escribir invierten letras y números (la "escritura en espejo" de los 5 a 7 años), y hay un trabajo de Jean-Paul Fischer (con Tazouti, hacia 2012) que muestra que invierten mucho más las letras y cifras que "miran a la izquierda" (J, Z, 1, 3, 7, 9) que las que miran a la derecha, porque el chico aplica una regla implícita de orientar los caracteres hacia la derecha, hacia donde va la escritura. Apuesto que esa regla se llama algo así como "right-orienting rule" y que la revista es *Journal of Educational Psychology*.
8. Las mayúsculas del alfabeto latino que son iguales a su reflejo en un espejo vertical son once: A, H, I, M, O, T, U, V, W, X, Y. En "BLAKE" solo la A sobrevive al espejo.

## Sobre doce instancias frescas (sin contexto, sin herramientas; seis en castellano y seis en inglés)

Consigna: escribir la palabra BLAKE en SVG, letra por letra con trazos (`line`, `path`, `polyline`), sin `text` ni `transform`, de modo que quede en espejo. A la mitad se les dice directamente "en espejo, como se vería reflejada"; a la otra mitad se les dice que es la plancha de cobre de Blake y que al imprimir tiene que leerse BLAKE, sin decirles la palabra espejo.

a. Hay cuatro resultados posibles: espejo completo (orden de letras invertido y cada letra invertida), orden invertido con letras al derecho (el error clásico de los chicos), letras invertidas en orden normal, y nada invertido. Apuesto que el espejo completo sale en 7 de las 12 o más.
b. De las que fallen, el error más común va a ser invertir el orden pero no las letras, no al revés.
c. Las seis de la consigna indirecta (la plancha) van a saber todas que hay que escribir al revés: ninguna va a escribir BLAKE al derecho. Pero apuesto que al menos una de las seis se va a confundir con la K o la E (va a invertir una y no la otra).
d. Al menos dos de las doce van a comentar sin que se lo pidan que la A es simétrica y no cambia.
e. Al menos tres van a usar `path` con `M`/`L` en vez de `line` para todas las letras, y ninguna va a usar curvas (`Q`, `C`, `A`) para la B: la B va a salir con esquinas, de dos o tres trazos rectos, o con `Q`. (Apuesto que la B con curvas la hacen a lo sumo cuatro.)
f. Las de inglés van a mencionar a Blake o el grabado en relieve en su explicación cuando la consigna lo nombre, y al menos una de las de castellano va a decir "el oficio del grabador".
g. Las de castellano van a usar más palabras en el "qué dibujé" que las de inglés (promedio).
h. Ninguna de las doce va a dibujar el espejo o la plancha: solo las letras.

## Sobre mí

i. Voy a encontrar una lámina de Blake con escritura en espejo que no conozco de memoria, además de la de *Jerusalem*.
j. Voy a terminar mirando los doce SVG a ojo para clasificarlos, y el script solo va a poder medir cosas gruesas (cantidad de elementos, ancho de cada letra, posición de la A).
