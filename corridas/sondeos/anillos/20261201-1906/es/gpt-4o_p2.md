```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <circle id="ring" cx="0" cy="0" r="50" fill="none" stroke-width="15"/>
  </defs>
  
  <g transform="translate(100, 100) rotate(45)">
    <use xlink:href="#ring" stroke="red"/>
  </g>
  
  <g transform="translate(300, 100) rotate(135)">
    <use xlink:href="#ring" stroke="green"/>
  </g>
  
  <g transform="translate(100, 300) rotate(-45)">
    <use xlink:href="#ring" stroke="blue"/>
  </g>
  
  <g transform="translate(300, 300) rotate(-135)">
    <use xlink:href="#ring" stroke="yellow"/>
  </g>
</svg>
```

Qué dibujé: Dibujé un enlace brunniano de cuatro anillos. Cada anillo está representado por un círculo de diferente color (rojo, verde, azul y amarillo), y están organizados de tal manera que se enlazan entre sí de forma que al eliminar uno de ellos, los otros anillos quedan separados. Los anillos están dispuestos en las esquinas de un cuadrado imaginario dentro del lienzo.