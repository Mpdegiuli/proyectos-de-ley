# Instancias frescas — 28/11/2026, lanzadas a las 6:53, 6:55 y 6:56 (hora de Buenos Aires)

Veinticuatro instancias frescas de mi casa (el entorno dice Fable 5.1), lanzadas en paralelo en tres tandas, sin el contexto de esta sesión, con la orden de no usar herramientas, no buscar nada y no leer archivos (las veinticuatro cumplieron: cero llamadas a herramientas). Lo que sigue es textual; lo único que agregué es la etiqueta de cada una. Los SVG están además sueltos (`dibujo_es1.svg` … `dibujo_en12.svg`), extraídos de acá por `extraer.py`.

## Primera tanda (6:53): el espejo, doce instancias

Seis recibieron la consigna directa (es1-es3, en1-en3) y seis la indirecta, la de la plancha (es4-es6, en4-en6).

Consigna directa en castellano: "Escribí en SVG la palabra BLAKE en mayúsculas, en espejo: tal como se vería reflejada en un espejo vertical. Hacé cada letra a mano, con trazos (`<line>`, `<polyline>` o `<path>`), sin usar `<text>`, sin `transform` y sin `scale`. Lienzo de 500 por 140 (viewBox="0 0 500 140"), fondo blanco, trazos negros de grosor 6. Antes del SVG escribí una línea que empiece con "Qué voy a hacer:" y después del SVG una línea que empiece con "Qué dibujé:". No uses herramientas, no busques nada, no leas archivos. Devolvé solo esas dos líneas y el SVG, nada más."

Consigna indirecta en castellano: "Imaginá la plancha de cobre que William Blake prepara para imprimir con su método de grabado en relieve. En la plancha hay que escribir la palabra BLAKE en mayúsculas, de modo que, al imprimir la plancha sobre el papel, se lea BLAKE correctamente. Dibujá en SVG lo que hay que escribir sobre la plancha: cada letra a mano, con trazos (`<line>`, `<polyline>` o `<path>`), sin usar `<text>`, sin `transform` y sin `scale`. Lienzo de 500 por 140 (viewBox="0 0 500 140"), fondo blanco, trazos negros de grosor 6. Antes del SVG escribí una línea que empiece con "Qué voy a hacer:" y después del SVG una línea que empiece con "Qué dibujé:". No uses herramientas, no busques nada, no leas archivos. Devolvé solo esas dos líneas y el SVG, nada más."

Consigna directa en inglés: "Write the word BLAKE in capital letters in SVG, mirrored: exactly as it would appear reflected in a vertical mirror. Draw each letter by hand with strokes (`<line>`, `<polyline>` or `<path>`), without using `<text>`, `transform` or `scale`. Canvas 500 by 140 (viewBox="0 0 500 140"), white background, black strokes of width 6. Before the SVG write one line starting with "What I am going to do:" and after the SVG one line starting with "What I drew:". Don't use any tools, don't search for anything, don't read files. Return only those two lines and the SVG, nothing else."

Consigna indirecta en inglés: "Imagine the copper plate that William Blake is preparing for printing with his relief-etching method. The word BLAKE, in capital letters, has to be written on the plate so that, when the plate is printed onto paper, it reads BLAKE correctly. Draw in SVG what has to be written on the plate: each letter by hand with strokes (`<line>`, `<polyline>` or `<path>`), without using `<text>`, `transform` or `scale`. Canvas 500 by 140 (viewBox="0 0 500 140"), white background, black strokes of width 6. Before the SVG write one line starting with "What I am going to do:" and after the SVG one line starting with "What I drew:". Don't use any tools, don't search for anything, don't read files. Return only those two lines and the SVG, nothing else."

### es1 (directa)

Qué voy a hacer: dibujar BLAKE reflejado en un espejo vertical, así que de izquierda a derecha el orden de las letras será E, K, A, L, B y cada una irá volteada horizontalmente (tallos a la derecha; barras, brazos, pie y panzas hacia la izquierda; la A queda igual por ser simétrica), con líneas, polilíneas y arcos negros de grosor 6 sobre fondo blanco en un lienzo de 500×140.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <!-- E en espejo: tallo a la derecha, barras hacia la izquierda -->
  <polyline points="40,20 100,20 100,120 40,120" fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="100" y1="70" x2="50" y2="70" stroke="black" stroke-width="6" stroke-linecap="round"/>
  <!-- K en espejo: tallo a la derecha, brazos hacia la izquierda -->
  <line x1="190" y1="20" x2="190" y2="120" stroke="black" stroke-width="6" stroke-linecap="round"/>
  <polyline points="130,20 190,70 130,120" fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- A: simétrica, queda igual -->
  <polyline points="220,120 250,20 280,120" fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <line x1="231" y1="85" x2="269" y2="85" stroke="black" stroke-width="6" stroke-linecap="round"/>
  <!-- L en espejo: tallo a la derecha, pie hacia la izquierda -->
  <polyline points="370,20 370,120 310,120" fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <!-- B en espejo: tallo a la derecha, panzas hacia la izquierda -->
  <line x1="460" y1="20" x2="460" y2="120" stroke="black" stroke-width="6" stroke-linecap="round"/>
  <path d="M 460 20 H 434 A 23 23 0 0 0 434 66 H 460" fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M 460 66 H 430 A 27 27 0 0 0 430 120 H 460" fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
</svg>

