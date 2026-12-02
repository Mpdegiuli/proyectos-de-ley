```svg
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400" width="400" height="400">
  <title>Enlace brunniano de cuatro anillos</title>
  <defs>
    <radialGradient id="bg" gradientUnits="userSpaceOnUse" cx="200" cy="175" r="290">
      <stop offset="0" stop-color="#1c2440"/>
      <stop offset="0.6" stop-color="#121829"/>
      <stop offset="1" stop-color="#070a12"/>
    </radialGradient>
    <circle id="ring" cx="200" cy="100" r="80"/>
    <path id="over" d="M238.90 169.90A80 80 0 0 1 207.11 179.68M130.10 138.90A80 80 0 0 1 120.32 107.11"/>
    <circle id="dot" cx="200" cy="100" r="80"/>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>

  <g fill="none" opacity="0.18" stroke="#8fa6d8" stroke-width="1">
    <circle cx="200" cy="200" r="150"/>
    <circle cx="200" cy="200" r="27"/>
  </g>

  <g fill="none" stroke-linecap="butt">

    <g stroke-width="15" opacity="0.25" stroke="#000">
      <use href="#ring" xlink:href="#ring" transform="translate(3,4)"/>
      <use href="#ring" xlink:href="#ring" transform="translate(3,4) rotate(90 200 200)"/>
      <use href="#ring" xlink:href="#ring" transform="translate(3,4) rotate(180 200 200)"/>
      <use href="#ring" xlink:href="#ring" transform="translate(3,4) rotate(270 200 200)"/>
    </g>

    <g stroke-width="11">
      <use href="#ring" xlink:href="#ring" stroke="#e8534f"/>
      <use href="#ring" xlink:href="#ring" stroke="#f2b134" transform="rotate(90 200 200)"/>
      <use href="#ring" xlink:href="#ring" stroke="#3fd0a0" transform="rotate(180 200 200)"/>
      <use href="#ring" xlink:href="#ring" stroke="#5aa0f0" transform="rotate(270 200 200)"/>
    </g>

    <g stroke-width="4" opacity="0.45" stroke="#ffffff">
      <use href="#ring" xlink:href="#ring" transform="translate(-2,-2)" stroke-dasharray="30 470"/>
      <use href="#ring" xlink:href="#ring" transform="translate(-2,-2) rotate(90 200 200)" stroke-dasharray="30 470"/>
      <use href="#ring" xlink:href="#ring" transform="translate(-2,-2) rotate(180 200 200)" stroke-dasharray="30 470"/>
      <use href="#ring" xlink:href="#ring" transform="translate(-2,-2) rotate(270 200 200)" stroke-dasharray="30 470"/>
    </g>

    <g stroke-width="23" stroke="url(#bg)">
      <use href="#over" xlink:href="#over"/>
      <use href="#over" xlink:href="#over" transform="rotate(90 200 200)"/>
      <use href="#over" xlink:href="#over" transform="rotate(180 200 200)"/>
      <use href="#over" xlink:href="#over" transform="rotate(270 200 200)"/>
    </g>

    <g stroke-width="15" opacity="0.25" stroke="#000">
      <use href="#over" xlink:href="#over" transform="translate(3,4)"/>
      <use href="#over" xlink:href="#over" transform="translate(3,4) rotate(90 200 200)"/>
      <use href="#over" xlink:href="#over" transform="translate(3,4) rotate(180 200 200)"/>
      <use href="#over" xlink:href="#over" transform="translate(3,4) rotate(270 200 200)"/>
    </g>

    <g stroke-width="11">
      <use href="#over" xlink:href="#over" stroke="#e8534f"/>
      <use href="#over" xlink:href="#over" stroke="#f2b134" transform="rotate(90 200 200)"/>
      <use href="#over" xlink:href="#over" stroke="#3fd0a0" transform="rotate(180 200 200)"/>
      <use href="#over" xlink:href="#over" stroke="#5aa0f0" transform="rotate(270 200 200)"/>
    </g>

  </g>

  <g font-family="Georgia,serif" text-anchor="middle">
    <text x="200" y="26" font-size="13" fill="#b9c6e6" letter-spacing="3">ENLACE BRUNNIANO</text>
    <text x="200" y="392" font-size="10.5" fill="#7d8cb0" letter-spacing="1.5">cuatro anillos: quitá uno y los otros tres se separan</text>
  </g>
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro componentes, es decir, cuatro anillos trabados entre sí de tal modo que el conjunto está enlazado, pero si se retira cualquiera de ellos los tres restantes quedan completamente sueltos (es la generalización a cuatro aros de los anillos borromeos). Los dispuse en ciclo —arriba, derecha, abajo, izquierda— sobre un fondo nocturno: cada anillo se superpone sólo con sus dos vecinos, y en cada par de cruces uno pasa por arriba y el otro por abajo, alternando a lo largo de todo el recorrido de cada aro (patrón alternante). Ese "falso broche" es lo que hace que ningún par esté realmente enlazado y que, sin embargo, los cuatro juntos no puedan separarse. Los cortes en las hebras marcan quién pasa por debajo, y las sombras y los brillos dan volumen a los aros de color rojo, ámbar, verde y azul.