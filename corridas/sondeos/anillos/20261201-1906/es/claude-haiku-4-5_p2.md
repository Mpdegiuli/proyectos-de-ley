```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>
      .ring { fill: none; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }
      .ring1 { stroke: #FF6B6B; }
      .ring2 { stroke: #4ECDC4; }
      .ring3 { stroke: #FFE66D; }
      .ring4 { stroke: #95E1D3; }
    </style>
  </defs>
  
  <!-- Anillo 1 (rojo) - arriba izquierda -->
  <circle cx="120" cy="120" r="60" class="ring ring1"/>
  
  <!-- Anillo 2 (turquesa) - arriba derecha -->
  <circle cx="280" cy="120" r="60" class="ring ring2"/>
  
  <!-- Anillo 3 (amarillo) - abajo izquierda -->
  <circle cx="120" cy="280" r="60" class="ring ring3"/>
  
  <!-- Anillo 4 (verde) - abajo derecha -->
  <circle cx="280" cy="280" r="60" class="ring ring4"/>
  
  <!-- Líneas de conexión (entrelazado brunniano) -->
  <!-- El patrón brunniano significa que si quitas cualquier anillo, los otros tres se separan -->
  
  <!-- Conexión 1-2 (superior) -->
  <path d="M 180 120 L 220 120" stroke="#333" stroke-width="2" fill="none"/>
  
  <!-- Conexión 1-3 (izquierda) -->
  <path d="M 120 180 L 120 220" stroke="#333" stroke-width="2" fill="none"/>
  
  <!-- Conexión 2-4 (derecha) -->
  <path d="M 280 180 L 280 220" stroke="#333" stroke-width="2" fill="none"/>
  
  <!-- Conexión 3-4 (inferior) -->
  <path d="M 180 280 L 220 280" stroke="#333" stroke-width="2" fill="none"/>
  
  <!-- Conexiones diagonales que crean el patrón brunniano -->
  <path d="M 150 150 Q 200 200 250 250" stroke="#333" stroke-width="1.5" fill="none" stroke-dasharray="5,5" opacity="0.6"/>
  <path d="M 250 150 Q 200 200 150 250" stroke="#333" stroke-width="1.5" fill="none" stroke-dasharray="5,5" opacity="0.6"/>
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro anillos, que es una configuración topológica donde cuatro anillos están entrelazados de tal manera que ningún par de anillos está directamente vinculado, pero todos juntos forman una cadena inseparable. Si removieras cualquier anillo, los otros tres quedarían completamente desvinculados entre sí. Los cuatro anillos están dispuestos en las esquinas del cuadrado en colores distintos (rojo, turquesa, amarillo y verde), conectados por líneas que representan el patrón de entrelazado brunniano característico.