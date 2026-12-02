```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="50%" r="75%">
      <stop offset="0%" stop-color="#fdfcf7"/>
      <stop offset="100%" stop-color="#e3ded0"/>
    </radialGradient>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>

  <g fill="none" stroke-linecap="round" stroke-width="14">
    <path stroke="#e63946" d="M177.7 203.2 A60 60 0 0 1 122.3 203.2
                               M111.8 196.2 A60 60 0 1 1 188.2 196.2"/>
    <path stroke="#457b9d" d="M196.8 177.7 A60 60 0 0 1 196.8 122.3
                               M203.8 111.8 A60 60 0 1 1 203.8 188.2"/>
    <path stroke="#2a9d8f" d="M222.3 196.8 A60 60 0 0 1 277.7 196.8
                               M288.2 203.8 A60 60 0 1 1 211.8 203.8"/>
    <path stroke="#f4a261" d="M203.2 222.3 A60 60 0 0 1 203.2 277.7
                               M196.2 288.2 A60 60 0 1 1 196.2 211.8"/>
  </g>
</svg>
```

Qué dibujé: Cuatro anillos de colores (rojo, azul, verde y naranja) dispuestos como pétalos alrededor de un centro común, inspirados en la construcción de los anillos de Borromeo pero generalizada a cuatro componentes. Cada anillo se cruza únicamente con sus dos vecinos "adyacentes" (no con el opuesto en diagonal), y en cada cruce uno pasa por encima y el otro por debajo —indicado con un pequeño corte en el trazo— siguiendo un orden cíclico: rojo sobre azul, azul sobre verde, verde sobre naranja y naranja sobre rojo. Como la relación "por encima de" forma un ciclo sin un orden global consistente, no existe una manera de apilar los cuatro anillos de forma plana: cualquier par tomado por separado queda libre (los no adyacentes ni siquiera se tocan, y los adyacentes se pueden deslizar y separar porque están "ambos arriba" el uno del otro en sus dos cruces), y lo mismo ocurre con cualquier terna, ya que al quitar un anillo el ciclo se rompe y la cadena de cruces restante se puede desenredar. Sin embargo, con los cuatro presentes a la vez el ciclo de dependencias cierra sobre sí mismo y la figura queda entrelazada de forma inseparable, como un enlace de Brunnian de cuatro componentes.