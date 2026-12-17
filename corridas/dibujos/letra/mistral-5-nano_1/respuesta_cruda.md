<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="35%" r="75%">
      <stop offset="0" stop-color="#26365c"/>
      <stop offset="1" stop-color="#0b1020"/>
    </radialGradient>
    <linearGradient id="letter" x1="80" y1="50" x2="320" y2="360" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#ffe8a3"/>
      <stop offset=".5" stop-color="#ffb454"/>
      <stop offset="1" stop-color="#ff6b6b"/>
    </linearGradient>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#000000" flood-opacity=".45"/>
    </filter>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="200" r="145" fill="none" stroke="#ffffff" stroke-opacity=".08" stroke-width="2"/>
  <circle cx="78" cy="82" r="5" fill="#ffb454"/>
  <circle cx="326" cy="96" r="3" fill="#ffe8a3"/>
  <path d="M200 45 L345 355 H270 L240 285 H160 L130 355 H55 Z M200 140 L165 225 H235 Z"
        fill="url(#letter)" fill-rule="evenodd" filter="url(#shadow)"
        stroke="#ffe8a3" stroke-opacity=".35" stroke-width="2" stroke-linejoin="round"/>
</svg>