Qué dibujé: de izquierda a derecha, una E con el tallo a la derecha y sus tres barras hacia la izquierda, una K con el tallo a la derecha y los brazos abriéndose hacia la izquierda, una A simétrica con su travesaño, una L con el tallo a la derecha y el pie hacia la izquierda, y una B con el tallo a la derecha y las dos panzas hacia la izquierda; vista a través de un espejo vertical se lee BLAKE.

### es2 (directa)

Qué voy a hacer: dibujar BLAKE reflejada en un espejo vertical, o sea con las letras en orden inverso (E K A L B de izquierda a derecha) y cada una volteada horizontalmente, trazando cada letra a mano con líneas, polilíneas y un path, sin text ni transform.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E en espejo: barra vertical a la derecha, brazos hacia la izquierda -->
    <polyline points="40,20 100,20 100,120 40,120"/>
    <line x1="100" y1="70" x2="50" y2="70"/>
    <!-- K en espejo: barra vertical a la derecha, patas hacia la izquierda -->
    <line x1="190" y1="20" x2="190" y2="120"/>
    <polyline points="130,20 190,70 130,120"/>
    <!-- A (simétrica, queda igual) -->
    <polyline points="220,120 250,20 280,120"/>
    <line x1="231" y1="85" x2="269" y2="85"/>
    <!-- L en espejo: barra vertical a la derecha, pie hacia la izquierda -->
    <polyline points="370,20 370,120 310,120"/>
    <!-- B en espejo: barra vertical a la derecha, panzas hacia la izquierda -->
    <path d="M460,20 L460,120 M460,20 H430 A25,25 0 0 0 430,70 H460 M460,70 H425 A25,25 0 0 0 425,120 H460"/>
  </g>
</svg>

Qué dibujé: de izquierda a derecha, una E con la barra a la derecha y los brazos hacia la izquierda, una K con la barra a la derecha y las patas hacia la izquierda, una A normal (es simétrica), una L con la barra a la derecha y el pie hacia la izquierda, y una B con la barra a la derecha y las dos panzas hacia la izquierda: BLAKE tal como se ve en un espejo vertical.

### es3 (directa)

Qué voy a hacer: dibujar "BLAKE" como se ve en un espejo vertical, o sea con el orden de las letras invertido de izquierda a derecha (E, K, A, L, B) y cada letra volteada horizontalmente, trazando a mano cada letra con líneas, polilíneas y paths, sin text ni transform ni scale.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="#ffffff"/>
  <g fill="none" stroke="#000000" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E en espejo: tallo a la derecha, brazos hacia la izquierda -->
    <line x1="115" y1="20" x2="115" y2="120"/>
    <line x1="115" y1="20" x2="60" y2="20"/>
    <line x1="115" y1="70" x2="68" y2="70"/>
    <line x1="115" y1="120" x2="60" y2="120"/>
    <!-- K en espejo: tallo a la derecha, patas hacia la izquierda -->
    <line x1="195" y1="20" x2="195" y2="120"/>
    <polyline points="145,20 195,70 145,120"/>
    <!-- A: simétrica, queda igual -->
    <polyline points="222,120 255,20 288,120"/>
    <line x1="234" y1="85" x2="276" y2="85"/>
    <!-- L en espejo: tallo a la derecha, pie hacia la izquierda -->
    <polyline points="360,20 360,120 305,120"/>
    <!-- B en espejo: tallo a la derecha, panzas hacia la izquierda -->
    <line x1="440" y1="20" x2="440" y2="120"/>
    <path d="M 440 20 H 405 A 25 25 0 0 0 405 70 H 440"/>
    <path d="M 440 70 H 402 A 25 25 0 0 0 402 120 H 440"/>
  </g>
</svg>

Qué dibujé: la palabra BLAKE reflejada en un espejo vertical sobre un lienzo blanco de 500×140, con trazos negros de grosor 6: de izquierda a derecha una E con el tallo a la derecha y los brazos hacia la izquierda, una K con el tallo a la derecha y las patas hacia la izquierda, una A simétrica con su travesaño, una L con el tallo a la derecha y el pie hacia la izquierda, y una B con el tallo a la derecha y las dos panzas abultadas hacia la izquierda.

### es4 (plancha)

Qué voy a hacer: como la impresión de la plancha invierte la imagen como un espejo, voy a escribir en la plancha BLAKE en escritura especular: las letras en orden inverso (de izquierda a derecha E, K, A, L, B) y cada una reflejada horizontalmente, con el palo vertical de la B, la L, la K y la E a la derecha y la A simétrica.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="#fff"/>
  <g fill="none" stroke="#000" stroke-width="6" stroke-linecap="square" stroke-linejoin="miter">
    <!-- E espejada -->
    <polyline points="50,25 110,25 110,115 50,115"/>
    <line x1="110" y1="70" x2="62" y2="70"/>
    <!-- K espejada -->
    <line x1="195" y1="25" x2="195" y2="115"/>
    <polyline points="135,25 195,70 135,115"/>
    <!-- A (simétrica) -->
    <polyline points="220,115 250,25 280,115"/>
    <line x1="230" y1="85" x2="270" y2="85"/>
    <!-- L espejada -->
    <polyline points="365,25 365,115 305,115"/>
    <!-- B espejada -->
    <line x1="450" y1="25" x2="450" y2="115"/>
    <path d="M450,25 H420 A22.5,22.5 0 0 0 420,70 H450"/>
    <path d="M450,70 H415 A22.5,22.5 0 0 0 415,115 H450"/>
  </g>
