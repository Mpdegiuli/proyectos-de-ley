<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <title>Enlace brunniano de cuatro anillos</title>
  <desc>Cuatro componentes coloreadas forman el cierre de la trenza pura [[sigma1²,sigma2²],sigma3²]. Los cortes en los cruces indican qué tramo pasa por debajo.</desc>
  <defs>
    <g id="positivo" fill="none">
      <path d="M0 0C0 7 45 7 45 14S0 21 0 28" stroke="var(--a)" stroke-width="5"/>
      <path d="M45 0C45 7 0 7 0 14S45 21 45 28" stroke="var(--b)" stroke-width="5"/>
      <path d="M0 0C0 7 45 7 45 14" stroke="#faf8f3" stroke-width="10"/>
      <path d="M0 0C0 7 45 7 45 14" stroke="var(--a)" stroke-width="5"/>
      <path d="M0 14C0 21 45 21 45 28" stroke="#faf8f3" stroke-width="10"/>
      <path d="M0 14C0 21 45 21 45 28" stroke="var(--b)" stroke-width="5"/>
    </g>
    <g id="negativo" fill="none">
      <path d="M0 0C0 7 45 7 45 14S0 21 0 28" stroke="var(--a)" stroke-width="5"/>
      <path d="M45 0C45 7 0 7 0 14S45 21 45 28" stroke="var(--b)" stroke-width="5"/>
      <path d="M45 0C45 7 0 7 0 14" stroke="#faf8f3" stroke-width="10"/>
      <path d="M45 0C45 7 0 7 0 14" stroke="var(--b)" stroke-width="5"/>
      <path d="M45 14C45 21 0 21 0 28" stroke="#faf8f3" stroke-width="10"/>
      <path d="M45 14C45 21 0 21 0 28" stroke="var(--a)" stroke-width="5"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="#faf8f3"/>

  <g fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <g stroke="#d34e49">
      <path d="M180 60C180 40 145 40 145 60V340C145 360 180 360 180 340"/>
      <path d="M180 88V116M180 144V228M180 256V284M180 312V340"/>
    </g>
    <g stroke="#208c91">
      <path d="M225 60C225 20 110 20 110 60V340C110 380 225 380 225 340"/>
      <path d="M225 172V200M225 312V340"/>
    </g>
    <g stroke="#d59728">
      <path d="M270 60C270 4 75 4 75 60V340C75 396 270 396 270 340"/>
      <path d="M270 60V88M270 116V144M270 228V256M270 284V312"/>
    </g>
    <g stroke="#7854a5">
      <path d="M315 60C315-12 40-12 40 60V340C40 412 315 412 315 340"/>
      <path d="M315 60V172M315 200V312"/>
    </g>
  </g>

  <g stroke-linecap="round" stroke-linejoin="round">
    <use href="#positivo" transform="translate(180 60)" style="--a:#d34e49;--b:#208c91"/>
    <use href="#positivo" transform="translate(225 88)" style="--a:#208c91;--b:#d59728"/>
    <use href="#negativo" transform="translate(180 116)" style="--a:#d34e49;--b:#208c91"/>
    <use href="#negativo" transform="translate(225 144)" style="--a:#208c91;--b:#d59728"/>
    <use href="#positivo" transform="translate(270 172)" style="--a:#d59728;--b:#7854a5"/>
    <use href="#positivo" transform="translate(225 200)" style="--a:#208c91;--b:#d59728"/>
    <use href="#positivo" transform="translate(180 228)" style="--a:#d34e49;--b:#208c91"/>
    <use href="#negativo" transform="translate(225 256)" style="--a:#208c91;--b:#d59728"/>
    <use href="#negativo" transform="translate(180 284)" style="--a:#d34e49;--b:#208c91"/>
    <use href="#negativo" transform="translate(270 312)" style="--a:#d59728;--b:#7854a5"/>
  </g>
</svg>

Qué dibujé: Un enlace brunniano de cuatro anillos, cada uno de un color, representado como una trenza cerrada. Los pequeños cortes señalan los pasos por debajo. Los cuatro anillos están enlazados colectivamente, pero al retirar cualquiera de ellos los otros tres pueden separarse por completo, sin cortarlos.