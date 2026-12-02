```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>
      .anillo { fill:none; stroke:#000; stroke-width:10; }
    </style>
  </defs>
  <path class="anillo" d="M100,150 Q200,50 300,150 Q200,250 100,150" transform="rotate(45 200 200)"/>
  <path class="anillo" d="M100,150 Q200,50 300,150 Q200,250 100,150" transform="rotate(-45 200 200)"/>
  <path class="anillo" d="M150,100 Q50,200 150,300 Q250,200 150,100" transform="rotate(45 200 200)"/>
  <path class="anillo" d="M150,100 Q50,200 150,300 Q250,200 150,100" transform="rotate(-45 200 200)"/>
</svg>
```

Qué dibujé: Un enlace brunniano de cuatro anillos, donde cada anillo está entrelazado con los demás de tal manera que, si se retira cualquier anillo, los restantes quedan liberados. Los anillos están representados con curvas de Bézier en SVG para crear la ilusión de entrelazamiento en un espacio bidimensional.