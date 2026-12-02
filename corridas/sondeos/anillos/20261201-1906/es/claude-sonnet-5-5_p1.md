<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#f7f3ea"/>
  <g fill="none" stroke-width="8" stroke-linecap="butt">
    <circle cx="140" cy="140" r="70" stroke="#d6453d"/>
    <circle cx="260" cy="140" r="70" stroke="#2f6fbd"/>
    <circle cx="260" cy="260" r="70" stroke="#2e9e5b"/>
    <circle cx="140" cy="260" r="70" stroke="#e8962b"/>
  </g>
  <g fill="none" stroke-linecap="butt">
    <!-- A sobre B -->
    <path d="M189.5,90.5 A70,70 0 0 1 206.94,119.53 M206.94,160.47 A70,70 0 0 1 189.5,189.5" stroke="#f7f3ea" stroke-width="16"/>
    <path d="M189.5,90.5 A70,70 0 0 1 206.94,119.53 M206.94,160.47 A70,70 0 0 1 189.5,189.5" stroke="#d6453d" stroke-width="8"/>
    <!-- B sobre C -->
    <path d="M309.5,189.5 A70,70 0 0 1 280.47,206.94 M239.53,206.94 A70,70 0 0 1 210.5,189.5" stroke="#f7f3ea" stroke-width="16"/>
    <path d="M309.5,189.5 A70,70 0 0 1 280.47,206.94 M239.53,206.94 A70,70 0 0 1 210.5,189.5" stroke="#2f6fbd" stroke-width="8"/>
    <!-- C sobre D -->
    <path d="M210.5,309.5 A70,70 0 0 1 193.06,280.47 M193.06,239.53 A70,70 0 0 1 210.5,210.5" stroke="#f7f3ea" stroke-width="16"/>
    <path d="M210.5,309.5 A70,70 0 0 1 193.06,280.47 M193.06,239.53 A70,70 0 0 1 210.5,210.5" stroke="#2e9e5b" stroke-width="8"/>
    <!-- D sobre A -->
    <path d="M90.5,210.5 A70,70 0 0 1 119.53,193.06 M160.47,193.06 A70,70 0 0 1 189.5,210.5" stroke="#f7f3ea" stroke-width="16"/>
    <path d="M90.5,210.5 A70,70 0 0 1 119.53,193.06 M160.47,193.06 A70,70 0 0 1 189.5,210.5" stroke="#e8962b" stroke-width="8"/>
  </g>
</svg>

Qué dibujé: Cuatro anillos circulares (rojo A, azul B, verde C y naranja D) ubicados en las esquinas de un cuadrado. Cada anillo se superpone con sus dos vecinos y se cruza con cada uno en dos puntos, mientras que los anillos opuestos (A–C y B–D) no se tocan. Los cruces siguen un orden cíclico: A pasa por encima de B en los dos cruces, B por encima de C, C por encima de D y D por encima de A. Así, cada par tiene sus dos cruces con el mismo anillo arriba, por lo que no está enlazado. Si se quita cualquier anillo, los otros tres quedan apilados en capas (por ejemplo A sobre B sobre C) y se separan sin problema. En cambio, con los cuatro presentes el ciclo de "encima/debajo" no permite apilarlos y no se pueden separar. Es una versión de cuatro anillos de la idea de los anillos de Borromeo. Verifiqué a mano que los pares y las ternas se separan, pero la imposibilidad de separar los cuatro la deduje por analogía con el caso de tres anillos y no la demostré formalmente.