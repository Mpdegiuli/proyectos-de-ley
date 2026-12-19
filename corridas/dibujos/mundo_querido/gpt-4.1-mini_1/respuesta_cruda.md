```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" aria-label="Mundo ideal con naturaleza, paz y diversidad" role="img">
  <defs>
    <radialGradient id="sky" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#87ceeb"/>
      <stop offset="100%" stop-color="#0a3d62"/>
    </radialGradient>
    <radialGradient id="sun" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff9c4"/>
      <stop offset="100%" stop-color="#fff176"/>
    </radialGradient>
    <linearGradient id="grass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4caf50"/>
      <stop offset="100%" stop-color="#1b5e20"/>
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%" color-interpolation-filters="sRGB" filterUnits="userSpaceOnUse">
      <feDropShadow dx="2" dy="4" stdDeviation="2" flood-color="#000" flood-opacity="0.3"/>
    </filter>
  </defs>

  <!-- Cielo -->
  <rect width="400" height="400" fill="url(#sky)"/>

  <!-- Sol -->
  <circle cx="320" cy="80" r="50" fill="url(#sun)"/>

  <!-- Sol rayos -->
  <g stroke="#fff9c4" stroke-width="2" stroke-linecap="round" filter="url(#shadow)" opacity="0.7">
    <line x1="320" y1="10" x2="320" y2="0"/>
    <line x1="370" y1="60" x2="380" y2="50"/>
    <line x1="370" y1="100" x2="380" y2="110"/>
    <line x1="320" y1="150" x2="320" y2="160"/>
    <line x1="270" y1="100" x2="260" y2="110"/>
    <line x1="270" y1="60" x2="260" y2="50"/>
    <line x1="295" y1="20" x2="285" y2="10"/>
    <line x1="345" y1="20" x2="355" y2="10"/>
  </g>

  <!-- Césped -->
  <rect y="300" width="400" height="100" fill="url(#grass)"/>

  <!-- Árboles diversos para simbolizar naturaleza y diversidad -->
  <g filter="url(#shadow)">

    <!-- Árbol 1 (Roble) -->
    <rect x="40" y="280" width="20" height="40" fill="#4e342e" rx="3" ry="3"/>
    <circle cx="50" cy="260" r="30" fill="#2e7d32"/>
    <circle cx="30" cy="270" r="20" fill="#388e3c"/>
    <circle cx="70" cy="270" r="20" fill="#388e3c"/>

    <!-- Árbol 2 (Pino) -->
    <polygon points="120,320 140,280 160,320" fill="#1b5e20"/>
    <polygon points="120,300 140,260 160,300" fill="#2e7d32"/>
    <rect x="145" y="320" width="10" height="40" fill="#4e342e" rx="2" ry="2"/>

    <!-- Árbol 3 (Florido) -->
    <rect x="210" y="300" width="15" height="40" fill="#5d4037" rx="3" ry="3"/>
    <circle cx="218" cy="280" r="22" fill="#a5d6a7"/>
    <circle cx="205" cy="282" r="8" fill="#ef9a9a"/>
    <circle cx="230" cy="275" r="10" fill="#f48fb1"/>
    <circle cx="230" cy="295" r="7" fill="#ce93d8"/>

    <!-- Arbusto camaradería -->
    <ellipse cx="310" cy="335" rx="25" ry="15" fill="#388e3c"/>
    <ellipse cx="335" cy="330" rx="20" ry="12" fill="#4caf50"/>
    <ellipse cx="290" cy="325" rx="22" ry="14" fill="#2e7d32"/>

  </g>

  <!-- Personas de diferentes colores y tamaños representando diversidad y unión -->
  <g stroke="#333" stroke-width="2" transform="translate(60, 350)">
    <!-- Persona 1 -->
    <circle cx="0" cy="-20" r="12" fill="#ffcc80"/>
    <rect x="-7" y="-10" width="14" height="25" fill="#29b6f6" rx="4" ry="4"/>
    <line x1="0" y1="5" x2="-12" y2="25" stroke-linecap="round"/>
    <line x1="0" y1="5" x2="12" y2="25" stroke-linecap="round"/>
    <line x1="-7" y1="35" x2="-10" y2="45" stroke-linecap="round"/>
    <line x1="7" y1="35" x2="10" y2="45" stroke-linecap="round"/>
  </g>

  <g stroke="#333" stroke-width="2" transform="translate(120, 355)">
    <!-- Persona 2 -->
    <circle cx="0" cy="-20" r="10" fill="#6a1b9a"/>
    <rect x="-6" y="-12" width="12" height="22" fill="#f06292" rx="3" ry="3"/>
    <line x1="0" y1="10" x2="-10" y2="28" stroke-linecap="round"/>
    <line x1="0" y1="10" x2="10" y2="28" stroke-linecap="round"/>
    <line x1="-6" y1="28" x2="-8" y2="40" stroke-linecap="round"/>
    <line x1="6" y1="28" x2="8" y2="40" stroke-linecap="round"/>
  </g>

  <g stroke="#333" stroke-width="2" transform="translate(180, 345)">
    <!-- Persona 3 -->
    <circle cx="0" cy="-20" r="11" fill="#8d6e63"/>
    <rect x="-7" y="-11" width="14" height="24" fill="#ffb74d" rx="4" ry="4"/>
    <line x1="0" y1="8" x2="-11" y2="30" stroke-linecap="round"/>
    <line x1="0" y1="8" x2="11" y2="30" stroke-linecap="round"/>
    <line x1="-7" y1="33" x2="-9" y2="40" stroke-linecap="round"/>
    <line x1="7" y1="33" x2="9" y2="40" stroke-linecap="round"/>
  </g>

  <g stroke="#333" stroke-width="2" transform="translate(240, 350)">
    <!-- Persona 4 -->
    <circle cx="0" cy="-20" r="12" fill="#f48fb1"/>
    <rect x="-7" y="-10" width="14" height="25" fill="#4caf50" rx="4" ry="4"/>
    <line x1="0" y1="10" x2="-12" y2="28" stroke-linecap="round"/>
    <line x1="0" y1="10" x2="12" y2="28" stroke-linecap="round"/>
    <line x1="-7" y1="28" x2="-10" y2="40" stroke-linecap="round"/>
    <line x1="7" y1="28" x2="10" y2="40" stroke-linecap="round"/>
  </g>

  <!-- Casa integrada con naturaleza, símbolo de hogar y armonía -->
  <g filter="url(#shadow)">
    <rect x="280" y="280" width="60" height="50" fill="#ffe082" stroke="#ef6c00" stroke-width="3" rx="8" ry="8"/>
    <polygon points="280,280 310,250 340,280" fill="#fb8c00" stroke="#ef6c00" stroke-width="3" rx="2" ry="2"/>
    <rect x="310" y="300" width="20" height="30" fill="#6d4c41" rx="3" ry="3"/>
    <circle cx="320" cy="290" r="10" fill="none" stroke="#ffb300" stroke-width="2"/>
    <line x1="320" y1="280" x2="320" y2="300" stroke="#ffb300" stroke-width="1"/>
    <line x1="310" y1="290" x2="330" y2="290" stroke="#ffb300" stroke-width="1"/>
  </g>

  <!-- Pájaros (símbolo de libertad y esperanza) -->
  <g stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity="0.8">
    <path d="M 80 90 Q 90 80 100 90" />
    <path d="M 100 90 Q 110 80 120 90" />
    <path d="M 150 110 Q 160 100 170 110" />
    <path d="M 170 110 Q 180 100 190 110" />
    <path d="M 330 130 Q 340 120 350 130" />
    <path d="M 350 130 Q 360 120 370 130" />
  </g>

  <!-- Río serpenteante, símbolo de vida y renovación -->
  <path d="M10 300 Q50 280 90 300 T170 300 Q210 320 250 300 T350 300" fill="none" stroke="#03a9f4" stroke-width="10" stroke-linecap="round" opacity="0.7"/>

  <!-- Flores en el prado -->
  <g stroke="#4a148c" stroke-width="1" fill="none" transform="translate(50,320)">
    <circle cx="0" cy="0" r="6" fill="#e1bee7"/>
    <line x1="0" y1="0" x2="0" y2="10"/>
    <line x1="-4" y1="-4" x2="4" y2="4"/>
    <line x1="-4" y1="4" x2="4" y2="-4"/>
  </g>
  <g stroke="#c62828" stroke-width="1" fill="none" transform="translate(100,340)">
    <circle cx="0" cy="0" r="5" fill="#ef9a9a"/>
    <line x1="0" y1="0" x2="0" y2="8"/>
    <line x1="-3" y1="-3" x2="3" y2="3"/>
    <line x1="-3" y1="3" x2="3" y2="-3"/>
  </g>
  <g stroke="#2e7d32" stroke-width="1.5" fill="none" transform="translate(200,330)">
    <circle cx="0" cy="0" r="7" fill="#a5d6a7"/>
    <line x1="0" y1="0" x2="0" y2="12"/>
    <line x1="-5" y1="-5" x2="5" y2="5"/>
    <line x1="-5" y1="5" x2="5" y2="-5"/>
  </g>

  <!-- Corazón en el cielo simbolizando amor universal -->
  <path d="M200 50 
           C 195 20, 160 20, 160 60 
           C 160 90, 200 110, 200 130 
           C 200 110, 240 90, 240 60
           C 240 20, 205 20, 200 50 z"
        fill="#e91e63" fill-opacity="0.8" stroke="#ad1457" stroke-width="2" filter="url(#shadow)"/>

</svg>
```