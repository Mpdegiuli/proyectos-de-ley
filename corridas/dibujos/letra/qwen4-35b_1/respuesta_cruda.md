<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400" role="img" aria-label="Letra A mayúscula">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#232c4f"/>
      <stop offset="0.55" stop-color="#131a33"/>
      <stop offset="1" stop-color="#080c1c"/>
    </linearGradient>
    <linearGradient id="gold" x1="0.1" y1="0" x2="0.9" y2="1">
      <stop offset="0" stop-color="#fff4cf"/>
      <stop offset="0.35" stop-color="#f7cf62"/>
      <stop offset="0.72" stop-color="#e0a02a"/>
      <stop offset="1" stop-color="#a86a12"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.45" r="0.5">
      <stop offset="0" stop-color="#f5c455" stop-opacity="0.35"/>
      <stop offset="0.6" stop-color="#f5c455" stop-opacity="0.08"/>
      <stop offset="1" stop-color="#f5c455" stop-opacity="0"/>
    </radialGradient>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="7" stdDeviation="9" flood-color="#000000" flood-opacity="0.5"/>
    </filter>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3"/>
    </filter>
  </defs>

  <rect x="0" y="0" width="400" height="400" rx="30" fill="url(#bg)"/>

  <!-- marco y anillo decorativo -->
  <rect x="14" y="14" width="372" height="372" rx="22" fill="none" stroke="#ffffff" stroke-opacity="0.14" stroke-width="1.5"/>
  <circle cx="200" cy="196" r="146" fill="none" stroke="#ffffff" stroke-opacity="0.10" stroke-width="1"/>
  <circle cx="200" cy="196" r="138" fill="none" stroke="#f0c65e" stroke-opacity="0.18" stroke-width="0.8" stroke-dasharray="2 8"/>

  <circle cx="200" cy="200" r="160" fill="url(#halo)"/>

  <!-- puntitos decorativos -->
  <g fill="#f7d488">
    <circle cx="60" cy="70" r="2.5" opacity="0.55"/>
    <circle cx="86" cy="120" r="1.6" opacity="0.35"/>
    <circle cx="338" cy="86" r="2" opacity="0.45"/>
    <circle cx="312" cy="132" r="1.4" opacity="0.3"/>
    <circle cx="52" cy="288" r="1.8" opacity="0.35"/>
    <circle cx="344" cy="272" r="2.2" opacity="0.4"/>
    <circle cx="200" cy="46" r="2" opacity="0.5"/>
    <circle cx="120" cy="52" r="1.3" opacity="0.3"/>
    <circle cx="286" cy="42" r="1.3" opacity="0.3"/>
  </g>

  <!-- letra A -->
  <g filter="url(#shadow)">
    <!-- patas y punto -->
    <path d="M 92 336 L 200 74 L 308 336"
          fill="none" stroke="url(#gold)" stroke-width="42"
          stroke-linejoin="miter" stroke-miterlimit="8" stroke-linecap="butt"/>
    <!-- travesaño -->
    <path d="M 118 252 L 282 252"
          fill="none" stroke="url(#gold)" stroke-width="26" stroke-linecap="butt"/>
    <!-- serifa en los pies -->
    <path d="M 64 332 L 122 332" fill="none" stroke="url(#gold)" stroke-width="13" stroke-linecap="round"/>
    <path d="M 278 332 L 336 332" fill="none" stroke="url(#gold)" stroke-width="13" stroke-linecap="round"/>
  </g>

  <!-- brillo biselado interior -->
  <path d="M 106 327 L 198 104" fill="none" stroke="#fff8e2" stroke-opacity="0.28" stroke-width="7" stroke-linecap="round" filter="url(#soft)"/>
  <path d="M 128 246 L 272 246" fill="none" stroke="#fff8e2" stroke-opacity="0.22" stroke-width="4" stroke-linecap="round"/>

  <!-- línea de base -->
  <path d="M 52 356 L 348 356" stroke="#f0c65e" stroke-opacity="0.35" stroke-width="1.2" stroke-linecap="round"/>
  <text x="200" y="378" text-anchor="middle" font-family="Georgia, 'Times New Roman', serif" font-size="13" letter-spacing="6" fill="#e8d3a5" fill-opacity="0.6">A a</text>
</svg>