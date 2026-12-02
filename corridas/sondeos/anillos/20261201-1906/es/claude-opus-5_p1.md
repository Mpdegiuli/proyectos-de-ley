```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="45%" r="72%">
      <stop offset="0" stop-color="#2b3150"/>
      <stop offset="1" stop-color="#090b14"/>
    </radialGradient>
    <linearGradient id="gA" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#ff8f8f"/><stop offset="1" stop-color="#e03a4e"/>
    </linearGradient>
    <linearGradient id="gB" x1="1" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#7ef0ff"/><stop offset="1" stop-color="#17a2c4"/>
    </linearGradient>
    <linearGradient id="gC" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0" stop-color="#ffe9a3"/><stop offset="1" stop-color="#f0a92c"/>
    </linearGradient>
    <linearGradient id="gD" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#d4bcff"/><stop offset="1" stop-color="#7a4ff0"/>
    </linearGradient>
    <style>
      .o{fill:none;stroke:#070910;stroke-width:26}
      .r{fill:none;stroke-width:16}
      .A{stroke:url(#gA)}.B{stroke:url(#gB)}.C{stroke:url(#gC)}.D{stroke:url(#gD)}
    </style>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <g opacity="0.25">
    <circle cx="200" cy="200" r="150" fill="none" stroke="#9fb0ff" stroke-width="0.6"/>
    <circle cx="200" cy="200" r="186" fill="none" stroke="#9fb0ff" stroke-width="0.4"/>
  </g>

  <circle class="o" cx="200" cy="90" r="90"/>
  <circle class="r A" cx="200" cy="90" r="90"/>

  <circle class="o" cx="310" cy="200" r="90"/>
  <circle class="r B" cx="310" cy="200" r="90"/>

  <circle class="o" cx="200" cy="310" r="90"/>
  <circle class="r C" cx="200" cy="310" r="90"/>

  <circle class="o" cx="90" cy="200" r="90"/>
  <circle class="r D" cx="90" cy="200" r="90"/>

  <path class="o" d="M289.86 84.98A90 90 0 0 1 275.65 138.75"/>
  <path class="r A" d="M289.86 84.98A90 90 0 0 1 275.65 138.75"/>

  <path class="o" d="M315.02 289.86A90 90 0 0 1 261.25 275.65"/>
  <path class="r B" d="M315.02 289.86A90 90 0 0 1 261.25 275.65"/>

  <path class="o" d="M110.15 315.02A90 90 0 0 1 124.35 261.25"/>
  <path class="r C" d="M110.15 315.02A90 90 0 0 1 124.35 261.25"/>

  <path class="o" d="M203.14 179.95A90 90 0 0 1 149.67 164.61"/>
  <path class="r A" d="M203.14 179.95A90 90 0 0 1 149.67 164.61"/>

  <g fill="#e8ecff" font-family="Georgia,serif" font-size="13" opacity="0.75" text-anchor="middle">
    <text x="200" y="384">cuatro anillos brunnianos</text>
  </g>
</svg>
```

Qué dibujé: Cuatro anillos circulares del mismo tamaño dispuestos como un collar, en las posiciones norte, este, sur y oeste, de modo que cada uno se solapa solo con sus dos vecinos (los opuestos ni se tocan). En cada zona de solapamiento hay dos cruces, y los asigné de forma alternada y cíclica: en el cruce exterior el anillo rojo pasa por encima del celeste, el celeste por encima del amarillo, el amarillo por encima del violeta y el violeta por encima del rojo, mientras que en el cruce interior de cada par ocurre lo contrario. Como cada par de vecinos se cruza una vez por arriba y otra por abajo, ningún par queda enlazado (se separan deslizándolos), y lo mismo pasa con cualquier terna: si sacás un anillo, la cadena se abre y los otros tres se desarman solos. Sin embargo, los cuatro juntos forman un enlace brunniano (la generalización de los anillos borromeos a cuatro componentes) que no se puede separar sin cortar.