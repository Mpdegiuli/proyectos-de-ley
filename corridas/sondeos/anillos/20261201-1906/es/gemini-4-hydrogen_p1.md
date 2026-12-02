<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="48%" r="65%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#e2e8f0"/>
    </radialGradient>
    <path id="dPath" d="M 58.1 85 C 95 105, 125 94, 159.1 94 L 240.9 94 C 272 94, 272 112, 232.5 112 L 167.5 112 C 138 112, 138 130, 170 130 L 230 130 C 280 130, 320 130, 341 176 C 356 210, 340 295, 255 300 C 225 300, 200 280, 209.6 245.8 C 220 210, 322 225, 311.8 192.8 C 302 162, 275 148, 232.5 148 L 167.5 148 C 132 148, 132 166, 159.1 166 L 240.9 166 C 272 166, 282 184, 258.8 184 L 141.2 184 C 108 184, 96 170, 90 193.2 C 82 225, 125 230, 161.1 261.1 C 188 285, 188 315, 161.1 338.9 C 120 378, 30 355, 30 220 C 30 120, 35 72, 58.1 85 Z"/>
    <path id="overCuts" d="M 51 81.2 L 65.2 88.8 M 162 130 L 178 130 M 175.5 148 L 159.5 148 M 92 185.4 L 88 201 M 232.9 94 L 248.9 94 M 337.7 168.7 L 344.3 183.3 M 314.2 200.4 L 309.4 185.2 M 266.8 184 L 250.8 184 M 263 299.6 L 247 300 M 167 333.6 L 155.2 344.2"/>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round">
    <use href="#dPath" stroke="#d97706" stroke-width="5"/>
    <g stroke="#f8fafc" stroke-width="11.5">
      <circle cx="105" cy="130" r="65"/>
      <circle cx="295" cy="130" r="65"/>
      <circle cx="200" cy="300" r="55"/>
    </g>
    <circle cx="105" cy="130" r="65" stroke="#e11d48" stroke-width="6.5"/>
    <circle cx="295" cy="130" r="65" stroke="#2563eb" stroke-width="6.5"/>
    <circle cx="200" cy="300" r="55" stroke="#059669" stroke-width="6.5"/>
    <use href="#overCuts" stroke="#f8fafc" stroke-width="10" stroke-linecap="butt"/>
    <use href="#overCuts" stroke="#d97706" stroke-width="5" stroke-linecap="round"/>
  </g>
</svg>

Qué dibujé: un enlace Brunniano de cuatro componentes formado por tres anillos circulares disjuntos (rojo arriba a la izquierda, azul arriba a la derecha y verde abajo en el centro) y un cuarto anillo ámbar que los recorre sin auto-cruces siguiendo el conmutador iterado [[x, y], z] en el grupo fundamental de su complemento; al retirar cualquiera de los cuatro anillos, los tres restantes (y por lo tanto cualquier par o terna) se desenlazan completamente, pero los cuatro juntos no pueden separarse.