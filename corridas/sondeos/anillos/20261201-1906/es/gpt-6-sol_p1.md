<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-label="Cuatro anillos de colores formando un enlace brunniano">
  <defs>
    <path id="L" d="M0 0 C0 5 80 8 80 14 C80 20 0 23 0 28"/>
    <path id="R" d="M80 0 C80 5 0 8 0 14 C0 20 80 23 80 28"/>
    <path id="L1" d="M0 0 C0 5 80 8 80 14"/>
    <path id="R1" d="M80 0 C80 5 0 8 0 14"/>
    <path id="L2" d="M80 14 C80 20 0 23 0 28"/>
    <path id="R2" d="M0 14 C0 20 80 23 80 28"/>

    <g id="p" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="-4" y="0" width="88" height="28" fill="#faf8f2" stroke="none"/>
      <use href="#R" stroke="var(--r)" stroke-width="5"/>
      <use href="#L" stroke="var(--l)" stroke-width="5"/>
      <use href="#L1" stroke="#faf8f2" stroke-width="10"/>
      <use href="#L1" stroke="var(--l)" stroke-width="5"/>
      <use href="#R2" stroke="#faf8f2" stroke-width="10"/>
      <use href="#R2" stroke="var(--r)" stroke-width="5"/>
    </g>
    <g id="n" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="-4" y="0" width="88" height="28" fill="#faf8f2" stroke="none"/>
      <use href="#L" stroke="var(--l)" stroke-width="5"/>
      <use href="#R" stroke="var(--r)" stroke-width="5"/>
      <use href="#R1" stroke="#faf8f2" stroke-width="10"/>
      <use href="#R1" stroke="var(--r)" stroke-width="5"/>
      <use href="#L2" stroke="#faf8f2" stroke-width="10"/>
      <use href="#L2" stroke="var(--l)" stroke-width="5"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="#faf8f2"/>

  <g fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <path stroke="#d34c59" d="M58 342 V392 H384 Q390 392 390 386 V14 Q390 8 384 8 H58 V34 M58 34 V342"/>
    <path stroke="#e6a52e" d="M134 342 V386 H368 Q374 386 374 380 V20 Q374 14 368 14 H134 V34 M134 34 V342"/>
    <path stroke="#219eaa" d="M210 342 V380 H352 Q358 380 358 374 V26 Q358 20 352 20 H210 V34 M210 34 V342"/>
    <path stroke="#755cbb" d="M286 342 V374 H336 Q342 374 342 368 V32 Q342 26 336 26 H286 V34 M286 34 V342"/>
  </g>

  <g style="--l:#d34c59;--r:#e6a52e">
    <use href="#p" transform="translate(58 44) scale(.95 1)"/>
    <use href="#n" transform="translate(58 102) scale(.95 1)"/>
    <use href="#p" transform="translate(58 218) scale(.95 1)"/>
    <use href="#n" transform="translate(58 276) scale(.95 1)"/>
  </g>
  <g style="--l:#e6a52e;--r:#219eaa">
    <use href="#p" transform="translate(134 73) scale(.95 1)"/>
    <use href="#n" transform="translate(134 131) scale(.95 1)"/>
    <use href="#p" transform="translate(134 189) scale(.95 1)"/>
    <use href="#n" transform="translate(134 247) scale(.95 1)"/>
  </g>
  <g style="--l:#219eaa;--r:#755cbb">
    <use href="#p" transform="translate(210 160) scale(.95 1)"/>
    <use href="#n" transform="translate(210 305) scale(.95 1)"/>
  </g>
</svg>

Qué dibujé: cuatro anillos de colores formando un **enlace brunniano**: los cuatro juntos no se pueden separar, pero al retirar cualquiera de ellos, los tres restantes sí.