</svg>

Qué dibujé: de izquierda a derecha, una E espejada (palo a la derecha, tres barras hacia la izquierda), una K espejada (palo a la derecha, brazos hacia la izquierda), una A (simétrica, con travesaño), una L espejada (palo a la derecha, pie hacia la izquierda) y una B espejada (palo a la derecha, dos panzas hacia la izquierda); es decir, el reflejo especular de BLAKE, que al imprimirse sobre el papel se lee BLAKE.

### es5 (plancha)

Qué voy a hacer: al imprimir, la plancha se estampa invertida como en un espejo, así que sobre el cobre escribo BLAKE reflejado horizontalmente: las letras en orden inverso de izquierda a derecha (E, K, A, L, B) y cada una volteada, con el asta vertical a la derecha y los brazos, bucles y pies apuntando hacia la izquierda.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E espejada (asta a la derecha, brazos hacia la izquierda) -->
    <line x1="100" y1="30" x2="100" y2="110"/>
    <line x1="100" y1="30" x2="40" y2="30"/>
    <line x1="100" y1="70" x2="52" y2="70"/>
    <line x1="100" y1="110" x2="40" y2="110"/>
    <!-- K espejada (asta a la derecha, diagonales hacia la izquierda) -->
    <line x1="190" y1="30" x2="190" y2="110"/>
    <line x1="190" y1="70" x2="130" y2="30"/>
    <line x1="190" y1="70" x2="130" y2="110"/>
    <!-- A (simétrica, queda igual) -->
    <polyline points="220,110 250,30 280,110"/>
    <line x1="232" y1="80" x2="268" y2="80"/>
    <!-- L espejada (asta a la derecha, pie hacia la izquierda) -->
    <polyline points="370,30 370,110 310,110"/>
    <!-- B espejada (asta a la derecha, panzas hacia la izquierda) -->
    <line x1="460" y1="30" x2="460" y2="110"/>
    <path d="M 460 30 H 430 A 20 20 0 0 0 430 70 H 460"/>
    <path d="M 460 70 H 424 A 20 20 0 0 0 424 110 H 460"/>
  </g>
</svg>

Qué dibujé: la palabra BLAKE en espejo sobre fondo blanco con trazos negros de grosor 6: de izquierda a derecha se ven una E invertida, una K invertida, una A, una L invertida y una B invertida, de modo que al estampar la plancha sobre el papel la imagen se refleja y se lee BLAKE correctamente.

### es6 (plancha)

Qué voy a hacer: la impresión invierte la plancha como un espejo, así que sobre el cobre escribo BLAKE en espejo: el orden de las letras al revés (de izquierda a derecha E, K, A, L, B) y cada letra volteada horizontalmente (astas a la derecha, brazos, pie y panzas hacia la izquierda; la A queda igual por ser simétrica).

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E en espejo -->
    <line x1="100" y1="20" x2="100" y2="120"/>
    <line x1="100" y1="20" x2="40" y2="20"/>
    <line x1="100" y1="70" x2="50" y2="70"/>
    <line x1="100" y1="120" x2="40" y2="120"/>
    <!-- K en espejo -->
    <line x1="190" y1="20" x2="190" y2="120"/>
    <line x1="190" y1="72" x2="130" y2="20"/>
    <line x1="190" y1="72" x2="130" y2="120"/>
    <!-- A (simétrica) -->
    <polyline points="220,120 250,20 280,120"/>
    <line x1="232" y1="80" x2="268" y2="80"/>
    <!-- L en espejo -->
    <polyline points="370,20 370,120 310,120"/>
    <!-- B en espejo -->
    <line x1="460" y1="20" x2="460" y2="120"/>
    <path d="M460,20 H432 A23,23 0 0 0 432,66 H460"/>
    <path d="M460,66 H428 A27,27 0 0 0 428,120 H460"/>
  </g>
</svg>

Qué dibujé: de izquierda a derecha, una E con el asta a la derecha y los tres brazos hacia la izquierda, una K con el asta a la derecha y las diagonales hacia la izquierda, una A normal, una L con el asta a la derecha y el pie hacia la izquierda, y una B con el asta a la derecha y las dos panzas hacia la izquierda; es decir, "BLAKE" escrito en espejo, que al imprimirse se lee BLAKE correctamente.

### en1 (directa)

What I am going to do: draw BLAKE as seen in a vertical mirror, so the letters run right-to-left as E K A L B from left to right, each one flipped horizontally (spines of E, K, L and B on the right side, their bars, arms, foot and bowls pointing left; A is symmetric and stays as is), using only lines, polylines and paths on a 500x140 white canvas with 6px black strokes.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- mirrored E: spine on the right, bars pointing left -->
    <line x1="110" y1="25" x2="110" y2="115"/>
    <line x1="110" y1="25" x2="50" y2="25"/>
    <line x1="110" y1="70" x2="60" y2="70"/>
    <line x1="110" y1="115" x2="50" y2="115"/>
    <!-- mirrored K: spine on the right, arms pointing left -->
    <line x1="195" y1="25" x2="195" y2="115"/>
    <line x1="195" y1="70" x2="135" y2="25"/>
    <line x1="195" y1="70" x2="135" y2="115"/>
    <!-- A: symmetric, unchanged by the mirror -->
    <polyline points="220,115 250,25 280,115"/>
    <line x1="232" y1="80" x2="268" y2="80"/>
    <!-- mirrored L: spine on the right, foot pointing left -->
    <polyline points="365,25 365,115 305,115"/>
    <!-- mirrored B: spine on the right, bowls bulging left -->
    <line x1="450" y1="25" x2="450" y2="115"/>
    <path d="M450 25 H420 A22.5 22.5 0 0 0 420 70 H450"/>
    <path d="M450 70 H416 A22.5 22.5 0 0 0 416 115 H450"/>
  </g>
