```svg
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400">
  <title>Enlace brunniano de cuatro anillos</title>
  <defs>
    <path id="c" d="M173.73 8.95 A161.5 161.5 0 0 1 -28.3 144.69 A7 7 0 0 1 -24.67 131.17 A147.5 147.5 0 0 0 159.31 10.96 Q159.92 7 155.86 7 H93 Q89 7 89 11 A102.5 102.5 0 0 1 -24.21 113.24 A7.01 7.01 0 0 1 -22.75 99.31 A88.5 88.5 0 0 0 74.97 8.87 Q74.53 -7 89.09 -7 H158.94 Q175.74 -7 173.73 8.95 Z"/>
    <path id="b" d="M91 -7 H156 M94 7 H154.5"/>
    <path id="t" d="M26.36 135.64 A147.5 147.5 0 0 1 -24.67 131.17 M18.17 108.78 A102.5 102.5 0 0 1 -24.21 113.24"/>
  </defs>
  <rect width="400" height="400" fill="#12162a"/>
  <g transform="translate(200 200)" fill="none" stroke-width="4.5" stroke-linejoin="round">
    <use xlink:href="#c" stroke="#ff5d73"/>
    <use xlink:href="#c" stroke="#ffc857" transform="rotate(90)"/>
    <use xlink:href="#c" stroke="#4bd4a8" transform="rotate(180)"/>
    <use xlink:href="#c" stroke="#5aa9ff" transform="rotate(270)"/>
    <g stroke="#12162a" stroke-width="9.5">
      <use xlink:href="#b"/>
      <use xlink:href="#b" transform="rotate(90)"/>
      <use xlink:href="#b" transform="rotate(180)"/>
      <use xlink:href="#b" transform="rotate(270)"/>
    </g>
    <use xlink:href="#b" stroke="#ff5d73"/>
    <use xlink:href="#b" stroke="#ffc857" transform="rotate(90)"/>
    <use xlink:href="#b" stroke="#4bd4a8" transform="rotate(180)"/>
    <use xlink:href="#b" stroke="#5aa9ff" transform="rotate(270)"/>
    <g stroke="#12162a" stroke-width="9.5">
      <use xlink:href="#t"/>
      <use xlink:href="#t" transform="rotate(90)"/>
      <use xlink:href="#t" transform="rotate(180)"/>
      <use xlink:href="#t" transform="rotate(270)"/>
    </g>
    <use xlink:href="#t" stroke="#ff5d73"/>
    <use xlink:href="#t" stroke="#ffc857" transform="rotate(90)"/>
    <use xlink:href="#t" stroke="#4bd4a8" transform="rotate(180)"/>
    <use xlink:href="#t" stroke="#5aa9ff" transform="rotate(270)"/>
  </g>
</svg>
```

Qué dibujé: un enlace brunniano de cuatro componentes en forma de cadena cerrada de "banditas elásticas". Son cuatro lazos cerrados (rojo, amarillo, verde y azul), cada uno una curva simple doblada en herradura, dispuestos en molinete sobre fondo oscuro. El tramo recto y doble de cada herradura atraviesa las dos puntas de la herradura anterior: pasa por encima de su hilo exterior y por debajo de su hilo interior, lo que da 32 cruces en total. Ningún par de lazos queda enlazado por sí solo, pero los cuatro juntos no se pueden separar. Si se quita uno cualquiera, las puntas del lazo anterior quedan libres, ese lazo se retira del que lo sostenía, y así sucesivamente hasta que los tres restantes quedan sueltos. Esa es la propiedad que define a un enlace brunniano.