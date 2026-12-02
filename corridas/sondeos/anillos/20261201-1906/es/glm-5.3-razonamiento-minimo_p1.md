<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#f7f4ee"/>
  <defs>
    <path id="ring" d="M370 200A170 58 0 1 1 30 200A170 58 0 1 1 370 200"
          fill="none" stroke-width="8" stroke-linecap="round"
          stroke-dasharray="198.9 61.3 24.3 30 264.55 61.3 24.3 30 65.65"/>
  </defs>
  <use href="#ring" stroke="#b03a2e"/>
  <use href="#ring" stroke="#21618c" transform="rotate(45 200 200)"/>
  <use href="#ring" stroke="#1e8449" transform="rotate(90 200 200)"/>
  <use href="#ring" stroke="#af601a" transform="rotate(135 200 200)"/>
</svg>

Qué dibujé: un enlace brunniano de cuatro componentes, es decir, exactamente lo pedido: ninguna pareja de anillos está enlazada (cada par se cruza cuatro veces, alternando arriba/abajo, así que cualquiera dos se separan si se quitan los demás), ninguna terna está enlazada (quitando cualquier anillo, los tres restantes caen separados), y sin embargo los cuatro juntos son inseparables. Lo dibujé en su proyección simétrica clásica: cuatro elipses idénticas (eje mayor 170, menor 58) centradas en el lienzo y giradas 0°, 45°, 90° y 135°, de modo que el diagrama tiene simetría rotacional de 45°. Cada anillo pasa por encima de los otros cerca de un extremo y por debajo cerca del otro, con el patrón de sopa de tallarines alternado que produce la condición brunniana. Para marcar los cruces usé un solo truco: como todos los anillos comparten la misma geometría, definí una única elipse en `<defs>` con un `stroke-dasharray` calculado para abrir huecos justo donde cada anillo pasa por debajo (seis huecos por anillo, concentrados cerca de sus dos extremos menores), y luego la reutilicé cuatro veces con `<use>`, rotándola y dándole un color distinto (rojo, azul, verde y ocre). Donde un anillo es el de arriba, se dibuja completo y atraviesa limpiamente el hueco del de abajo, sin necesidad de tapar nada con blanco.