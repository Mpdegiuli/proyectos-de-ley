```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <clipPath id="cruce">
      <circle cx="191.5" cy="191.5" r="11"/>
      <circle cx="128.5" cy="128.5" r="14"/>
    </clipPath>
    <radialGradient id="fondo" cx="50%" cy="45%" r="70%">
      <stop offset="0%" stop-color="#fffaf0"/>
      <stop offset="100%" stop-color="#efe6d4"/>
    </radialGradient>
  </defs>
  <rect width="400" height="400" fill="url(#fondo)"/>
  <g fill="none">
    <!-- L (abajo de todo salvo con T) -->
    <circle cx="120" cy="200" r="72" stroke="#fdf8ef" stroke-width="17"/>
    <circle cx="120" cy="200" r="72" stroke="#f08c2e" stroke-width="9"/>
    <!-- B sobre L -->
    <circle cx="200" cy="280" r="72" stroke="#fdf8ef" stroke-width="17"/>
    <circle cx="200" cy="280" r="72" stroke="#2a9d5c" stroke-width="9"/>
    <!-- R sobre B -->
    <circle cx="280" cy="200" r="72" stroke="#fdf8ef" stroke-width="17"/>
    <circle cx="280" cy="200" r="72" stroke="#1d7fd8" stroke-width="9"/>
    <!-- T sobre R -->
    <circle cx="200" cy="120" r="72" stroke="#fdf8ef" stroke-width="17"/>
    <circle cx="200" cy="120" r="72" stroke="#e63946" stroke-width="9"/>
    <!-- L sobre T: cierra el ciclo -->
    <g clip-path="url(#cruce)">
      <circle cx="120" cy="200" r="72" stroke="#fdf8ef" stroke-width="17"/>
      <circle cx="120" cy="200" r="72" stroke="#f08c2e" stroke-width="9"/>
    </g>
  </g>
  <text x="200" y="385" text-anchor="middle" font-family="Georgia, serif" font-size="14" fill="#6b5d48">Enlace brunniano de cuatro anillos</text>
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro componentes formado por cuatro anillos de colores (rojo, azul, verde y naranja) dispuestos en forma de cruz alrededor del centro. Cada anillo se cruza solo con sus dos vecinos y pasa entero por encima de uno de ellos en ambos cruces, siguiendo un orden cíclico: el rojo sobre el azul, el azul sobre el verde, el verde sobre el naranja y el naranja sobre el rojo. Como ningún par está enlazado por sí mismo, si se quita cualquiera de los anillos, los otros tres quedan apilados y se pueden separar. Sin embargo, el ciclo cerrado de superposiciones mantiene unidos a los cuatro, igual que ocurre con los anillos de Borromeo, pero con un anillo más.