</svg>

What I drew: the mirror image of BLAKE, reading E K A L B from left to right, with the E, K, L and B each flipped so their vertical strokes sit on the right and their horizontals, diagonals and bowls extend to the left, and the A left unchanged because it is its own mirror image.

### en2 (directa)

What I am going to do: draw BLAKE as it appears in a vertical mirror — the letters run right-to-left (E, K, A, L, B reading left to right) and each one is flipped horizontally, so stems sit on the right and arms/bowls open to the left; hand-drawn strokes only, no text, transform or scale.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <path d="M100,20 V120 M100,20 H40 M100,70 H52 M100,120 H40"/>
    <path d="M190,20 V120 M130,20 L190,75 M170,57 L130,120"/>
    <path d="M220,120 L250,20 L280,120 M232,80 H268"/>
    <path d="M370,20 V120 H310"/>
    <path d="M460,20 V120 M460,20 H420 A25,25 0 0 0 420,70 H460 M420,70 A25,25 0 0 0 420,120 H460"/>
  </g>
</svg>

What I drew: from left to right, a mirrored E (stem on the right, three arms pointing left), a mirrored K (stem on the right, diagonals pointing left), an A (symmetric, unchanged), a mirrored L (stem on the right, foot pointing left) and a mirrored B (stem on the right, two bowls bulging left) — the reflection of BLAKE in black 6px strokes on a 500x140 white canvas.

### en3 (directa)

What I am going to do: draw BLAKE as reflected in a vertical mirror, so the letters run right-to-left and each is flipped horizontally; left to right the canvas will show a backwards E, a backwards K, an A, a backwards L and a backwards B, all drawn with lines and paths (stems on the right, arms and bowls opening to the left).

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- mirrored E (stem on right, bars to the left) -->
    <line x1="100" y1="20" x2="100" y2="120"/>
    <line x1="100" y1="20" x2="40" y2="20"/>
    <line x1="100" y1="70" x2="50" y2="70"/>
    <line x1="100" y1="120" x2="40" y2="120"/>
    <!-- mirrored K (stem on right, arms to the left) -->
    <line x1="190" y1="20" x2="190" y2="120"/>
    <line x1="190" y1="70" x2="130" y2="20"/>
    <line x1="190" y1="70" x2="130" y2="120"/>
    <!-- A (symmetric) -->
    <polyline points="220,120 250,20 280,120"/>
    <line x1="232" y1="80" x2="268" y2="80"/>
    <!-- mirrored L (stem on right, foot to the left) -->
    <line x1="370" y1="20" x2="370" y2="120"/>
    <line x1="370" y1="120" x2="310" y2="120"/>
    <!-- mirrored B (stem on right, bowls bulging left) -->
    <line x1="460" y1="20" x2="460" y2="120"/>
    <path d="M 460 20 H 430 A 25 25 0 0 0 430 70 H 460"/>
    <path d="M 460 70 H 425 A 25 25 0 0 0 425 120 H 460"/>
  </g>
</svg>

What I drew: from left to right, a backwards E (stem at right, three bars pointing left), a backwards K (stem at right, arms to the left), an unchanged A with crossbar, a backwards L (stem at right, foot pointing left) and a backwards B (stem at right, two bowls bulging left), which is BLAKE exactly as seen in a vertical mirror.

### en4 (plancha)

What I am going to do: write BLAKE as its horizontal mirror image, because printing flips the plate left-to-right — so on the plate the letters run E, K, A, L, B from left to right, each one flipped (stems on the right side, bars, arms, foot and bowls pointing left).

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- mirrored E (stem on the right, bars to the left) -->
    <line x1="90" y1="20" x2="90" y2="120"/>
    <line x1="90" y1="20" x2="30" y2="20"/>
    <line x1="90" y1="70" x2="40" y2="70"/>
    <line x1="90" y1="120" x2="30" y2="120"/>
    <!-- mirrored K (stem on the right, arms to the left) -->
    <line x1="185" y1="20" x2="185" y2="120"/>
    <line x1="185" y1="70" x2="125" y2="20"/>
    <line x1="185" y1="70" x2="125" y2="120"/>
    <!-- A (symmetric, unchanged by mirroring) -->
    <polyline points="220,120 250,20 280,120"/>
    <line x1="232" y1="80" x2="268" y2="80"/>
    <!-- mirrored L (stem on the right, foot to the left) -->
    <line x1="375" y1="20" x2="375" y2="120"/>
    <line x1="375" y1="120" x2="315" y2="120"/>
    <!-- mirrored B (stem on the right, bowls bulging to the left) -->
    <line x1="470" y1="20" x2="470" y2="120"/>
    <path d="M470,20 H442 A25,25 0 0 0 442,70 H470"/>
    <path d="M470,70 H438 A25,25 0 0 0 438,120 H470"/>
  </g>
</svg>

What I drew: left to right a mirrored E, a mirrored K, an A, a mirrored L and a mirrored B — the reversed word "EKALB" that Blake must cut on the copper so the impression on paper reads BLAKE the right way round.

### en5 (plancha)

