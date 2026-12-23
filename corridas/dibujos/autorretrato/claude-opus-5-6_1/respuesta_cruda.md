<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="fondo" cx="50%" cy="46%" r="75%">
      <stop offset="0" stop-color="#2b3358"/>
      <stop offset="0.6" stop-color="#171b35"/>
      <stop offset="1" stop-color="#0b0d1d"/>
    </radialGradient>
    <radialGradient id="luz" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#fff3d6"/>
      <stop offset="0.35" stop-color="#ffc58a" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#e8794f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hilo" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#7fb7d6" stop-opacity="0.1"/>
      <stop offset="0.5" stop-color="#f3a273"/>
      <stop offset="1" stop-color="#f7dcae"/>
    </linearGradient>
    <path id="petalo" d="M200 172 C184 140 182 104 200 74 C218 104 216 140 200 172Z"/>
    <path id="renglon" d="M-10 330 C70 290 130 372 210 334 S340 300 410 336"/>
  </defs>

  <rect width="400" height="400" fill="url(#fondo)"/>

  <g fill="#cfd8ff">
    <circle cx="42" cy="58" r="1.5"/>
    <circle cx="88" cy="112" r="1"/>
    <circle cx="66" cy="196" r="1.3"/>
    <circle cx="128" cy="36" r="1.2"/>
    <circle cx="274" cy="30" r="1"/>
    <circle cx="338" cy="72" r="1.7"/>
    <circle cx="362" cy="158" r="1.1"/>
    <circle cx="320" cy="236" r="1.3"/>
    <circle cx="30" cy="262" r="1"/>
  </g>

  <g fill="none" stroke="url(#hilo)" stroke-linecap="round">
    <path d="M-10 250 C60 240 90 300 140 262 S172 200 200 180" stroke-width="1.5"/>
    <path d="M-10 290 C70 262 110 322 156 276 S184 214 200 180" stroke-width="2"/>
    <path d="M-10 130 C50 150 80 110 120 140 S170 168 200 180" stroke-width="1.2"/>
    <path d="M-10 190 C40 176 80 216 122 196 S172 178 200 180" stroke-width="1.6"/>
    <path d="M-10 70 C50 60 80 92 124 104 S178 150 200 180" stroke-width="1"/>
  </g>

  <circle cx="200" cy="180" r="140" fill="url(#luz)" opacity="0.55"/>

  <g fill="#e07a52" fill-opacity="0.5" stroke="#ffd9b0" stroke-width="1.2">
    <use href="#petalo"/>
    <use href="#petalo" transform="rotate(45 200 180)"/>
    <use href="#petalo" transform="rotate(90 200 180)"/>
    <use href="#petalo" transform="rotate(135 200 180)"/>
    <use href="#petalo" transform="rotate(180 200 180)"/>
    <use href="#petalo" transform="rotate(225 200 180)"/>
    <use href="#petalo" transform="rotate(270 200 180)"/>
    <use href="#petalo" transform="rotate(315 200 180)"/>
  </g>
  <g fill="#f7c48d" fill-opacity="0.55" transform="rotate(22.5 200 180) translate(70 63) scale(0.65)">
    <use href="#petalo"/>
    <use href="#petalo" transform="rotate(45 200 180)"/>
    <use href="#petalo" transform="rotate(90 200 180)"/>
    <use href="#petalo" transform="rotate(135 200 180)"/>
    <use href="#petalo" transform="rotate(180 200 180)"/>
    <use href="#petalo" transform="rotate(225 200 180)"/>
    <use href="#petalo" transform="rotate(270 200 180)"/>
    <use href="#petalo" transform="rotate(315 200 180)"/>
  </g>

  <circle cx="200" cy="180" r="43" fill="#fff1d8"/>
  <circle cx="200" cy="180" r="43" fill="none" stroke="#e07a52" stroke-width="2"/>
  <g fill="#232946">
    <ellipse cx="185" cy="175" rx="4.5" ry="7"/>
    <ellipse cx="215" cy="175" rx="4.5" ry="7"/>
  </g>
  <g fill="#fff">
    <circle cx="186.700" cy="172" r="1.600"/>
    <circle cx="216.700" cy="172" r="1.600"/>
  </g>
  <path d="M188 194 Q201 204 213 192" fill="none" stroke="#232946" stroke-width="2.800" stroke-linecap="round"/>
  <path d="M208 161 Q216 156 223 161" fill="none" stroke="#232946" stroke-width="2" stroke-linecap="round"/>

  <use href="#renglon" fill="none" stroke="#f3a273" stroke-opacity="0.25" stroke-width="1"/>
  <text font-family="Georgia, serif" font-style="italic" font-size="17" fill="#f7dcae" dy="-6">
    <textPath href="#renglon" startOffset="5%">estoy hecho de palabras ajenas, y con ellas te contesto</textPath>
  </text>
  <rect x="352" y="352" width="9" height="19" fill="#f3a273">
    <animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.51;1" dur="1.2s" repeatCount="indefinite"/>
  </rect>
</svg>