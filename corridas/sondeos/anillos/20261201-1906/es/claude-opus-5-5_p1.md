```svg
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <path id="e" d="M85.32,119.7A140,140 0 0 1 314.68,119.7A14,14 0 0 1 291.75,135.76A112,112 0 0 0 108.25,135.76A14,14 0 0 1 85.32,119.7Z"/>
    <path id="o" d="M73.84,111.67A154,154 0 0 1 326.16,111.67A14,14 0 0 1 303.22,127.73A126,126 0 0 0 96.78,127.73A14,14 0 0 1 73.84,111.67Z"/>
    <path id="te" d="M314.68,119.7A14,14 0 0 1 291.75,135.76M108.25,135.76A14,14 0 0 1 85.32,119.7"/>
    <path id="to" d="M326.16,111.67A14,14 0 0 1 303.22,127.73M96.78,127.73A14,14 0 0 1 73.84,111.67"/>
    <radialGradient id="bg" cx="50%" cy="45%" r="70%">
      <stop offset="0" stop-color="#fbf8f1"/>
      <stop offset="1" stop-color="#ece4d4"/>
    </radialGradient>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>

  <g fill="none" stroke-linecap="butt" stroke-linejoin="round">
    <g stroke="#2a2420" stroke-width="9">
      <use xlink:href="#e"/>
      <use xlink:href="#o" transform="rotate(90 200 200)"/>
      <use xlink:href="#e" transform="rotate(180 200 200)"/>
      <use xlink:href="#o" transform="rotate(270 200 200)"/>
    </g>
    <use xlink:href="#e" stroke="#d62828" stroke-width="5.5"/>
    <use xlink:href="#o" transform="rotate(90 200 200)" stroke="#1d70b8" stroke-width="5.5"/>
    <use xlink:href="#e" transform="rotate(180 200 200)" stroke="#2a9d4b" stroke-width="5.5"/>
    <use xlink:href="#o" transform="rotate(270 200 200)" stroke="#f0a202" stroke-width="5.5"/>

    <g stroke="#f4efe5" stroke-width="17">
      <use xlink:href="#te"/>
      <use xlink:href="#to" transform="rotate(90 200 200)"/>
      <use xlink:href="#te" transform="rotate(180 200 200)"/>
      <use xlink:href="#to" transform="rotate(270 200 200)"/>
    </g>
    <g stroke="#2a2420" stroke-width="9">
      <use xlink:href="#te"/>
      <use xlink:href="#to" transform="rotate(90 200 200)"/>
      <use xlink:href="#te" transform="rotate(180 200 200)"/>
      <use xlink:href="#to" transform="rotate(270 200 200)"/>
    </g>
    <use xlink:href="#te" stroke="#d62828" stroke-width="5.5"/>
    <use xlink:href="#to" transform="rotate(90 200 200)" stroke="#1d70b8" stroke-width="5.5"/>
    <use xlink:href="#te" transform="rotate(180 200 200)" stroke="#2a9d4b" stroke-width="5.5"/>
    <use xlink:href="#to" transform="rotate(270 200 200)" stroke="#f0a202" stroke-width="5.5"/>
  </g>

  <circle cx="200" cy="200" r="3" fill="#2a2420" opacity="0.25"/>
</svg>
```

Qué dibujé: Una cadena brunniana de cuatro componentes. Son cuatro anillos alargados y curvados, en rojo, azul, verde y amarillo, dispuestos alrededor de un círculo. Cada extremo de un anillo forma un "gancho" con el extremo del anillo vecino mediante un enganche de dos cruces: en cada encuentro, la punta de cada anillo pasa por encima de una hebra del otro. Los anillos se alternan entre una pista interior y otra exterior para que las puntas se crucen con las hebras ajenas. Cada anillo queda sujeto solo porque sus dos extremos están enganchados. Si se quita cualquiera de los cuatro, la cadena circular se convierte en una cadena abierta, y el anillo que queda con un extremo libre se puede retirar del enganche, liberando al siguiente, y así sucesivamente. Por eso ningún par ni ninguna terna está enlazada, pero los cuatro juntos no se pueden separar.