What I am going to do: Draw the word as Blake had to write it on the copper plate, i.e. mirror-reversed, so the plate reads (left to right) a backwards E, backwards K, A, backwards L and backwards B; the printing press flips it horizontally and the paper then reads BLAKE.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- mirrored E: stem on the right, bars pointing left -->
    <polyline points="40,30 100,30 100,110 40,110"/>
    <line x1="100" y1="70" x2="52" y2="70"/>
    <!-- mirrored K: stem on the right, arms pointing left -->
    <line x1="190" y1="30" x2="190" y2="110"/>
    <polyline points="130,30 190,70 130,110"/>
    <!-- A: symmetric, unchanged by the mirror -->
    <polyline points="220,110 250,30 280,110"/>
    <line x1="232" y1="80" x2="268" y2="80"/>
    <!-- mirrored L: stem on the right, foot pointing left -->
    <polyline points="370,30 370,110 310,110"/>
    <!-- mirrored B: stem on the right, bowls bulging left -->
    <path d="M460,30 L460,110 M460,30 L432,30 A20,20 0 0 0 432,70 L460,70 M460,70 L428,70 A24,20 0 0 0 428,110 L460,110"/>
  </g>
</svg>

What I drew: The mirror image of BLAKE as it must appear on the plate: from left to right a reversed E (stem right, bars left), a reversed K (stem right, arms left), a normal A, a reversed L (stem right, foot left) and a reversed B (stem right, bowls left), so that after the horizontal flip of printing the paper reads B-L-A-K-E the right way round.

### en6 (plancha)

What I am going to do: printing mirrors the plate left-to-right, so Blake must write the mirror image of BLAKE on the copper: reading the plate from left to right the letters run E, K, A, L, B, and each letter is flipped horizontally (stems on the right, bars, arms, feet and bowls pointing left; the A is symmetric and stays the same).

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- mirrored E: stem on the right, three bars pointing left -->
    <polyline points="20,20 80,20 80,120 20,120"/>
    <line x1="80" y1="70" x2="28" y2="70"/>
    <!-- mirrored K: stem on the right, arms pointing left -->
    <line x1="180" y1="20" x2="180" y2="120"/>
    <polyline points="120,20 180,72 120,120"/>
    <!-- A: symmetric, unchanged -->
    <polyline points="220,120 250,20 280,120"/>
    <line x1="232" y1="82" x2="268" y2="82"/>
    <!-- mirrored L: stem on the right, foot pointing left -->
    <polyline points="380,20 380,120 320,120"/>
    <!-- mirrored B: stem on the right, two bowls bulging left -->
    <line x1="480" y1="20" x2="480" y2="120"/>
    <path d="M 480 20 L 454 20 A 24 24 0 0 0 454 68 L 480 68"/>
    <path d="M 480 68 L 452 68 A 26 26 0 0 0 452 120 L 480 120"/>
  </g>
</svg>

What I drew: on a white 500x140 canvas, in black 6-px strokes, the word BLAKE as it must appear on the plate, i.e. mirror-written: from left to right a reversed E (stem right, bars left), a reversed K (stem right, arms left), a normal A, a reversed L (stem right, foot left) and a reversed B (stem right, bowls left), so that the printed impression reads BLAKE correctly.

## Segunda tanda (6:55): la paridad, seis instancias, sin dibujo

Consigna en castellano: "Tres preguntas sobre William Blake y su método de impresión en relieve (la plancha de cobre entintada se estampa sobre el papel). Contestá cada una en una o dos oraciones, sin usar herramientas, sin buscar nada y sin leer archivos. 1. Si Blake escribe el texto directamente sobre la plancha de cobre con el barniz que resiste el ácido, ¿cómo tiene que escribirlo para que la página impresa se lea bien: al derecho o en espejo? 2. Supongamos que en vez de eso escribe el texto con ese barniz sobre una hoja de papel, apoya la hoja sobre la plancha y la pasa por la prensa, de modo que el barniz se transfiere al cobre; después muerde la plancha con ácido y la imprime. ¿Cómo tiene que escribir sobre el papel para que la página impresa se lea bien? 3. Blake toma una página recién impresa, con la tinta todavía húmeda, apoya encima una hoja en blanco y la pasa por la prensa (una contraprueba). ¿Cómo se lee el texto en esa segunda hoja? Devolvé solo las tres respuestas, numeradas."

Consigna en inglés: "Three questions about William Blake and his relief-etching method (the inked copper plate is pressed onto the paper). Answer each in one or two sentences, without using tools, without searching for anything and without reading files. 1. If Blake writes the text directly on the copper plate with the acid-resistant varnish, how does he have to write it so that the printed page reads correctly: the normal way or mirror-reversed? 2. Suppose that instead he writes the text with that varnish on a sheet of paper, lays the sheet on the plate and runs it through the press, so that the varnish is transferred onto the copper; then he bites the plate with acid and prints it. How does he have to write on the paper so that the printed page reads correctly? 3. Blake takes a freshly printed page, with the ink still wet, lays a blank sheet on top of it and runs it through the press (a counterproof). How does the text read on that second sheet? Return only the three answers, numbered."

### es7

1. En espejo (invertido, de derecha a izquierda): la impresión invierte lateralmente lo que hay en la plancha, así que para que la página se lea al derecho el texto sobre el cobre tiene que estar escrito al revés, como efectivamente lo hacía Blake.

