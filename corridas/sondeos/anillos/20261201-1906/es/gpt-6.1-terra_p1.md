```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="white"/>

  <defs>
    <g id="positivo">
      <rect x="-3" y="0" width="56" height="11" fill="white"/>
      <path d="M50 0L0 11" fill="none" stroke="black" stroke-width="3.4"/>
      <path d="M0 0L50 11" fill="none" stroke="white" stroke-width="7"/>
      <path d="M0 0L50 11" fill="none" stroke="black" stroke-width="3.4"/>
    </g>
    <g id="negativo">
      <rect x="-3" y="0" width="56" height="11" fill="white"/>
      <path d="M0 0L50 11" fill="none" stroke="black" stroke-width="3.4"/>
      <path d="M50 0L0 11" fill="none" stroke="white" stroke-width="7"/>
      <path d="M50 0L0 11" fill="none" stroke="black" stroke-width="3.4"/>
    </g>
  </defs>

  <g fill="none" stroke="black" stroke-width="3.4" stroke-linejoin="round">
    <path d="M125 75V64H100Q90 64 90 74V296Q90 306 100 306H125V295"/>
    <path d="M175 75V52H80Q70 52 70 62V308Q70 318 80 318H175V295"/>
    <path d="M225 75V40H60Q50 40 50 50V320Q50 330 60 330H225V295"/>
    <path d="M275 75V28H40Q30 28 30 38V332Q30 342 40 342H275V295"/>
    <path d="M125 75V295M175 75V295M225 75V295M275 75V295"/>
  </g>

  <use href="#positivo" x="125" y="75"/>
  <use href="#positivo" x="125" y="86"/>
  <use href="#positivo" x="175" y="97"/>
  <use href="#positivo" x="175" y="108"/>
  <use href="#negativo" x="125" y="119"/>
  <use href="#negativo" x="125" y="130"/>
  <use href="#negativo" x="175" y="141"/>
  <use href="#negativo" x="175" y="152"/>
  <use href="#positivo" x="225" y="163"/>
  <use href="#positivo" x="225" y="174"/>
  <use href="#positivo" x="175" y="185"/>
  <use href="#positivo" x="175" y="196"/>
  <use href="#positivo" x="125" y="207"/>
  <use href="#positivo" x="125" y="218"/>
  <use href="#negativo" x="175" y="229"/>
  <use href="#negativo" x="175" y="240"/>
  <use href="#negativo" x="125" y="251"/>
  <use href="#negativo" x="125" y="262"/>
  <use href="#negativo" x="225" y="273"/>
  <use href="#negativo" x="225" y="284"/>
</svg>
```

Qué dibujé: cuatro anillos en un enlace bruniano: juntos no pueden separarse, pero al quitar cualquiera de ellos los restantes quedan desenlazados.