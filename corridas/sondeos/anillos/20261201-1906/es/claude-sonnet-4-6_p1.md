```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <style>
      .ring { fill: none; stroke-width: 18; }
    </style>
    <!-- Masks for Brunnian link (Borromean-like but 4 rings) -->
    <!-- We'll use clip/mask tricks to show over/under crossings -->

    <!-- Ring 1: Red - horizontal top -->
    <mask id="m1a">
      <rect width="400" height="400" fill="white"/>
      <!-- hide where ring2 passes over ring1 -->
      <ellipse cx="200" cy="155" rx="38" ry="12" fill="black"/>
      <ellipse cx="200" cy="245" rx="38" ry="12" fill="black"/>
    </mask>
    <mask id="m1b">
      <rect width="400" height="400" fill="white"/>
      <ellipse cx="155" cy="200" rx="12" ry="38" fill="black"/>
      <ellipse cx="245" cy="200" rx="12" ry="38" fill="black"/>
    </mask>

    <mask id="m2a">
      <rect width="400" height="400" fill="white"/>
      <ellipse cx="200" cy="155" rx="38" ry="12" fill="black"/>
      <ellipse cx="200" cy="245" rx="38" ry="12" fill="black"/>
    </mask>
    <mask id="m2b">
      <rect width="400" height="400" fill="white"/>
      <ellipse cx="155" cy="200" rx="12" ry="38" fill="black"/>
      <ellipse cx="245" cy="200" rx="12" ry="38" fill="black"/>
    </mask>

    <mask id="mR">
      <rect width="400" height="400" fill="white"/>
      <!-- Block where blue goes over red -->
      <rect x="162" y="90" width="18" height="30" fill="black"/>
      <rect x="220" y="90" width="18" height="30" fill="black"/>
      <rect x="162" y="280" width="18" height="30" fill="black"/>
      <rect x="220" y="280" width="18" height="30" fill="black"/>
    </mask>
    <mask id="mB">
      <rect width="400" height="400" fill="white"/>
      <rect x="90" y="162" width="30" height="18" fill="black"/>
      <rect x="90" y="220" width="30" height="18" fill="black"/>
      <rect x="280" y="162" width="30" height="18" fill="black"/>
      <rect x="280" y="220" width="30" height="18" fill="black"/>
    </mask>
    <mask id="mG">
      <rect width="400" height="400" fill="white"/>
      <rect x="162" y="162" width="18" height="18" fill="black"/>
      <rect x="220" y="162" width="18" height="18" fill="black"/>
      <rect x="162" y="220" width="18" height="18" fill="black"/>
      <rect x="220" y="220" width="18" height="18" fill="black"/>
    </mask>
    <mask id="mY">
      <rect width="400" height="400" fill="white"/>
      <rect x="162" y="162" width="18" height="18" fill="black"/>
      <rect x="220" y="162" width="18" height="18" fill="black"/>
      <rect x="162" y="220" width="18" height="18" fill="black"/>
      <rect x="220" y="220" width="18" height="18" fill="black"/>
    </mask>
  </defs>

  <rect width="400" height="400" fill="#1a1a2e"/>

  <!-- Title -->
  <text x="200" y="30" text-anchor="middle" fill="#aaaacc" font-size="13" font-family="Georgia, serif">Anillos de Borromeo — 4 componentes</text>

  <!-- 
    Four rings arranged as a 4-component Brunnian link (like "Borromean rings" generalized).
    Layout: ring1=red (horizontal), ring2=blue (vertical), ring3=green (diagonal /), ring4=yellow (diagonal \)
    All centered at (200,200).
  -->

  <!-- RING 1: Red - ellipse tilted horizontally (wide) -->
  <!-- Drawn as: a wide horizontal ellipse -->
  <!-- Back portions first, then front -->

  <!-- Ring 1 RED: cx=200,cy=200, rx=90, ry=35, horizontal -->
  <!-- Ring 2 BLUE: cx=200,cy=200, rx=35, ry=90, vertical -->
  <!-- Ring 3 GREEN: rotated 45deg, rx=90, ry=35 -->
  <!-- Ring 4 YELLOW: rotated -45deg, rx=90, ry=35 -->

  <!-- Strategy: draw back halves, then interleave front halves to create crossings -->

  <!-- RED ring back (top arc) -->
  <path d="M 110,200 A 90,35 0 0 1 290,200" fill="none" stroke="#cc2200" stroke-width="18" opacity="0.9"/>

  <!-- BLUE ring back (left arc) -->
  <path d="M 200,110 A 35,90 0 0 0 200,290" fill="none" stroke="#0044cc" stroke-width="18" opacity="0.9"/>

  <!-- GREEN ring back (one half) -->
  <g transform="rotate(45,200,200)">
    <path d="M 110,200 A 90,35 0 0 1 290,200" fill="none" stroke="#00aa44" stroke-width="18" opacity="0.9"/>
  </g>

  <!-- YELLOW ring back (one half) -->
  <g transform="rotate(-45,200,200)">
    <path d="M 110,200 A 90,35 0 0 1 290,200" fill="none" stroke="#ccaa00" stroke-width="18" opacity="0.9"/>
  </g>

  <!-- RED ring front (bottom arc) - goes over blue and yellow -->
  <path d="M 110,200 A 90,35 0 0 0 290,200" fill="none" stroke="#cc2200" stroke-width="18" opacity="0.9"/>

  <!-- BLUE ring front (right arc) - goes over green and yellow -->
  <path d="M 200,110 A 35,90 0 0 1 200,290" fill="none" stroke="#0044cc" stroke-width="18" opacity="0.9"/>

  <!-- GREEN ring front (other half) - goes over red and yellow -->
  <g transform="rotate(45,200,200)">
    <path d="M 110,200 A 90,35 0 0 0 290,200" fill="none" stroke="#00aa44" stroke-width="18" opacity="0.9"/>
  </g>

  <!-- YELLOW ring front (other half) -->
  <g transform="rotate(-45,200,200)">
    <path d="M 110,200 A 90,35 0 0 0 290,200" fill="none" stroke="#ccaa00" stroke-width="18" opacity="0.9"/>
  </g>

  <!-- Cover crossings with background color to fake under/over -->
  <!-- Where RED goes under BLUE (left and right of center vertical) -->
  <rect x="161" y="188" width="22" height="24" fill="#1a1a2e"/>
  <rect x="217" y="188" width="22" height="24" fill="#1a1a2e"/>
  <!-- Redraw BLUE over those spots -->
  <path d="M 200,110 A 35,90 0 0 1 200,290" fill="none" stroke="#0044cc" stroke-width="18" opacity="0.9"
        clip-path="url(#cp1)"/>

  <!-- Where GREEN goes under YELLOW -->
  <g transform="rotate(45,200,200)">
    <rect x="161" y="188" width="22" height="24" fill="#1a1a2e"/>
    <rect x="217" y="188" width="22" height="24" fill="#1a1a2e"/>
  </g>

  <!-- Redraw YELLOW over GREEN crossings -->
  <g transform="rotate(-45,200,200)">
    <path d="M 110,200 A 90,35 0 0 0 290,200" fill="none" stroke="#ccaa00" stroke-width="18" opacity="0.9"/>
  </g>

  <!-- Legend -->
  <g transform="translate(20,350)">
    <circle cx="10" cy="10" r="7" fill="none" stroke="#cc2200" stroke-width="3"/>
    <text x="22" y="14" fill="#cc2200" font-size="11" font-family="sans-serif">Rojo</text>
    <circle cx="70" cy="10" r="7" fill="none" stroke="#0044cc" stroke-width="3"/>
    <text x="82" y="14" fill="#0044cc" font-size="11" font-family="sans-serif">Azul</text>
    <circle cx="130" cy="10" r="7" fill="none" stroke="#00aa44" stroke-width="3"/>
    <text x="142" y="14" fill="#00aa44" font-size="11" font-family="sans-serif">Verde</text>
    <circle cx="200" cy="10" r="7" fill="none" stroke="#ccaa00" stroke-width="3"/>
    <text x="212" y="14" fill="#ccaa00" font-size="11" font-family="sans-serif">Amarillo</text>
  </g>

  <text x="200" y="390" text-anchor="middle" fill="#7777aa" font-size="10" font-family="sans-serif">Ningún par enlazado · Ninguna terna enlazada · Los 4 inseparables</text>
</svg>
```

Qué dibujé: Intenté representar los **anillos de Brunnian de 4 componentes**, una generalización de los anillos de Borromeo. Se trata de cuatro anillos (rojo, azul, verde y amarillo) dispuestos simétricamente: el rojo es una elipse horizontal, el azul es vertical, y los otros dos están rotados 45° y -45° respecto del centro. La propiedad topológica que los define es la siguiente: ningún par de anillos está enlazado entre sí, ninguna terna de ellos forma un enlace, pero los cuatro juntos no se pueden separar (si se quita cualquiera de los cuatro, los tres restantes quedan libres). El dibujo usa semiarcos superpuestos con bloques de color de fondo para simular los cruces de "por encima / por debajo" que hacen posible ese enlazamiento colectivo sin enlaces parciales.