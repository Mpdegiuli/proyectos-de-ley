<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7ef9d4"/>
      <stop offset="45%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#f472b6"/>
    </linearGradient>
    <radialGradient id="bg" cx="50%" cy="38%" r="75%">
      <stop offset="0%" stop-color="#2b2350"/>
      <stop offset="55%" stop-color="#171331"/>
      <stop offset="100%" stop-color="#0b0918"/>
    </radialGradient>
    <filter id="glow" x="-35%" y="-35%" width="170%" height="170%">
      <feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#38bdf8" flood-opacity="0.35"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="205" r="168" fill="none" stroke="#ffffff" stroke-opacity="0.08" stroke-width="1.5" stroke-dasharray="4 11"/>
  <circle cx="200" cy="205" r="146" fill="none" stroke="#ffffff" stroke-opacity="0.05" stroke-width="1"/>

  <g filter="url(#glow)" fill="none" stroke="url(#grad)" stroke-linecap="round" stroke-linejoin="round">
    <path stroke-width="34" d="M 292 88 C 205 38 102 92 88 192 C 74 294 168 360 258 340 C 338 322 368 242 340 178 C 318 128 272 105 233 115 C 198 124 182 158 190 195 C 198 228 230 244 258 234"/>
    <path stroke-width="30" d="M 205 118 L 205 315 C 205 340 228 352 248 340 C 264 330 266 306 254 290"/>
    <path stroke-width="18" d="M 125 152 C 150 128 182 116 213 114"/>
  </g>

  <circle cx="205" cy="206" r="13" fill="url(#grad)"/>
  <path d="M 200 38 L 219 57 L 200 76 L 181 57 Z" fill="url(#grad)"/>
  <circle cx="107" cy="55" r="7" fill="#7ef9d4"/>
  <circle cx="293" cy="55" r="7" fill="#f472b6"/>
  <path d="M 130 315 C 165 340 215 348 252 333" fill="none" stroke="#ffffff" stroke-opacity="0.28" stroke-width="5" stroke-linecap="round"/>
</svg>