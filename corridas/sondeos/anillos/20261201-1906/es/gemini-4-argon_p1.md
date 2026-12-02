```xml
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <rect width="400" height="400" fill="#181824"/>
  
  <defs>
    <!-- Red Ring (R1) -->
    <g id="R1">
      <circle cx="200" cy="120" r="85" fill="none" stroke="#181824" stroke-width="22"/>
      <circle cx="200" cy="120" r="85" fill="none" stroke="#ff4757" stroke-width="14"/>
    </g>
    <!-- Blue Ring (R2) -->
    <g id="R2">
      <circle cx="280" cy="200" r="85" fill="none" stroke="#181824" stroke-width="22"/>
      <circle cx="280" cy="200" r="85" fill="none" stroke="#1e90ff" stroke-width="14"/>
    </g>
    <!-- Green Ring (R3) -->
    <g id="R3">
      <circle cx="200" cy="280" r="85" fill="none" stroke="#181824" stroke-width="22"/>
      <circle cx="200" cy="280" r="85" fill="none" stroke="#2ed573" stroke-width="14"/>
    </g>
    <!-- Yellow Ring (R4: Poussin's loop) -->
    <g id="R4">
      <path d="M 190 212 C 130 220, 90 120, 145 95 C 175 80, 195 150, 215 160 C 245 175, 250 85, 290 105 C 330 125, 275 180, 275 200 C 275 220, 330 275, 290 295 C 250 315, 245 225, 215 240 C 195 250, 175 320, 145 305 C 90 280, 130 180, 190 188 C 215 190, 225 195, 225 200 C 225 205, 215 210, 190 212 Z" fill="none" stroke="#181824" stroke-width="22" stroke-linejoin="round"/>
      <path d="M 190 212 C 130 220, 90 120, 145 95 C 175 80, 195 150, 215 160 C 245 175, 250 85, 290 105 C 330 125, 275 180, 275 200 C 275 220, 330 275, 290 295 C 250 315, 245 225, 215 240 C 195 250, 175 320, 145 305 C 90 280, 130 180, 190 188 C 215 190, 225 195, 225 200 C 225 205, 215 210, 190 212 Z" fill="none" stroke="#ffa502" stroke-width="14" stroke-linejoin="round"/>
    </g>

    <!-- Clips for Over-Crossings -->
    <!-- R4 over R1 -->
    <clipPath id="c1"><circle cx="122" cy="155" r="22"/></clipPath>
    <clipPath id="c2"><circle cx="242" cy="135" r="22"/></clipPath>
    <!-- R4 over R2 -->
    <clipPath id="c3"><circle cx="255" cy="118" r="22"/></clipPath>
    <clipPath id="c4"><circle cx="275" cy="282" r="22"/></clipPath>
    <clipPath id="c5"><circle cx="198" cy="188" r="14"/></clipPath>
    <!-- R4 over R3 -->
    <clipPath id="c6"><circle cx="185" cy="272" r="22"/></clipPath>
    <clipPath id="c7"><circle cx="138" cy="222" r="22"/></clipPath>
  </defs>

  <!-- Base Layer: R1 (Red), then R2 (Blue), then R3 (Green) -->
  <!-- Since they are stacked in order R1 < R2 < R3, they are mutually unlinked -->
  <use href="#R1"/>
  <use href="#R2"/>
  <use href="#R3"/>

  <!-- R4 (Yellow) drawn underneath first, Wait: if we draw R4 at the very bottom, then R1, R2, R3 are naturally over it! -->
  <!-- Let's redraw: R4 at bottom, then R1, R2, R3, then R4 over-crossings on top! -->
  <rect width="400" height="400" fill="#181824"/>
  <use href="#R4"/>
  <use href="#R1"/>
  <use href="#R2"/>
  <use href="#R3"/>

  <!-- Over-crossings of R4 -->
  <use href="#R4" clip-path="url(#c1)"/>
  <use href="#R4" clip-path="url(#c2)"/>
  <use href="#R4" clip-path="url(#c3)"/>
  <use href="#R4" clip-path="url(#c4)"/>
  <use href="#R4" clip-path="url(#c5)"/>
  <use href="#R4" clip-path="url(#c6)"/>
  <use href="#R4" clip-path="url(#c7)"/>
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro componentes (específicamente de cuatro anillos: tres circulares en rojo, azul y verde, y un cuarto anillo amarillo deformado topológicamente). Los tres anillos circulares están simplemente apilados uno sobre otro (el verde sobre el azul, y el azul sobre el rojo), por lo que no están enlazados entre sí. El anillo amarillo serpentea entrelazándose con los otros tres siguiendo la estructura de un conmutador algebraico de modo tal que mantiene al conjunto unido, pero si se retira cualquiera de los cuatro anillos, los tres restantes quedan completamente sueltos y se pueden separar sin cortarlos.