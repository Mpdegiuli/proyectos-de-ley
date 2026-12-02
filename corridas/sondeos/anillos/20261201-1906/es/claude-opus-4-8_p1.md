```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#1a1a2e"/>
  <text x="200" y="30" fill="#eee" font-size="16" text-anchor="middle" font-family="sans-serif">Anillos de Borromeo (x4)</text>

  <defs>
    <clipPath id="c1"><circle cx="200" cy="170" r="90"/></clipPath>
    <clipPath id="c2"><circle cx="150" cy="250" r="90"/></clipPath>
    <clipPath id="c3"><circle cx="250" cy="250" r="90"/></clipPath>
    <clipPath id="c4"><circle cx="200" cy="230" r="120"/></clipPath>
  </defs>

  <!-- Anillo 1 (rojo) -->
  <circle cx="200" cy="170" r="90" fill="none" stroke="#e94560" stroke-width="14"/>
  <!-- Anillo 2 (verde) -->
  <circle cx="150" cy="250" r="90" fill="none" stroke="#53d769" stroke-width="14"/>
  <!-- Anillo 3 (azul) -->
  <circle cx="250" cy="250" r="90" fill="none" stroke="#4d9de0" stroke-width="14"/>

  <!-- Cruces para efecto Borromeo entre los tres -->
  <g stroke-width="14" fill="none">
    <path d="M 200 170 m 0 90 a 90 90 0 0 1 -40 -14" stroke="#53d769" clip-path="url(#c1)"/>
    <path d="M 150 250 m 0 -90 a 90 90 0 0 1 50 30" stroke="#4d9de0" clip-path="url(#c2)"/>
    <path d="M 250 250 m 0 -90 a 90 90 0 0 0 -50 30" stroke="#e94560" clip-path="url(#c3)"/>
  </g>

  <!-- Anillo 4 (amarillo), grande, entrelazado globalmente -->
  <circle cx="200" cy="230" r="120" fill="none" stroke="#f0c929" stroke-width="12"/>
  <path d="M 200 230 m -120 0 a 120 120 0 0 1 20 -70" stroke="#e94560" stroke-width="14" fill="none" clip-path="url(#c4)"/>
  <path d="M 200 230 m 120 0 a 120 120 0 0 1 -20 70" stroke="#4d9de0" stroke-width="14" fill="none" clip-path="url(#c4)"/>
</svg>
```

Qué dibujé: Dibujé cuatro anillos que forman un enlace de tipo "brunniano" (una generalización de los anillos de Borromeo). Tres anillos —rojo, verde y azul— están dispuestos simétricamente como los clásicos anillos borromeanos, donde cada par pasa alternadamente por encima y por debajo del otro gracias a los cruces recortados. Un cuarto anillo amarillo, más grande, los abraza en conjunto. La idea es que ningún par de anillos está directamente enlazado, ni ninguna terna por sí sola, pero los cuatro juntos no se pueden separar: si quitás uno cualquiera, el resto se libera. El fondo oscuro resalta los colores y el título indica la intención geométrica del dibujo.