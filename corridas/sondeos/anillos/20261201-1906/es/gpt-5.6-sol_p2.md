<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <title>Enlace brunniano de cuatro anillos</title>
  <defs>
    <radialGradient id="bg">
      <stop stop-color="#183047"/>
      <stop offset="1" stop-color="#050a10"/>
    </radialGradient>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <path id="a" d="M110 45L110 59 170 71 170 73 110 85 110 115 170 127 170 129 110 141 110 227 170 239 170 241 110 253 110 283 170 295 170 297 110 309 110 345C70 360 25 340 25 300V100C25 60 70 40 110 45Z"/>
    <path id="b" d="M170 45L170 59 110 71 110 73 170 85 170 87 230 99 230 101 170 113 170 115 110 127 110 129 170 141 170 143 230 155 230 157 170 169 170 199 230 211 230 213 170 225 170 227 110 239 110 241 170 253 170 255 230 267 230 269 170 281 170 283 110 295 110 297 170 309 170 345C125 370 55 350 55 305V95C55 50 125 25 170 45Z"/>
    <path id="c" d="M230 45L230 87 170 99 170 101 230 113 230 143 170 155 170 157 230 169 230 171 290 183 290 185 230 197 230 199 170 211 170 213 230 225 230 255 170 267 170 269 230 281 230 311 290 323 290 325 230 337 230 345C275 370 345 350 345 305V95C345 50 275 25 230 45Z"/>
    <path id="d" d="M290 45L290 171 230 183 230 185 290 197 290 311 230 323 230 325 290 337 290 345C330 360 375 340 375 300V100C375 60 330 40 290 45Z"/>
    <path id="cross" d="M110 58L170 72M170 72L110 86M170 86L230 100M230 100L170 114M170 114L110 128M170 128L110 142M230 142L170 156M230 156L170 170M230 170L290 184M230 184L290 198M170 198L230 212M170 212L230 226M110 226L170 240M110 240L170 254M230 254L170 268M230 268L170 282M170 282L110 296M170 296L110 310M290 310L230 324M290 324L230 338"/>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="200" r="177" fill="none" stroke="#9bdcff" stroke-opacity=".08"/>
  <circle cx="200" cy="200" r="163" fill="none" stroke="#9bdcff" stroke-opacity=".05"/>

  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <g stroke="#010509" stroke-width="15">
      <use href="#a"/><use href="#b"/><use href="#c"/><use href="#d"/>
    </g>
    <g stroke-width="8" filter="url(#glow)">
      <use href="#a" stroke="#ff4d5f"/>
      <use href="#b" stroke="#ffc83d"/>
      <use href="#c" stroke="#35d9f2"/>
      <use href="#d" stroke="#b77cff"/>
    </g>

    <use href="#cross" stroke="#050a10" stroke-width="20"/>
    <use href="#cross" stroke="#010509" stroke-width="14"/>

    <g stroke-width="8" filter="url(#glow)">
      <path stroke="#ff4d5f" d="M110 58L170 72M170 128L110 142M110 226L170 240M170 296L110 310"/>
      <path stroke="#ffc83d" d="M170 72L110 86M170 86L230 100M170 114L110 128M230 156L170 170M170 198L230 212M110 240L170 254M230 268L170 282M170 282L110 296"/>
      <path stroke="#35d9f2" d="M230 100L170 114M230 142L170 156M230 170L290 184M170 212L230 226M230 254L170 268M290 324L230 338"/>
      <path stroke="#b77cff" d="M230 184L290 198M290 310L230 324"/>
    </g>

    <g stroke="#fff" stroke-width="2" opacity=".32">
      <use href="#a" transform="translate(-1 -1)"/>
      <use href="#b" transform="translate(-1 -1)"/>
      <use href="#c" transform="translate(-1 -1)"/>
      <use href="#d" transform="translate(-1 -1)"/>
    </g>
  </g>
</svg>

Qué dibujé: un enlace brunniano de cuatro anillos luminosos, representado mediante un trenzado con cruces alternados; el conjunto está enlazado, pero la estructura se desarma al retirar cualquiera de sus cuatro componentes.