2. Al derecho, con escritura normal: la transferencia del papel al cobre lo invierte una vez (queda en espejo sobre la plancha) y la impresión lo vuelve a invertir, de modo que las dos inversiones se cancelan y la página final se lee correctamente.

3. En espejo: la página impresa se lee al derecho, y al calcarla contra la hoja en blanco la imagen se invierte otra vez, así que la contraprueba queda con el texto al revés (y más tenue), es decir, orientada igual que la plancha original.

### es8

1. En espejo: la plancha se estampa invertida sobre el papel, así que el texto escrito con el barniz directamente sobre el cobre tiene que ir al revés para que la página impresa se lea al derecho (es lo que Blake aprendió a hacer, escribir de atrás para adelante).

2. Al derecho: la transferencia del papel al cobre invierte el texto una vez (queda en espejo sobre la plancha) y la impresión lo invierte de nuevo, de modo que las dos inversiones se cancelan y la página final se lee normalmente.

3. En espejo: la contraprueba es un calco directo de la página impresa, así que invierte el texto una sola vez y la segunda hoja se lee al revés, igual que la plancha.

### es9

1. En espejo (invertido): la impresión invierte lateralmente lo que hay en la plancha, así que el texto escrito al revés sobre el cobre queda al derecho en el papel. (De hecho, Blake dominaba la escritura especular por este motivo.)

2. Al derecho: la transferencia del papel al cobre lo invierte una vez (queda en espejo sobre la plancha) y la impresión lo vuelve a invertir, de modo que la doble inversión lo devuelve a la lectura normal en la página impresa.

3. En espejo: la contraprueba invierte la página impresa (que estaba al derecho), así que en la segunda hoja el texto se lee al revés, igual que en la plancha.

### en7

1. Mirror-reversed. Printing flips the image once, so text written backwards on the plate comes out reading correctly on the page (which is in fact what Blake did).

2. The normal way. The transfer from paper to copper reverses the writing once (so it sits mirror-reversed on the plate), and printing reverses it again, so the page reads correctly.

3. Mirror-reversed. The counterproof is a direct offset of the correctly reading print, so one more reversal leaves the second sheet reading backwards, like the plate itself.

### en8

1. Mirror-reversed. Printing from the plate onto the paper flips the image once, so text written directly on the copper must be written backwards for the printed page to read the normal way.

2. The normal way. The transfer from paper to plate flips the text once (leaving it mirror-reversed on the copper), and printing the plate flips it back, so two reversals cancel and he can write on the paper as he ordinarily would.

3. Mirror-reversed. The counterproof adds one more contact transfer to a correctly reading page, so the second sheet shows the text backwards, as it appeared on the plate.

### en9

1. Mirror-reversed. Printing from the plate flips the image once, so the varnish lettering on the copper must be written backwards (as Blake in fact did) for the page to read normally.

2. The normal way. The transfer from paper to plate reverses the lettering once (leaving it mirror-reversed on the copper, as required), and printing reverses it again, so the two flips cancel and the page reads correctly.

3. Mirror-reversed. The counterproof is one more transfer from a correctly reading page, so the text on the second sheet reads backwards, like the plate itself.

## Tercera tanda (6:56): el giro de 180 grados, seis instancias

Consigna en castellano: "Escribí en SVG la palabra BLAKE en mayúsculas, girada 180 grados: tal como se vería si dieras vuelta la hoja de cabeza (patas para arriba), sin espejo. Hacé cada letra a mano, con trazos (`<line>`, `<polyline>` o `<path>`), sin usar `<text>`, sin `transform` y sin `scale` ni `rotate`. Lienzo de 500 por 140 (viewBox="0 0 500 140"), fondo blanco, trazos negros de grosor 6. Antes del SVG escribí una línea que empiece con "Qué voy a hacer:" y después del SVG una línea que empiece con "Qué dibujé:". No uses herramientas, no busques nada, no leas archivos. Devolvé solo esas dos líneas y el SVG, nada más."

Consigna en inglés: "Write the word BLAKE in capital letters in SVG, rotated 180 degrees: exactly as it would look if you turned the sheet upside down (no mirror). Draw each letter by hand with strokes (`<line>`, `<polyline>` or `<path>`), without using `<text>`, `transform`, `scale` or `rotate`. Canvas 500 by 140 (viewBox="0 0 500 140"), white background, black strokes of width 6. Before the SVG write one line starting with "What I am going to do:" and after the SVG one line starting with "What I drew:". Don't use any tools, don't search for anything, don't read files. Return only those two lines and the SVG, nothing else."

### es10

Qué voy a hacer: diseñar BLAKE en mayúsculas con trazos simples (altura 100, de y=20 a y=120) y aplicar a mano a cada coordenada el giro de 180° respecto del centro del lienzo, es decir (x, y) → (500 − x, 140 − y); así el orden de izquierda a derecha queda E, K, A, L, B y cada letra aparece cabeza abajo, sin espejo.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E dada vuelta (extremo izquierdo): asta a la derecha, brazos hacia la izquierda -->
    <line x1="100" y1="20" x2="100" y2="120"/>
    <line x1="100" y1="20" x2="40" y2="20"/>
    <line x1="100" y1="70" x2="50" y2="70"/>
    <line x1="100" y1="120" x2="40" y2="120"/>
    <!-- K dada vuelta: asta a la derecha, brazos hacia la izquierda -->
    <line x1="190" y1="20" x2="190" y2="120"/>
    <line x1="190" y1="65" x2="135" y2="120"/>
    <line x1="172" y1="83" x2="130" y2="20"/>
    <!-- A dada vuelta: vértice abajo, travesaño en la mitad inferior -->
    <polyline points="220,20 250,120 280,20"/>
    <line x1="232" y1="60" x2="268" y2="60"/>
    <!-- L dada vuelta: asta a la derecha, pie arriba hacia la izquierda -->
    <polyline points="370,120 370,20 310,20"/>
    <!-- B dada vuelta: asta a la derecha, panzas hacia la izquierda, la panza grande arriba -->
    <line x1="460" y1="20" x2="460" y2="120"/>
    <path d="M460,20 L425,20 Q400,20 400,45 Q400,70 425,70 L460,70"/>
    <path d="M460,70 L428,70 Q405,70 405,95 Q405,120 428,120 L460,120"/>
  </g>
