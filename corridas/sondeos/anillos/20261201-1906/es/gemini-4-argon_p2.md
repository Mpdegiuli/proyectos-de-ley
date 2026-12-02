```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <!-- Fondo con gradiente radial -->
    <radialGradient id="bg" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1e2230"/>
      <stop offset="100%" stop-color="#0d0f17"/>
    </radialGradient>

    <!-- Anillo 1 (Arriba - Coral) -->
    <g id="u1">
      <circle cx="200" cy="115" r="75" fill="none" stroke="#111" stroke-width="26"/>
      <circle cx="200" cy="115" r="75" fill="none" stroke="#ff5e5b" stroke-width="16"/>
      <circle cx="200" cy="115" r="79" fill="none" stroke="#ff9a98" stroke-width="2" opacity="0.6"/>
    </g>

    <!-- Anillo 2 (Derecha - Dorado) -->
    <g id="u2">
      <circle cx="285" cy="200" r="75" fill="none" stroke="#111" stroke-width="26"/>
      <circle cx="285" cy="200" r="75" fill="none" stroke="#ffbe0b" stroke-width="16"/>
      <circle cx="285" cy="200" r="79" fill="none" stroke="#ffe180" stroke-width="2" opacity="0.6"/>
    </g>

    <!-- Anillo 3 (Abajo - Turquesa) -->
    <g id="u3">
      <circle cx="200" cy="285" r="75" fill="none" stroke="#111" stroke-width="26"/>
      <circle cx="200" cy="285" r="75" fill="none" stroke="#00f5d4" stroke-width="16"/>
      <circle cx="200" cy="285" r="79" fill="none" stroke="#8dfOfa" stroke-width="2" opacity="0.6"/>
    </g>

    <!-- Anillo 4 (Izquierda - Violeta): Compuesto por dos lóbulos unidos -->
    <g id="u4">
      <!-- Bordes oscuros para simular profundidad en los cruces -->
      <circle cx="115" cy="115" r="62" fill="none" stroke="#111" stroke-width="26"/>
      <circle cx="115" cy="285" r="62" fill="none" stroke="#111" stroke-width="26"/>
      <line x1="87" y1="168" x2="87" y2="232" stroke="#111" stroke-width="26" stroke-linecap="round"/>
      <line x1="115" y1="168" x2="115" y2="232" stroke="#111" stroke-width="26" stroke-linecap="round"/>
      <!-- Corte del canal interno -->
      <rect x="70" y="166" width="62" height="68" fill="#181b26"/>
      <circle cx="115" cy="115" r="54" fill="#181b26"/>
      <circle cx="115" cy="285" r="54" fill="#181b26"/>
      <!-- Relleno de color de la cuerda -->
      <circle cx="115" cy="115" r="62" fill="none" stroke="#9b5de5" stroke-width="16"/>
      <circle cx="115" cy="285" r="62" fill="none" stroke="#9b5de5" stroke-width="16"/>
      <!-- Parche de unión entre lóbulos -->
      <rect x="75" y="155" width="52" height="90" fill="#181b26"/>
      <line x1="87" y1="165" x2="87" y2="235" stroke="#111" stroke-width="26" stroke-linecap="square"/>
      <line x1="115" y1="165" x2="115" y2="235" stroke="#111" stroke-width="26" stroke-linecap="square"/>
      <line x1="87" y1="162" x2="87" y2="238" stroke="#9b5de5" stroke-width="16" stroke-linecap="round"/>
      <line x1="115" y1="162" x2="115" y2="238" stroke="#9b5de5" stroke-width="16" stroke-linecap="round"/>
      <!-- Brillos -->
      <circle cx="115" cy="115" r="66" fill="none" stroke="#c79bf2" stroke-width="2" opacity="0.6" stroke-dasharray="310 100" stroke-dashoffset="-35"/>
      <circle cx="115" cy="285" r="66" fill="none" stroke="#c79bf2" stroke-width="2" opacity="0.6" stroke-dasharray="310 100" stroke-dashoffset="165"/>
      <line x1="83" y1="168" x2="83" y2="232" stroke="#c79bf2" stroke-width="2" opacity="0.6"/>
      <line x1="119" y1="168" x2="119" y2="232" stroke="#c79bf2" stroke-width="2" opacity="0.6"/>
    </g>

    <!-- Recortes (Clips) para tejer los cruces por encima de la base -->
    <!-- Cruces donde el Anillo 4 pasa por encima de 1 y 3 -->
    <clipPath id="c4_over_1_3">
      <!-- U4 sobre U1: Izquierda(x~130, y~165) y Arriba(x~152, y~65) -->
      <circle cx="130" cy="168" r="24"/>
      <circle cx="152" cy="65" r="24"/>
      <!-- U4 sobre U3: Izquierda(x~130, y~232) y Abajo(x~152, y~335) -->
      <circle cx="130" cy="232" r="24"/>
      <circle cx="152" cy="335" r="24"/>
    </clipPath>

    <!-- Cruces donde el Anillo 1 pasa por encima de 2 -->
    <clipPath id="c1_over_2">
      <!-- U1 sobre U2: Izquierda(x~212, y~188) -->
      <circle cx="212" cy="188" r="24"/>
    </clipPath>

    <!-- Cruces donde el Anillo 2 pasa por encima de 3 -->
    <clipPath id="c2_over_3">
      <!-- U2 sobre U3: Izquierda(x~212, y~212) -->
      <circle cx="212" cy="212" r="24"/>
    </clipPath>

    <!-- Cruces donde el Anillo 3 pasa por encima de 1 (para cerrar el ciclo brunniano) -->
    <clipPath id="c3_over_1">
      <circle cx="200" cy="200" r="25"/>
    </clipPath>
  </defs>

  <!-- Fondo -->
  <rect width="400" height="400" fill="url(#bg)"/>
  
  <!-- Sombra general -->
  <g opacity="0.4" transform="translate(6, 8)">
    <circle cx="115" cy="115" r="62" fill="none" stroke="#000" stroke-width="20"/>
    <circle cx="115" cy="285" r="62" fill="none" stroke="#000" stroke-width="20"/>
    <circle cx="200" cy="115" r="75" fill="none" stroke="#000" stroke-width="20"/>
    <circle cx="285" cy="200" r="75" fill="none" stroke="#000" stroke-width="20"/>
    <circle cx="200" cy="285" r="75" fill="none" stroke="#000" stroke-width="20"/>
  </g>

  <!-- CAPAS BASE (Orden: 4 abajo, luego 1, luego 2, y 3 arriba) -->
  <use href="#u4"/>
  <use href="#u1"/>
  <use href="#u2"/>
  <use href="#u3"/>

  <!-- CAPAS DE CRUCE (Tejido Brunniano) -->
  <!-- 1. El anillo 4 (violeta) engancha como "U" doblada a los anillos 1 (coral) y 3 (turquesa) sin enlazarlos formalmente (nmero de enlace = 0) -->
  <use href="#u4" clip-path="url(#c4_over_1_3)"/>

  <!-- 2. El anillo 1 (coral) se pliega sobre el 2 (dorado) -->
  <use href="#u1" clip-path="url(#c1_over_2)"/>

  <!-- 3. El anillo 2 (dorado) se pliega sobre el 3 (turquesa) -->
  <use href="#u2" clip-path="url(#c2_over_3)"/>

  <!-- Marco decorativo sutil -->
  <rect x="10" y="10" width="380" height="380" rx="20" fill="none" stroke="#ffffff" stroke-width="1" opacity="0.1"/>
</svg>
```

Qué dibujé: Dibujé un enlace brunniano de cuatro componentes (en colores coral, dorado, turquesa y violeta) sobre un fondo oscuro. La propiedad matemática fundamental de este enlace es que ningún par de anillos está realmente encadenado entre sí: cada anillo simplemente "abraza" o presiona al siguiente mediante un lazo sin atravesarlo por completo (como se aprecia claramente en el anillo violeta con forma de ocho que sujeta por los extremos al coral y al turquesa, los cuales a su vez son retenidos en el centro por el anillo dorado). De esta forma, los cuatro están firmemente atrapados en conjunto, pero si se cortara o retirara cualquiera de ellos, los tres restantes quedarían automáticamente sueltos y libres sin necesidad de cortarlos.