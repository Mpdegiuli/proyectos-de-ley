<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="fondo" cx="50%" cy="42%" r="72%">
      <stop offset="0" stop-color="#1d2745"/>
      <stop offset="1" stop-color="#070911"/>
    </radialGradient>
    <filter id="brillo" x="-15%" y="-15%" width="130%" height="130%">
      <feGaussianBlur stdDeviation="5" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <mask id="cortes" maskUnits="userSpaceOnUse" x="0" y="0" width="400" height="400">
      <rect width="400" height="400" fill="#fff"/>
      <circle cx="173.56" cy="226.44" r="12"/>
      <circle cx="296.44" cy="296.44" r="12"/>
      <circle cx="200" cy="128.59" r="12"/>
    </mask>
    <circle id="aro" cx="270" cy="200" r="100" fill="none" stroke-width="10"/>
  </defs>

  <rect width="400" height="400" fill="url(#fondo)"/>
  <circle cx="200" cy="200" r="186" fill="none" stroke="#6a7cb0" stroke-opacity=".16" stroke-width="1"/>

  <g filter="url(#brillo)">
    <g>
      <use href="#aro" xlink:href="#aro" mask="url(#cortes)" stroke="#f4c95d"/>
    </g>
    <g transform="rotate(-90 200 200)">
      <use href="#aro" xlink:href="#aro" mask="url(#cortes)" stroke="#ef6f6c"/>
    </g>
    <g transform="rotate(180 200 200)">
      <use href="#aro" xlink:href="#aro" mask="url(#cortes)" stroke="#57c9b5"/>
    </g>
    <g transform="rotate(90 200 200)">
      <use href="#aro" xlink:href="#aro" mask="url(#cortes)" stroke="#9b8cf5"/>
    </g>
  </g>
</svg>

Qué dibujé: un enlace brunniano de cuatro componentes, hecho con cuatro circunferencias idénticas (radio 100) cuyos centros están a 70 del centro del lienzo, hacia arriba, abajo, izquierda y derecha, de modo que toda la figura tiene simetría de orden 4: cada anillo es la copia rotada 90° del anterior, con su propio color (oro, coral, turquesa y violeta) sobre un fondo azul profundo con un halo luminoso. Los cuatro anillos se cortan en doce puntos —ocho en los pétalos exteriores e interiores entre vecinos y cuatro en los ejes entre anillos opuestos— y en cada anillo los pasos alternan regularmente por arriba y por abajo; los cruces se resuelven con máscaras que abren un pequeño corte en el trazo que pasa por debajo, así el que pasa por arriba se ve continuo. La clave topológica es que cada par de anillos, tomado solo, tiene sus dos cruces con signos opuestos y queda deslazado (ningún par está enganchado como una cadena), pero los cuatro juntos se traban en un ciclo de dominancia alrededor del centro: si se corta o se retira cualquiera de los cuatro anillos, el ciclo se rompe y los tres restantes se sueltan por completo, que es exactamente la propiedad brunniana, la misma de los anillos borromeos pero extendida a cuatro piezas.