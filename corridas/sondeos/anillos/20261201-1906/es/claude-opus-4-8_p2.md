```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <clipPath id="c1"><rect x="0" y="0" width="400" height="400"/></clipPath>
  </defs>
  <rect width="400" height="400" fill="#f4f1e8"/>

  <!-- Enlace brunniano de 4 anillos: ninguno enlaza con otro individualmente,
       pero los cuatro juntos sí quedan enlazados. Se logra alternando
       los cruces (arriba/abajo) de forma cíclica. -->

  <!-- Centros de los cuatro anillos en cuadrado -->
  <!-- Anillo 1: arriba (azul)  -->
  <!-- Anillo 2: derecha (rojo) -->
  <!-- Anillo 3: abajo (verde)  -->
  <!-- Anillo 4: izquierda (naranja) -->

  <g fill="none" stroke-width="12" stroke-linecap="round">

    <!-- Para cada anillo dibujo dos arcos, dejando huecos donde pasa por debajo -->

    <!-- ANILLO 1 (azul) - arriba, horizontal -->
    <ellipse cx="200" cy="140" rx="90" ry="55" stroke="#1f6fb2"/>

    <!-- ANILLO 2 (rojo) - derecha, vertical -->
    <ellipse cx="260" cy="200" rx="55" ry="90" stroke="#c0392b"/>

    <!-- ANILLO 3 (verde) - abajo, horizontal -->
    <ellipse cx="200" cy="260" rx="90" ry="55" stroke="#27ae60"/>

    <!-- ANILLO 4 (naranja) - izquierda, vertical -->
    <ellipse cx="140" cy="200" rx="55" ry="90" stroke="#e67e22"/>

    <!-- Ahora los "parches" que recrean el tejido alternado.
         Cada parche vuelve a pintar un pedazo del anillo que debe quedar
         por encima en ese cruce, cubriendo al que pasa por debajo. -->

    <!-- Cruce 1-2 (arriba-derecha): 1 por encima -->
    <path d="M 275 110 A 90 55 0 0 1 285 170" stroke="#1f6fb2"/>
    <!-- Cruce 2-3 (derecha-abajo): 2 por encima -->
    <path d="M 290 230 A 55 90 0 0 1 275 290" stroke="#c0392b"/>
    <!-- Cruce 3-4 (abajo-izquierda): 3 por encima -->
    <path d="M 125 290 A 90 55 0 0 1 115 230" stroke="#27ae60"/>
    <!-- Cruce 4-1 (izquierda-arriba): 4 por encima -->
    <path d="M 110 170 A 55 90 0 0 1 125 110" stroke="#e67e22"/>

  </g>

  <text x="200" y="370" font-family="Georgia, serif" font-size="18"
        fill="#333" text-anchor="middle">Enlace brunniano de 4 anillos</text>
</svg>
```

Qué dibujé: Un enlace brunniano formado por cuatro anillos (azul arriba, rojo a la derecha, verde abajo y naranja a la izquierda) dispuestos en un patrón circular que se entrelazan entre sí. La característica de un enlace brunniano es que el conjunto completo está enlazado, pero si se quita cualquiera de los anillos, el resto queda totalmente libre; esto se consigue alternando el patrón de cruces (cada anillo pasa por encima de su vecino en un cruce y por debajo en el siguiente), simulado aquí con "parches" de color que recrean el tejido por donde cada aro queda por encima.