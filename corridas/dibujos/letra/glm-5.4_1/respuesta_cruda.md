<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="36%" r="90%">
      <stop offset="0" stop-color="#2c3e6e"/>
      <stop offset="1" stop-color="#0b0f22"/>
    </radialGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#f5c542" stop-opacity=".22"/>
      <stop offset="1" stop-color="#f5c542" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffedb0"/>
      <stop offset=".45" stop-color="#f2b53a"/>
      <stop offset="1" stop-color="#a86f10"/>
    </linearGradient>
    <linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" y1="70" x2="0" y2="215">
      <stop offset="0" stop-color="#ffffff" stop-opacity=".5"/>
      <stop offset="1" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <filter id="sh" x="-40%" y="-40%" width="180%" height="180%">
      <feDropShadow dx="0" dy="14" stdDeviation="14" flood-color="#000000" flood-opacity=".55"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="205" r="170" fill="url(#glow)"/>
  <circle cx="200" cy="200" r="158" fill="none" stroke="#f2b53a" stroke-opacity=".28" stroke-width="1.5" stroke-dasharray="1 7" stroke-linecap="round"/>
  <circle cx="200" cy="200" r="172" fill="none" stroke="#f2b53a" stroke-opacity=".12"/>

  <path d="M96 96l2.6 7.4 7.4 2.6-7.4 2.6-2.6 7.4-2.6-7.4-7.4-2.6 7.4-2.6z" fill="#ffe9a3" opacity=".9"/>
  <path d="M318 268l2 5.6 5.6 2-5.6 2-2 5.6-2-5.6-5.6-2 5.6-2z" fill="#ffe9a3" opacity=".75"/>
  <path d="M72 250l1.6 4.4 4.4 1.6-4.4 1.6-1.6 4.4-1.6-4.4-4.4-1.6 4.4-1.6z" fill="#ffd97a" opacity=".6"/>
  <circle cx="320" cy="120" r="3" fill="#f2b53a" opacity=".65"/>
  <circle cx="86" cy="316" r="2.5" fill="#f2b53a" opacity=".55"/>
  <circle cx="345" cy="196" r="2" fill="#ffe9a3" opacity=".5"/>
  <circle cx="58" cy="150" r="2" fill="#ffe9a3" opacity=".45"/>

  <ellipse cx="200" cy="344" rx="128" ry="13" fill="#000000" opacity=".35"/>

  <g filter="url(#sh)">
    <path d="M183 70 L217 70 L322 330 L262 330 L238 265 L162 265 L138 330 L78 330 Z M200 130 L226 225 L174 225 Z" fill="url(#gold)" fill-rule="evenodd" stroke="#6b4708" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M183 70 L217 70 L322 330 L262 330 L238 265 L162 265 L138 330 L78 330 Z M200 130 L226 225 L174 225 Z" fill="url(#shine)" fill-rule="evenodd"/>
  </g>

  <circle cx="188" cy="82" r="4" fill="#ffffff" opacity=".8"/>
  <circle cx="197" cy="74" r="2.2" fill="#ffffff" opacity=".9"/>
</svg>