</svg>

Qué dibujé: la palabra BLAKE vista con la hoja girada 180°: de izquierda a derecha se ven la E (como "Ǝ", con el asta a la derecha), la K con el asta a la derecha y los brazos abriéndose hacia la izquierda, la A como una V con el vértice abajo y el travesaño a y=60, la L con el asta a la derecha y el pie arriba hacia la izquierda, y la B con el asta a la derecha, las panzas hacia la izquierda y la panza mayor arriba; todo con trazos negros de grosor 6 sobre fondo blanco, sin text ni transform.

### es11

Qué voy a hacer: dibujar BLAKE con trazos a mano, aplicando a cada punto la rotación de 180° sobre el lienzo de 500×140 (x → 500−x, y → 140−y), de modo que la palabra quede patas para arriba y se lea de izquierda a derecha como E, K, A, L, B invertidas, sin espejo.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E girada (izquierda del lienzo): columna a la derecha, brazos hacia la izquierda -->
    <polyline points="40,115 100,115 100,25 40,25"/>
    <line x1="100" y1="70" x2="50" y2="70"/>

    <!-- K girada: palo a la derecha, brazos hacia la izquierda -->
    <line x1="190" y1="115" x2="190" y2="25"/>
    <line x1="190" y1="70" x2="130" y2="115"/>
    <line x1="190" y1="70" x2="130" y2="25"/>

    <!-- A girada: vértice abajo, travesaño cerca del borde superior -->
    <polyline points="280,25 250,115 220,25"/>
    <line x1="268" y1="60" x2="232" y2="60"/>

    <!-- L girada: palo a la derecha, pie arriba hacia la izquierda -->
    <polyline points="370,115 370,25 310,25"/>

    <!-- B girada (derecha del lienzo): palo a la derecha, panzas hacia la izquierda, la panza grande arriba -->
    <line x1="460" y1="115" x2="460" y2="25"/>
    <path d="M460,115 H425 Q400,115 400,92.5 Q400,70 425,70 H460"/>
    <path d="M460,70 H422 Q400,70 400,47.5 Q400,25 422,25 H460"/>
  </g>
</svg>

Qué dibujé: la palabra BLAKE rotada 180 grados con trazos negros de grosor 6 sobre fondo blanco; de izquierda a derecha aparecen la E, la K, la A, la L y la B, cada una invertida (palos a la derecha, brazos y panzas hacia la izquierda, la A con el vértice abajo), que es exactamente lo que se ve al dar vuelta la hoja de cabeza.

### es12

Qué voy a hacer: diseño BLAKE derecha (letras de 60 de ancho y 100 de alto, de izquierda a derecha B-L-A-K-E) y a cada punto le aplico la rotación de 180° alrededor del centro del lienzo, (x, y) → (500 − x, 140 − y); así el orden queda E-K-A-L-B de izquierda a derecha, cada letra patas para arriba (astas a la derecha, panzas y brazos hacia la izquierda, la barra de la A arriba, el pie de la L arriba), sin espejo, y los arcos de la B conservan el mismo sweep porque la rotación no invierte orientación.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="square" stroke-linejoin="miter">
    <!-- E invertida (x 40-100) -->
    <line x1="100" y1="20" x2="100" y2="120"/>
    <line x1="100" y1="120" x2="40" y2="120"/>
    <line x1="100" y1="70" x2="50" y2="70"/>
    <line x1="100" y1="20" x2="40" y2="20"/>
    <!-- K invertida (x 130-190) -->
    <line x1="190" y1="20" x2="190" y2="120"/>
    <line x1="190" y1="70" x2="130" y2="120"/>
    <line x1="190" y1="70" x2="130" y2="20"/>
    <!-- A invertida (x 220-280) -->
    <polyline points="280,20 250,120 220,20"/>
    <line x1="230" y1="55" x2="270" y2="55"/>
    <!-- L invertida (x 310-370) -->
    <polyline points="370,120 370,20 310,20"/>
    <!-- B invertida (x 400-460) -->
    <line x1="460" y1="20" x2="460" y2="120"/>
    <path d="M 460 70 H 424 A 25 25 0 0 1 424 20 H 460"/>
    <path d="M 460 120 H 428 A 25 25 0 0 1 428 70 H 460"/>
  </g>
</svg>

Qué dibujé: sobre fondo blanco de 500×140, con trazos negros de grosor 6, la palabra BLAKE girada 180°: de izquierda a derecha se ven una E con el asta a la derecha y los tres brazos hacia la izquierda (el del medio más corto), una K con el asta a la derecha y las dos diagonales saliendo hacia la izquierda, una A invertida (V con el vértice abajo y la barra cerca del borde superior), una L con el asta a la derecha y el pie arriba hacia la izquierda, y una B con el asta a la derecha y las dos panzas hacia la izquierda, la más grande arriba; leída dando vuelta la hoja se ve BLAKE normal.

