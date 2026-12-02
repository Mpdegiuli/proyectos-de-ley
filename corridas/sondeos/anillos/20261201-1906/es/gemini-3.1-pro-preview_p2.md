```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#f4f4f9" />
  
  <defs>
    <mask id="m">
      <rect width="400" height="400" fill="white" />
      <g fill="black">
        <circle cx="130" cy="60" r="10" />
        <circle cx="230" cy="60" r="10" />
        <circle cx="330" cy="60" r="10" />
        <circle cx="170" cy="90" r="10" />
        <circle cx="270" cy="150" r="10" />
        <circle cx="70" cy="150" r="10" />
        <circle cx="330" cy="180" r="10" />
        <circle cx="230" cy="240" r="10" />
        <circle cx="270" cy="270" r="10" />
        <circle cx="170" cy="270" r="10" />
      </g>
    </mask>

    <rect id="r1" x="70" y="10" width="60" height="310" rx="30" />
    <rect id="r2" x="170" y="10" width="60" height="310" rx="30" />
    <rect id="r3" x="270" y="10" width="60" height="310" rx="30" />
    
    <path id="t" d="M 40,60 
      L 360,60 a 15,15 0 0 1 0,30 
      L 155,90 a 15,15 0 0 0 0,30 
      L 360,120 a 15,15 0 0 1 0,30 
      L 40,150 a 15,15 0 0 0 0,30 
      L 360,180 a 15,15 0 0 1 0,30 
      L 155,210 a 15,15 0 0 0 0,30 
      L 360,240 a 15,15 0 0 1 0,30 
      L 40,270 a 30,30 0 0 1 -30,-30 
      L 10,90 a 30,30 0 0 1 30,-30 Z" />
  </defs>

  <!-- Contornos negros de los 3 anillos independientes -->
  <use href="#r1" stroke="#111111" stroke-width="12" fill="none" />
  <use href="#r2" stroke="#111111" stroke-width="12" fill="none" />
  <use href="#r3" stroke="#111111" stroke-width="12" fill="none" />

  <!-- Colores interiores de los 3 anillos independientes -->
  <use href="#r1" stroke="#ff4d4d" stroke-width="6" fill="none" />
  <use href="#r2" stroke="#33cc33" stroke-width="6" fill="none" />
  <use href="#r3" stroke="#3385ff" stroke-width="6" fill="none" />

  <!-- Hilo entrelazado con enmascaramiento para simular los pasos por debajo -->
  <g mask="url(#m)">
    <use href="#t" stroke="#111111" stroke-width="12" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
    <use href="#t" stroke="#ffd700" stroke-width="6" fill="none" stroke-linejoin="round" stroke-linecap="round"/>
  </g>
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro anillos rigurosamente matemático. En topología, un enlace brunniano tiene la asombrosa propiedad de que si se elimina *cualquiera* de sus componentes, todos los demás se liberan y quedan completamente desvinculados. Para lograr este estado sin recurrir al azar, construí tres anillos verticales paralelos e independientes (rojo, verde y azul). El cuarto componente (la cuerda amarilla) traza exactamente la compleja secuencia de entrecruzamientos de un conmutador de la forma $R_1 R_2 R_3 R_2^{-1} R_3^{-1} R_1^{-1} R_3 R_2 R_3^{-1} R_2^{-1}$. Las máscaras de SVG (SVG masks) me permitieron ocultar secciones precisas de la cuerda amarilla donde debe pasar "por debajo" de los bordes de los otros anillos, creando así la clásica apariencia sobre-bajo de un diagrama de nudos mientras mantengo una escalabilidad y elegancia óptimas.