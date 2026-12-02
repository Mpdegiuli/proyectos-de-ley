```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>
      .ring { fill: none; stroke: #2c3e50; stroke-width: 8; stroke-linecap: round; }
      .ring1 { stroke: #e74c3c; }
      .ring2 { stroke: #3498db; }
      .ring3 { stroke: #2ecc71; }
      .ring4 { stroke: #f39c12; }
    </style>
  </defs>
  
  <g id="scene">
    <circle class="ring ring1" cx="100" cy="150" r="45"/>
    <circle class="ring ring2" cx="300" cy="150" r="45"/>
    <circle class="ring ring3" cx="100" cy="280" r="45"/>
    <circle class="ring ring4" cx="300" cy="280" r="45"/>
    
    <path d="M 145 150 Q 200 100 255 150" class="ring ring1" stroke-dasharray="5,5"/>
    <path d="M 145 150 Q 200 200 255 150" class="ring ring2" stroke-dasharray="5,5"/>
    
    <path d="M 100 195 Q 50 240 100 285" class="ring ring1" stroke-dasharray="5,5"/>
    <path d="M 100 195 Q 150 240 100 285" class="ring ring3" stroke-dasharray="5,5"/>
    
    <path d="M 300 195 Q 250 240 300 285" class="ring ring2" stroke-dasharray="5,5"/>
    <path d="M 300 195 Q 350 240 300 285" class="ring ring4" stroke-dasharray="5,5"/>
    
    <path d="M 255 280 Q 200 330 145 280" class="ring ring3" stroke-dasharray="5,5"/>
    <path d="M 255 280 Q 200 230 145 280" class="ring ring4" stroke-dasharray="5,5"/>
    
    <path d="M 145 150 L 100 195" class="ring ring1" stroke-width="4" opacity="0.5"/>
    <path d="M 255 150 L 300 195" class="ring ring2" stroke-width="4" opacity="0.5"/>
    <path d="M 100 285 L 145 280" class="ring ring3" stroke-width="4" opacity="0.5"/>
    <path d="M 300 285 L 255 280" class="ring ring4" stroke-width="4" opacity="0.5"/>
  </g>
  
  <text x="200" y="380" text-anchor="middle" font-size="12" fill="#7f8c8d">
    Brunnian Link de 4 anillos
  </text>
</svg>
```

Qué dibujé: Dibujé una configuración de cuatro anillos conocida como Brunnian link de cuatro componentes. Los cuatro anillos están dispuestos en un patrón cuadrado (rojo, azul, verde y naranja). La característica especial de este enlace es que ningún par de anillos está realmente enlazado entre sí, ningún conjunto de tres anillos está enlazado, pero los cuatro anillos juntos forman un enlace que no se puede desensamblar sin cortar al menos uno. Esto se logra mediante un patrón de sobre-bajo-sobre que conecta los cuatro anillos de manera cíclica, creando una interdependencia global que solo existe cuando los cuatro están presentes simultáneamente.