```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="50%" r="75%">
      <stop offset="0%" stop-color="#25254a"/>
      <stop offset="100%" stop-color="#12122a"/>
    </radialGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="200" r="185" fill="none" stroke="#3a3a6a" stroke-width="2"/>

  <!-- Anillo A (arriba-izquierda) -->
  <circle cx="150" cy="150" r="80" fill="none" stroke="#e74c3c" stroke-width="14"/>
  <!-- Anillo B (arriba-derecha) -->
  <circle cx="250" cy="150" r="80" fill="none" stroke="#f1c40f" stroke-width="14"/>
  <!-- Anillo C (abajo-derecha) -->
  <circle cx="250" cy="250" r="80" fill="none" stroke="#2ecc71" stroke-width="14"/>
  <!-- Anillo D (abajo-izquierda) -->
  <circle cx="150" cy="250" r="80" fill="none" stroke="#3498db" stroke-width="14"/>

  <!-- Cruces: se redibuja el arco del anillo que pasa POR ENCIMA -->
  <g fill="none" stroke-width="14" stroke-linecap="round">
    <!-- A sobre B -->
    <path d="M189.6,80.5 A80,80 0 0 1 209.1,96.1" stroke="#e74c3c"/>
    <!-- B sobre A -->
    <path d="M210.4,219.5 A80,80 0 0 1 190.9,203.9" stroke="#f1c40f"/>
    <!-- B sobre C -->
    <path d="M319.5,189.6 A80,80 0 0 1 303.9,209.1" stroke="#f1c40f"/>
    <!-- C sobre B -->
    <path d="M190.9,196.1 A80,80 0 0 1 210.4,180.5" stroke="#2ecc71"/>
    <!-- C sobre D -->
    <path d="M210.4,319.5 A80,80 0 0 1 190.9,303.9" stroke="#2ecc71"/>
    <!-- D sobre C -->
    <path d="M189.6,180.5 A80,80 0 0 1 209.1,196.1" stroke="#3498db"/>
    <!-- D sobre A -->
    <path d="M90.9,196.1 A80,80 0 0 1 110.4,180.5" stroke="#3498db"/>
    <!-- A sobre D -->
    <path d="M219.5,189.6 A80,80 0 0 1 203.9,209.1" stroke="#e74c3c"/>
    <!-- A sobre C (cruce diagonal) -->
    <path d="M229.2,161.4 A80,80 0 0 1 221.8,185.3" stroke="#e74c3c"/>
    <!-- C sobre A (cruce diagonal) -->
    <path d="M170.8,238.6 A80,80 0 0 1 178.2,214.7" stroke="#2ecc71"/>
    <!-- B sobre D (cruce diagonal) -->
    <path d="M178.2,185.3 A80,80 0 0 1 170.8,161.4" stroke="#f1c40f"/>
    <!-- D sobre B (cruce diagonal) -->
    <path d="M221.8,214.7 A80,80 0 0 1 229.2,238.6" stroke="#3498db"/>
  </g>

  <circle cx="200" cy="200" r="18" fill="none" stroke="#3a3a6a" stroke-width="1.5"/>
  <text x="200" y="376" text-anchor="middle" font-family="Georgia, serif"
        font-size="17" font-style="italic" fill="#c8c8e8">Enlace brunniano de cuatro anillos</text>
</svg>
```

Qué dibujé: un enlace brunniano de cuatro componentes: cuatro anillos circulares de colores (rojo, dorado, verde y azul) dispuestos en los vértices de un cuadrado, de modo que cada par de anillos se cruza dos veces y, en cada cruce, dibujé el arco del anillo que pasa por encima encima del que pasa por debajo, alternando sistemáticamente arriba/abajo en cada par (los anillos vecinos se cruzan en los lados del cuadrado y los opuestos en las diagonales, siempre en forma alternada). Gracias a ese patrón, ningún par de anillos está enlazado entre sí, pero los cuatro juntos no se pueden separar: si se quita cualquier anillo, los tres restantes quedan completamente libres, que es exactamente la propiedad brunniana (la misma idea del anillo borromeo, pero con cuatro componentes). Lo acompañé con un fondo oscuro con degradado radial, un círculo decorativo exterior, un pequeño anillo central donde los cuatro aros dejan un hueco, y el título en cursiva al pie.