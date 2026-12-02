<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="titulo">
  <title id="titulo">Enlace brunniano de cuatro anillos de colores</title>
  <defs>
    <radialGradient id="papel">
      <stop stop-color="#fffdf5"/>
      <stop offset="1" stop-color="#eee7d7"/>
    </radialGradient>
    <path id="r1" d="M-11.89-75.06 A76 76 0 0 1 11.89-75.06"/>
    <path id="r2" d="M-16.43-103.71 A105 105 0 0 1 16.43-103.71"/>
    <path id="r3" d="M-20.96-132.35 A134 134 0 0 1 20.96-132.35"/>
    <path id="r4" d="M-25.50-160.99 A163 163 0 0 1 25.50-160.99"/>

    <path id="s12" d="M-11.89-75.06 C1-77.10 -2-106.63 16.43-103.71"/>
    <path id="s21" d="M-16.43-103.71 C2-106.63 -1-77.10 11.89-75.06"/>
    <path id="s23" d="M-16.43-103.71 C1-106.47 -3-136.14 20.96-132.35"/>
    <path id="s32" d="M-20.96-132.35 C3-136.14 -1-106.47 16.43-103.71"/>
    <path id="s34" d="M-20.96-132.35 C2-135.99 -3-165.50 25.50-160.99"/>
    <path id="s43" d="M-25.50-160.99 C3-165.50 -2-135.99 20.96-132.35"/>

    <g id="cruceA">
      <use href="#r3" stroke="#28766d"/>
      <use href="#r4" stroke="#514171"/>
      <use href="#s21" stroke="var(--b)"/>
      <use href="#s12" stroke="#f5efdf" stroke-width="13"/>
      <use href="#s12" stroke="var(--a)"/>
    </g>
    <g id="cruceB">
      <use href="#r1" stroke="#b64638"/>
      <use href="#r4" stroke="#514171"/>
      <use href="#s32" stroke="var(--b)"/>
      <use href="#s23" stroke="#f5efdf" stroke-width="13"/>
      <use href="#s23" stroke="var(--a)"/>
    </g>
    <g id="cruceC">
      <use href="#r1" stroke="#b64638"/>
      <use href="#r2" stroke="#b97812"/>
      <use href="#s43" stroke="var(--b)"/>
      <use href="#s34" stroke="#f5efdf" stroke-width="13"/>
      <use href="#s34" stroke="var(--a)"/>
    </g>
    <g id="A">
      <use href="#cruceA" style="--a:#b64638;--b:#b97812"/>
      <use href="#cruceA" transform="rotate(18)" style="--a:#b97812;--b:#b64638"/>
    </g>
    <g id="B">
      <use href="#cruceB" style="--a:#b97812;--b:#28766d"/>
      <use href="#cruceB" transform="rotate(18)" style="--a:#28766d;--b:#b97812"/>
    </g>
    <g id="C">
      <use href="#cruceC" style="--a:#28766d;--b:#514171"/>
      <use href="#cruceC" transform="rotate(18)" style="--a:#514171;--b:#28766d"/>
    </g>
    <use id="Ai" href="#A" transform="rotate(18) scale(-1 1)"/>
    <use id="Bi" href="#B" transform="rotate(18) scale(-1 1)"/>
    <use id="Ci" href="#C" transform="rotate(18) scale(-1 1)"/>
  </defs>

  <rect width="400" height="400" fill="url(#papel)"/>
  <g transform="translate(200 200)" fill="none" stroke-width="7" stroke-linecap="round">
    <use href="#A"/>
    <use href="#B" transform="rotate(36)"/>
    <use href="#Ai" transform="rotate(72)"/>
    <use href="#Bi" transform="rotate(108)"/>
    <use href="#C" transform="rotate(144)"/>
    <use href="#B" transform="rotate(180)"/>
    <use href="#A" transform="rotate(216)"/>
    <use href="#Bi" transform="rotate(252)"/>
    <use href="#Ai" transform="rotate(288)"/>
    <use href="#Ci" transform="rotate(324)"/>
  </g>
</svg>

Qué dibujé: Cuatro anillos entrelazados en una trenza circular. En cada cruce, la hebra que se ve sin interrupción pasa por encima. Los cuatro anillos juntos forman un enlace brunniano: si retirás cualquiera de ellos, los otros tres pueden separarse sin cortarlos.