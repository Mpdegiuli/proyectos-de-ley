```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="45%" r="75%">
      <stop offset="0%" stop-color="#232946"/>
      <stop offset="100%" stop-color="#121426"/>
    </radialGradient>
  </defs>
  <rect x="0" y="0" width="400" height="400" fill="url(#bg)"/>

  <!-- 4 anillos base -->
  <g fill="none" stroke-width="16" stroke-linecap="round">
    <circle cx="150" cy="150" r="85" stroke="#e63946"/>
    <circle cx="250" cy="150" r="85" stroke="#f4a261"/>
    <circle cx="250" cy="250" r="85" stroke="#2a9d8f"/>
    <circle cx="150" cy="250" r="85" stroke="#457b9d"/>
  </g>

  <!-- "borradores" para simular los cruces por debajo -->
  <g fill="#121426">
    <circle cx="200" cy="81.3" r="14"/>
    <circle cx="200" cy="218.7" r="14"/>
    <circle cx="81.3" cy="200" r="14"/>
    <circle cx="218.7" cy="200" r="14"/>
    <circle cx="166.65" cy="233.35" r="14"/>
    <circle cx="233.35" cy="166.65" r="14"/>
    <circle cx="318.74" cy="200" r="14"/>
    <circle cx="181.26" cy="200" r="14"/>
    <circle cx="166.65" cy="166.65" r="14"/>
    <circle cx="233.35" cy="233.35" r="14"/>
    <circle cx="200" cy="181.26" r="14"/>
    <circle cx="200" cy="318.74" r="14"/>
  </g>

  <!-- segmentos que restauran el hilo que pasa por encima en cada cruce -->
  <g stroke-width="16" stroke-linecap="round">
    <line x1="188.7" y1="89.5"  x2="211.3" y2="73.1"  stroke="#f4a261"/>
    <line x1="188.7" y1="226.9" x2="211.3" y2="210.5" stroke="#e63946"/>
    <line x1="73.1"  y1="211.3" x2="89.5"  y2="188.7" stroke="#457b9d"/>
    <line x1="210.5" y1="211.3" x2="226.9" y2="188.7" stroke="#e63946"/>
    <line x1="163.9" y1="247.1" x2="169.4" y2="219.6" stroke="#2a9d8f"/>
    <line x1="230.6" y1="180.4" x2="236.1" y2="152.9" stroke="#e63946"/>
    <line x1="310.5" y1="211.3" x2="327.0" y2="188.7" stroke="#f4a261"/>
    <line x1="173.0" y1="188.7" x2="189.5" y2="211.3" stroke="#2a9d8f"/>
    <line x1="152.9" y1="163.9" x2="180.4" y2="169.4" stroke="#457b9d"/>
    <line x1="219.6" y1="230.6" x2="247.1" y2="236.1" stroke="#f4a261"/>
    <line x1="188.7" y1="173.0" x2="211.3" y2="189.5" stroke="#457b9d"/>
    <line x1="188.7" y1="310.5" x2="211.3" y2="327.0" stroke="#2a9d8f"/>
  </g>
</svg>
```

Qué dibujé: Un enlace de cuatro anillos de estilo "bruniano": cuatro círculos (rojo, naranja, verde y azul) dispuestos en los vértices de un cuadrado, superpuestos entre sí de modo que cada par se cruza dos veces. En cada cruce alterné cuál anillo pasa por arriba y cuál por abajo (usando pequeños "borrones" del color de fondo para cortar el hilo que va por debajo y un segmento corto que restaura el hilo que va por encima), de manera que, tomados de a pares, ningún par queda realmente enganchado entre sí, pero el conjunto de los cuatro forma una trama entrelazada: si se quitara cualquiera de los anillos, los tres restantes quedarían libres, tal como corresponde a la idea de un enlace bruniano.