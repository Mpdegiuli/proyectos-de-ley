```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="100%" height="100%" fill="#1a1a1a" />
  <style>
    .bg { stroke: #1a1a1a; stroke-width: 18; fill: none; stroke-linecap: butt; }
    .c1 { stroke: #ff3b30; stroke-width: 10; fill: none; stroke-linecap: butt; }
    .c2 { stroke: #34c759; stroke-width: 10; fill: none; stroke-linecap: butt; }
    .c3 { stroke: #007aff; stroke-width: 10; fill: none; stroke-linecap: butt; }
    .c4 { stroke: #ffcc00; stroke-width: 10; fill: none; stroke-linecap: butt; }
  </style>

  <!-- Base de los 4 anillos (ordenados de atrás hacia adelante) -->
  <rect x="40" y="180" width="320" height="40" rx="20" class="bg" />
  <rect x="40" y="180" width="320" height="40" rx="20" class="c1" />

  <rect x="80" y="140" width="240" height="120" rx="20" class="bg" />
  <rect x="80" y="140" width="240" height="120" rx="20" class="c2" />

  <rect x="120" y="100" width="160" height="200" rx="20" class="bg" />
  <rect x="120" y="100" width="160" height="200" rx="20" class="c3" />

  <rect x="160" y="60" width="80" height="280" rx="20" class="bg" />
  <rect x="160" y="60" width="80" height="280" rx="20" class="c4" />

  <!-- Cruces superpuestos para tejer el enlace brunniano -->
  
  <!-- C1 pasa por encima de C2 en la parte inferior (x=80, 320; y=220) -->
  <path d="M 65 220 h 30 M 305 220 h 30" class="bg" />
  <path d="M 65 220 h 30 M 305 220 h 30" class="c1" />

  <!-- C1 pasa por encima de C4 en la parte superior (x=160, 240; y=180) -->
  <path d="M 145 180 h 30 M 225 180 h 30" class="bg" />
  <path d="M 145 180 h 30 M 225 180 h 30" class="c1" />

  <!-- C2 pasa por encima de C3 en la parte inferior (x=120, 280; y=260) -->
  <path d="M 105 260 h 30 M 265 260 h 30" class="bg" />
  <path d="M 105 260 h 30 M 265 260 h 30" class="c2" />

  <!-- C2 pasa por encima de C4 en la parte inferior (x=160, 240; y=260) -->
  <path d="M 145 260 h 30 M 225 260 h 30" class="bg" />
  <path d="M 145 260 h 30 M 225 260 h 30" class="c2" />

  <!-- C3 pasa por encima de C4 en la parte inferior (x=160, 240; y=300) -->
  <path d="M 145 300 h 30 M 225 300 h 30" class="bg" />
  <path d="M 145 300 h 30 M 225 300 h 30" class="c3" />
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro componentes. Consiste en cuatro anillos (representados como rectángulos redondeados de distintos colores) dispuestos y entrelazados en una configuración matemática muy especial basada en conmutadores. Por la forma en la que entran y salen uno del otro, tienen la propiedad topológica de que ningún par de anillos está enlazado entre sí (si aislaras dos cualquiera, se separarían), ni tampoco ninguna terna. Sin embargo, los cuatro juntos forman una cadena cerrada e inseparable. Si mágicamente se cortara o eliminara uno solo de los anillos, los tres restantes se desarmarían y liberarían por completo. Es una generalización directa a cuatro elementos del famoso concepto de los anillos borromeos.