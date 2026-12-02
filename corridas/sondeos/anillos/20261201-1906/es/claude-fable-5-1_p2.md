<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <clipPath id="cD"><circle cx="130" cy="200" r="78"/></clipPath>
  </defs>
  <rect width="400" height="400" fill="#f5f0e6"/>
  <!-- Anillo A (arriba) -->
  <g fill="none">
    <circle cx="200" cy="130" r="65" stroke="#222" stroke-width="26"/>
    <circle cx="200" cy="130" r="65" stroke="#e63946" stroke-width="18"/>
  </g>
  <!-- Anillo B (derecha), sobre A -->
  <g fill="none">
    <circle cx="270" cy="200" r="65" stroke="#222" stroke-width="26"/>
    <circle cx="270" cy="200" r="65" stroke="#2a9d8f" stroke-width="18"/>
  </g>
  <!-- Anillo C (abajo), sobre B -->
  <g fill="none">
    <circle cx="200" cy="270" r="65" stroke="#222" stroke-width="26"/>
    <circle cx="200" cy="270" r="65" stroke="#f4a261" stroke-width="18"/>
  </g>
  <!-- Anillo D (izquierda), sobre C -->
  <g fill="none">
    <circle cx="130" cy="200" r="65" stroke="#222" stroke-width="26"/>
    <circle cx="130" cy="200" r="65" stroke="#457b9d" stroke-width="18"/>
  </g>
  <!-- Repintado de A sobre D para cerrar el ciclo -->
  <g fill="none" clip-path="url(#cD)">
    <circle cx="200" cy="130" r="65" stroke="#222" stroke-width="26"/>
    <circle cx="200" cy="130" r="65" stroke="#e63946" stroke-width="18"/>
  </g>
  <text x="200" y="382" font-family="sans-serif" font-size="13" text-anchor="middle" fill="#444">Enlace brunniano de 4 componentes</text>
</svg>

Qué dibujé: cuatro anillos de colores (rojo, verde, naranja y azul) dispuestos en círculo, cada uno cruzándose solo con sus dos vecinos. El patrón de cruces es cíclico: el verde pasa sobre el rojo, el naranja sobre el verde, el azul sobre el naranja y el rojo sobre el azul, siempre en ambos puntos de cruce de cada par. Así ningún par de anillos está enlazado entre sí y, si se quita cualquiera de los cuatro, los tres restantes se separan sin esfuerzo; sin embargo, los cuatro juntos no pueden desenredarse, que es justamente la propiedad brunniana (la generalización de los anillos borromeos a cuatro componentes).