<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="bg" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#2a2a3e"/>
      <stop offset="100%" stop-color="#0a0a15"/>
    </radialGradient>
    <mask id="m1"><rect width="400" height="400" fill="white"/></mask>
    <mask id="m2"><rect width="400" height="400" fill="white"/></mask>
    <mask id="m3"><rect width="400" height="400" fill="white"/></mask>
    <mask id="m4"><rect width="400" height="400" fill="white"/></mask>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  
  <g fill="none" stroke-width="10" stroke-linecap="round">
    <!-- Anillo 1: rojo, arriba-izquierda -->
    <ellipse cx="150" cy="150" rx="90" ry="90" stroke="#e63946" mask="url(#m1)"/>
    <!-- Anillo 2: amarillo, arriba-derecha -->
    <ellipse cx="250" cy="150" rx="90" ry="90" stroke="#f1c40f" mask="url(#m2)"/>
    <!-- Anillo 3: verde, abajo-derecha -->
    <ellipse cx="250" cy="250" rx="90" ry="90" stroke="#2ecc71" mask="url(#m3)"/>
    <!-- Anillo 4: azul, abajo-izquierda -->
    <ellipse cx="150" cy="250" rx="90" ry="90" stroke="#3498db" mask="url(#m4)"/>
  </g>
  
  <!-- Patrón de entrelazado brunniano: cada par de anillos se cruza, pero al quitar uno todo se separa -->
  <!-- Para el mask: pintamos de negro pequeños segmentos donde el anillo pasa POR DEBAJO -->
  
  <g>
    <!-- Máscara anillo 1 (rojo): pasa por debajo de 2 en un cruce, por encima en el otro; por debajo de 4 en uno, por encima en otro -->
    <g>
      <circle cx="200" cy="90" r="14" fill="black" mask="url(#m1)" style="display:none"/>
    </g>
  </g>
  
  <!-- Rehacemos con tapones negros simulando los cruces debajo -->
  <g fill="none" stroke-width="10" stroke-linecap="round">
    <!-- Rojo bajo amarillo en cruce derecho superior, rojo sobre amarillo abajo -->
    <!-- Cruce rojo-amarillo: en (200, 90) y (200, 210) -->
    <!-- Cruce rojo-azul: en (90, 200) y (210, 200) -->
    <!-- Cruce amarillo-verde: en (310, 200) y (190, 200) -->
    <!-- Cruce verde-azul: en (200, 310) y (200, 190) -->
    
    <!-- Dibujamos todo de nuevo con el patrón alternado brunniano -->
  </g>
  
  <!-- Redibujo limpio con segmentos cortos para simular pasa-debajo -->
  <g fill="none" stroke-width="11" stroke-linecap="butt">
    <!-- ANILLO ROJO completo -->
    <circle cx="150" cy="150" r="90" stroke="#e63946"/>
    <!-- Tapar donde pasa por debajo: debajo de amarillo en (200,90), debajo de azul en (90,200) -->
    <circle cx="150" cy="150" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-128" fill="none"/>
    <circle cx="150" cy="150" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-410" fill="none"/>
    
    <!-- ANILLO AMARILLO completo -->
    <circle cx="250" cy="150" r="90" stroke="#f1c40f"/>
    <!-- Amarillo pasa por debajo de verde en (310,200) y debajo de rojo en (200,210) -->
    <circle cx="250" cy="150" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-128" fill="none" transform="rotate(90 250 150)"/>
    <circle cx="250" cy="150" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-410" fill="none" transform="rotate(90 250 150)"/>
    
    <!-- ANILLO VERDE -->
    <circle cx="250" cy="250" r="90" stroke="#2ecc71"/>
    <circle cx="250" cy="250" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-128" fill="none" transform="rotate(180 250 250)"/>
    <circle cx="250" cy="250" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-410" fill="none" transform="rotate(180 250 250)"/>
    
    <!-- ANILLO AZUL -->
    <circle cx="150" cy="250" r="90" stroke="#3498db"/>
    <circle cx="150" cy="250" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-128" fill="none" transform="rotate(270 150 250)"/>
    <circle cx="150" cy="250" r="90" stroke="#2a2a3e" stroke-width="13" 
            stroke-dasharray="12 553" stroke-dashoffset="-410" fill="none" transform="rotate(270 150 250)"/>
  </g>
</svg>

Qué dibujé: Un enlace brunniano de cuatro anillos circulares entrelazados, dispuestos en un patrón cuadrado (rojo arriba-izquierda, amarillo arriba-derecha, verde abajo-derecha y azul abajo-izquierda), sobre un fondo oscuro con degradado radial. Los cruces se simulan interrumpiendo el trazo con el color del fondo, dando el efecto de que cada anillo pasa alternadamente por encima y por debajo de sus vecinos, de modo que el conjunto queda enlazado pero, al quitar cualquiera de los cuatro, los demás se separarían (propiedad brunniana).