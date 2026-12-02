```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>
      .ring { fill: none; stroke-width: 10; }
    </style>
  </defs>
  
  <!-- Ring 1 -->
  <circle class="ring" cx="150" cy="150" r="60" stroke="red"/>

  <!-- Ring 2 -->
  <circle class="ring" cx="250" cy="150" r="60" stroke="green"/>

  <!-- Ring 3 -->
  <circle class="ring" cx="200" cy="200" r="60" stroke="blue"/>

  <!-- Ring 4 -->
  <circle class="ring" cx="200" cy="250" r="60" stroke="orange"/>
  
  <!-- Mask for overlapping effects -->
  <mask id="mask1">
    <rect width="100%" height="100%" fill="white"/>
    <circle cx="150" cy="150" r="60" fill="black"/>
  </mask>
  <mask id="mask2">
    <rect width="100%" height="100%" fill="white"/>
    <circle cx="250" cy="150" r="60" fill="black"/>
  </mask>
  <mask id="mask3">
    <rect width="100%" height="100%" fill="white"/>
    <circle cx="200" cy="200" r="60" fill="black"/>
  </mask>
  <mask id="mask4">
    <rect width="100%" height="100%" fill="white"/>
    <circle cx="200" cy="250" r="60" fill="black"/>
  </mask>

  <!-- Adjusting overlaps -->
  <circle class="ring" cx="200" cy="200" r="60" stroke="blue" mask="url(#mask1)"/>
  <circle class="ring" cx="200" cy="250" r="60" stroke="orange" mask="url(#mask3)"/>

</svg>
```

Qué dibujé: Dibujé una variante del famoso diagrama de Venn de cuatro anillos, donde los anillos están colocados de manera que individualmente no se enlazan mutuamente, pero colectivamente no se pueden separar debido a su disposición. Los anillos están coloreados en rojo, verde, azul y naranja y se solapan para mostrar intersecciones sin que individualmente se enlacen par a par.