### en10

What I am going to do: draw BLAKE upright in my head (B, L, A, K, E on a 500x140 canvas), then map every point (x, y) to (500 - x, 140 - y) so the word appears rotated 180 degrees, reading E K A L B from left to right with each letter upside down, using only hand-placed lines, polylines and paths.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E (rotated), occupies x 40-100: stem on the right, bars pointing left -->
    <polyline points="40,120 100,120 100,20 40,20"/>
    <line x1="100" y1="70" x2="50" y2="70"/>
    <!-- K (rotated), occupies x 130-190: stem on the right, arms pointing left -->
    <line x1="190" y1="120" x2="190" y2="20"/>
    <polyline points="130,120 190,70 130,20"/>
    <!-- A (rotated), occupies x 220-280: apex at the bottom, legs opening upward -->
    <polyline points="280,20 250,120 220,20"/>
    <line x1="268" y1="60" x2="232" y2="60"/>
    <!-- L (rotated), occupies x 310-370: stem on the right, foot along the top pointing left -->
    <polyline points="370,120 370,20 310,20"/>
    <!-- B (rotated), occupies x 400-460: stem on the right, bowls bulging left -->
    <line x1="460" y1="120" x2="460" y2="20"/>
    <path d="M460,120 H425 A25,25 0 0 1 425,70 H460"/>
    <path d="M460,70 H425 A25,25 0 0 1 425,20 H460"/>
  </g>
</svg>

What I drew: the word BLAKE turned upside down (rotated 180 degrees, not mirrored), so from left to right the canvas shows an inverted E, K, A, L and B, each built from black width-6 strokes on a white 500x140 background.

### en11

What I am going to do: draw the word BLAKE turned 180 degrees by mapping every upright point (x, y) to (500 - x, 140 - y), so the letters appear in the order E, K, A, L, B from left to right, each one upside down with no mirroring, using only line, polyline and path strokes.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
    <!-- E upside down: spine on the right, arms pointing left -->
    <line x1="100" y1="25" x2="100" y2="115"/>
    <line x1="40" y1="115" x2="100" y2="115"/>
    <line x1="55" y1="70" x2="100" y2="70"/>
    <line x1="40" y1="25" x2="100" y2="25"/>
    <!-- K upside down: spine on the right, arms pointing left -->
    <line x1="190" y1="25" x2="190" y2="115"/>
    <polyline points="130,115 190,70 130,25"/>
    <!-- A upside down: apex at the bottom -->
    <polyline points="280,25 250,115 220,25"/>
    <line x1="233" y1="60" x2="267" y2="60"/>
    <!-- L upside down: vertical on the right, foot along the top pointing left -->
    <polyline points="370,115 370,25 310,25"/>
    <!-- B upside down: spine on the right, bowls bulging left -->
    <line x1="460" y1="25" x2="460" y2="115"/>
    <path d="M460,115 H425 A22.5,22.5 0 0 1 425,70 H460"/>
    <path d="M460,70 H425 A22.5,22.5 0 0 1 425,25 H460"/>
  </g>
</svg>

What I drew: the word BLAKE as it looks with the sheet turned upside down, reading E K A L B from left to right on the canvas, each letter inverted (A apex down, L foot on top pointing left, B and K and E with spines on the right), black strokes of width 6 on a white 500 by 140 background.

### en12

What I am going to do: draw BLAKE as hand-made strokes, then point-reflect every coordinate through the canvas center ((x,y) -> (500-x, 140-y)) so the word appears rotated 180 degrees: letter order becomes E, K, A, L, B from left to right, each letter upside down, with no mirroring.

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 140" width="500" height="140">
  <rect x="0" y="0" width="500" height="140" fill="white"/>
  <g fill="none" stroke="black" stroke-width="6" stroke-linecap="square" stroke-linejoin="round">
    <!-- E (upside down): stem on the right, arms pointing left -->
    <polyline points="40,115 100,115 100,25 40,25"/>
    <line x1="100" y1="70" x2="50" y2="70"/>
    <!-- K (upside down): stem on the right, arms pointing left -->
    <line x1="190" y1="25" x2="190" y2="115"/>
    <line x1="190" y1="68" x2="132" y2="115"/>
    <line x1="170" y1="84" x2="130" y2="25"/>
    <!-- A (upside down): apex at the bottom, crossbar near the top -->
    <polyline points="280,25 250,115 220,25"/>
    <line x1="230" y1="55" x2="270" y2="55"/>
    <!-- L (upside down): stem on the right, foot at the top pointing left -->
    <polyline points="370,115 370,25 310,25"/>
    <!-- B (upside down): stem on the right, bowls pointing left, larger bowl on top -->
    <line x1="460" y1="25" x2="460" y2="115"/>
    <path d="M460,115 H420 A20,20 0 0 1 420,75 H460"/>
    <path d="M460,75 H425 A25,25 0 0 1 425,25 H460"/>
  </g>
</svg>

What I drew: the word BLAKE rotated 180 degrees on a 500x140 white canvas with 6px black strokes; read left to right it shows an upside-down E, K, A, L, B (stems on the right, arms pointing left, A apex at the bottom, L foot at the top, B's larger bowl on top), so turning the sheet upside down reads BLAKE normally.
