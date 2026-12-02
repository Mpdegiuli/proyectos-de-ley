<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400" role="img" aria-labelledby="titulo descripcion">
  <title id="titulo">Enlace brunniano de cuatro anillos</title>
  <desc id="descripcion">Cuatro componentes de colores forman una trenza circular cerrada. El enlace completo no es trivial, pero al retirar cualquiera de sus componentes los otros tres quedan desenlazados.</desc>
  <defs>
    <radialGradient id="fondo">
      <stop offset="0" stop-color="#203047"/>
      <stop offset="1" stop-color="#101b2c"/>
    </radialGradient>

    <path id="c1" d="M75 0 A75 75 0 0 1 60.676 44.084"/>
    <path id="c2" d="M98 0 A98 98 0 0 1 79.284 57.603"/>
    <path id="c3" d="M121 0 A121 121 0 0 1 97.891 71.122"/>
    <path id="c4" d="M144 0 A144 144 0 0 1 116.498 84.641"/>

    <path id="t1" d="M75 0 C75 7.9 96.38 20.5 93.204 30.284"/>
    <path id="u1" d="M98 0 C98 10.3 73.76 15.69 71.329 23.176"/>
    <path id="t2" d="M98 0 C98 10.3 119 25.3 115.078 37.391"/>
    <path id="u2" d="M121 0 C121 12.7 96.38 20.5 93.204 30.284"/>
    <path id="t3" d="M121 0 C121 12.7 141.62 30.12 136.952 44.498"/>
    <path id="u3" d="M144 0 C144 15.1 119 25.3 115.078 37.391"/>

    <g id="h1p">
      <use href="#u1" stroke="var(--b)"/>
      <use href="#t1" stroke="#101b2c" stroke-width="10"/>
      <use href="#t1" stroke="var(--a)"/>
    </g>
    <g id="h1n">
      <use href="#t1" stroke="var(--a)"/>
      <use href="#u1" stroke="#101b2c" stroke-width="10"/>
      <use href="#u1" stroke="var(--b)"/>
    </g>
    <g id="h2p">
      <use href="#u2" stroke="var(--b)"/>
      <use href="#t2" stroke="#101b2c" stroke-width="10"/>
      <use href="#t2" stroke="var(--a)"/>
    </g>
    <g id="h2n">
      <use href="#t2" stroke="var(--a)"/>
      <use href="#u2" stroke="#101b2c" stroke-width="10"/>
      <use href="#u2" stroke="var(--b)"/>
    </g>
    <g id="h3p">
      <use href="#u3" stroke="var(--b)"/>
      <use href="#t3" stroke="#101b2c" stroke-width="10"/>
      <use href="#t3" stroke="var(--a)"/>
    </g>
    <g id="h3n">
      <use href="#t3" stroke="var(--a)"/>
      <use href="#u3" stroke="#101b2c" stroke-width="10"/>
      <use href="#u3" stroke="var(--b)"/>
    </g>

    <g id="a">
      <use href="#c3" stroke="#efc86c"/>
      <use href="#c4" stroke="#b49aef"/>
      <use href="#h1p" style="--a:#ef8078;--b:#6bcbd7"/>
      <use href="#h1p" transform="rotate(18)" style="--a:#6bcbd7;--b:#ef8078"/>
    </g>
    <g id="ai">
      <use href="#c3" stroke="#efc86c"/>
      <use href="#c4" stroke="#b49aef"/>
      <use href="#h1n" style="--a:#ef8078;--b:#6bcbd7"/>
      <use href="#h1n" transform="rotate(18)" style="--a:#6bcbd7;--b:#ef8078"/>
    </g>
    <g id="b">
      <use href="#c1" stroke="#ef8078"/>
      <use href="#c4" stroke="#b49aef"/>
      <use href="#h2p" style="--a:#6bcbd7;--b:#efc86c"/>
      <use href="#h2p" transform="rotate(18)" style="--a:#efc86c;--b:#6bcbd7"/>
    </g>
    <g id="bi">
      <use href="#c1" stroke="#ef8078"/>
      <use href="#c4" stroke="#b49aef"/>
      <use href="#h2n" style="--a:#6bcbd7;--b:#efc86c"/>
      <use href="#h2n" transform="rotate(18)" style="--a:#efc86c;--b:#6bcbd7"/>
    </g>
    <g id="c">
      <use href="#c1" stroke="#ef8078"/>
      <use href="#c2" stroke="#6bcbd7"/>
      <use href="#h3p" style="--a:#efc86c;--b:#b49aef"/>
      <use href="#h3p" transform="rotate(18)" style="--a:#b49aef;--b:#efc86c"/>
    </g>
    <g id="ci">
      <use href="#c1" stroke="#ef8078"/>
      <use href="#c2" stroke="#6bcbd7"/>
      <use href="#h3n" style="--a:#efc86c;--b:#b49aef"/>
      <use href="#h3n" transform="rotate(18)" style="--a:#b49aef;--b:#efc86c"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="url(#fondo)"/>
  <g transform="translate(200 200) rotate(-90)" fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <use href="#a"/>
    <use href="#b" transform="rotate(36)"/>
    <use href="#ai" transform="rotate(72)"/>
    <use href="#bi" transform="rotate(108)"/>
    <use href="#c" transform="rotate(144)"/>
    <use href="#b" transform="rotate(180)"/>
    <use href="#a" transform="rotate(216)"/>
    <use href="#bi" transform="rotate(252)"/>
    <use href="#ai" transform="rotate(288)"/>
    <use href="#ci" transform="rotate(324)"/>
  </g>

  <g text-anchor="middle" font-family="Georgia, serif">
    <text x="200" y="204" fill="#e6eaf0" font-size="43">4</text>
    <text x="200" y="228" fill="#b5c2d3" font-family="sans-serif" font-size="10" letter-spacing="2">BRUNNIANO</text>
  </g>
</svg>

Qué dibujé: Un enlace brunniano de cuatro anillos, en coral, turquesa, dorado y violeta, dispuesto como una trenza circular cerrada. Las interrupciones oscuras indican qué anillo pasa por debajo en cada cruce. Los cuatro están enlazados en conjunto, pero al retirar cualquiera de ellos los tres restantes pueden separarse sin cortarlos.