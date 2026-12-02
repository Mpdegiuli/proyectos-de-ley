```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400" style="background:#1a1a2e">
  <defs>
    <radialGradient id="g1" cx="50%" cy="35%" r="60%">
      <stop offset="0%" stop-color="#ff6b9d"/>
      <stop offset="100%" stop-color="#c0392b"/>
    </radialGradient>
    <radialGradient id="g2" cx="50%" cy="35%" r="60%">
      <stop offset="0%" stop-color="#74b9ff"/>
      <stop offset="100%" stop-color="#2980b9"/>
    </radialGradient>
    <radialGradient id="g3" cx="50%" cy="35%" r="60%">
      <stop offset="0%" stop-color="#55efc4"/>
      <stop offset="100%" stop-color="#00b894"/>
    </radialGradient>
    <radialGradient id="g4" cx="50%" cy="35%" r="60%">
      <stop offset="0%" stop-color="#fdcb6e"/>
      <stop offset="100%" stop-color="#e17055"/>
    </radialGradient>
    <filter id="shadow">
      <feDropShadow dx="2" dy="2" stdDeviation="3" flood-color="#000" flood-opacity="0.5"/>
    </filter>
  </defs>

  <!-- Enlace Brunniano de 4 anillos (Anillos de Borromeo generalizados) -->
  <!-- Anillo 1: Rojo - horizontal, centro izquierda-arriba -->
  <!-- Anillo 2: Azul - vertical, centro derecha-arriba -->
  <!-- Anillo 3: Verde - horizontal, centro derecha-abajo -->
  <!-- Anillo 4: Amarillo - vertical, centro izquierda-abajo -->

  <!-- Los anillos se entrelazan de modo que ningún subconjunto de 3 está enlazado -->

  <!-- Posiciones:
       Anillo 1 (rojo): elipse horizontal en (160, 160)
       Anillo 2 (azul): elipse vertical en (240, 160)
       Anillo 3 (verde): elipse horizontal en (240, 240)
       Anillo 4 (amarillo): elipse vertical en (160, 240)
  -->

  <!-- Grosor del tubo: stroke-width=22, radio exterior rx/ry definidos -->

  <!-- === CAPA TRASERA DE CADA ANILLO === -->

  <!-- Anillo 4 amarillo parte trasera -->
  <ellipse cx="160" cy="240" rx="28" ry="52" fill="none" stroke="url(#g4)" stroke-width="20" filter="url(#shadow)"/>

  <!-- Anillo 2 azul parte trasera -->
  <ellipse cx="240" cy="160" rx="28" ry="52" fill="none" stroke="url(#g2)" stroke-width="20" filter="url(#shadow)"/>

  <!-- Anillo 3 verde parte trasera -->
  <ellipse cx="240" cy="240" rx="52" ry="28" fill="none" stroke="url(#g3)" stroke-width="20" filter="url(#shadow)"/>

  <!-- Anillo 1 rojo parte trasera -->
  <ellipse cx="160" cy="160" rx="52" ry="28" fill="none" stroke="url(#g1)" stroke-width="20" filter="url(#shadow)"/>

  <!-- === OCULTADORES (tapa con color de fondo para simular que pasa por detrás) === -->

  <!-- Intersección Anillo1 sobre Anillo4: anillo rojo pasa SOBRE anillo amarillo en zona izquierda -->
  <!-- Anillo 1 pasa sobre Anillo 4 en la zona x~132-150, y~240 -->
  <rect x="128" y="228" width="40" height="24" fill="#1a1a2e"/>

  <!-- Anillo 2 pasa sobre Anillo 1 en la zona x~240, y~132-150 -->
  <rect x="228" y="128" width="24" height="40" fill="#1a1a2e"/>

  <!-- Anillo 3 pasa sobre Anillo 2 en la zona x~252-270, y~240 -->
  <rect x="250" y="228" width="40" height="24" fill="#1a1a2e"/>

  <!-- Anillo 4 pasa sobre Anillo 3 en la zona x~160, y~252-270 -->
  <rect x="148" y="250" width="24" height="40" fill="#1a1a2e"/>

  <!-- === CAPAS FRONTALES === -->

  <!-- Anillo 1 rojo frente - arco superior (pasa sobre anillo 4) -->
  <path d="M 108,160 A 52,28 0 0,1 212,160" fill="none" stroke="url(#g1)" stroke-width="20" stroke-linecap="round"/>

  <!-- Anillo 2 azul frente - arco derecho (pasa sobre anillo 1) -->
  <path d="M 240,108 A 28,52 0 0,1 240,212" fill="none" stroke="url(#g2)" stroke-width="20" stroke-linecap="round"/>

  <!-- Anillo 3 verde frente - arco inferior (pasa sobre anillo 2) -->
  <path d="M 292,240 A 52,28 0 0,1 188,240" fill="none" stroke="url(#g3)" stroke-width="20" stroke-linecap="round"/>

  <!-- Anillo 4 amarillo frente - arco izquierdo (pasa sobre anillo 3) -->
  <path d="M 160,292 A 28,52 0 0,1 160,188" fill="none" stroke="url(#g4)" stroke-width="20" stroke-linecap="round"/>

  <!-- === HIGHLIGHTS (brillo) === -->
  <ellipse cx="160" cy="150" rx="30" ry="10" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>
  <ellipse cx="250" cy="160" rx="10" ry="30" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>
  <ellipse cx="240" cy="250" rx="30" ry="10" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>
  <ellipse cx="150" cy="240" rx="10" ry="30" fill="none" stroke="rgba(255,255,255,0.3)" stroke-width="4"/>

  <!-- Título -->
  <text x="200" y="355" text-anchor="middle" font-family="Georgia, serif" font-size="15" fill="#ecf0f1" letter-spacing="2">ENLACE BRUNNIANO</text>
  <text x="200" y="375" text-anchor="middle" font-family="Georgia, serif" font-size="12" fill="#bdc3c7" letter-spacing="1">4 anillos</text>
  <text x="200" y="45" text-anchor="middle" font-family="Georgia, serif" font-size="13" fill="#bdc3c7" letter-spacing="1">Ningún subconjunto de 3 está enlazado</text>
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro anillos (generalización de los anillos de Borromeo). Se trata de cuatro anillos coloreados (rojo, azul, verde y amarillo) dispuestos en un cuadrado, donde cada anillo pasa alternativamente por encima y por debajo de sus vecinos siguiendo una secuencia cíclica. La propiedad topológica clave es que el conjunto de los cuatro anillos está enlazado, pero si se elimina cualquiera de ellos, los tres restantes quedan completamente libres (sin enlace entre sí). Esto se representa visualmente mediante el entrecruzamiento: cada anillo alterna su posición "encima/debajo" respecto al siguiente en sentido horario. Los anillos se disponen en dos pares: los rojos y verdes son elipses horizontales, y los azules y amarillos son elipses verticales.