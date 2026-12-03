<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="45%" r="70%">
      <stop offset="0%" stop-color="#1b2638"/>
      <stop offset="60%" stop-color="#0b111d"/>
      <stop offset="100%" stop-color="#04060b"/>
    </radialGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#6f8cb8" stop-opacity="0.28"/>
      <stop offset="70%" stop-color="#2b3d5c" stop-opacity="0.08"/>
      <stop offset="100%" stop-color="#000000" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="gTop" x1="120" y1="80" x2="280" y2="165" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#f2f7ff"/>
      <stop offset="22%" stop-color="#b9cce4"/>
      <stop offset="52%" stop-color="#637c9e"/>
      <stop offset="78%" stop-color="#273850"/>
      <stop offset="100%" stop-color="#0d1726"/>
    </linearGradient>
    <linearGradient id="gRight" x1="300" y1="120" x2="235" y2="305" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#f7faff"/>
      <stop offset="28%" stop-color="#aec3de"/>
      <stop offset="58%" stop-color="#526d91"/>
      <stop offset="82%" stop-color="#1d2c43"/>
      <stop offset="100%" stop-color="#0a1321"/>
    </linearGradient>
    <linearGradient id="gLeft" x1="95" y1="120" x2="165" y2="305" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#dce9f8"/>
      <stop offset="30%" stop-color="#91aac9"/>
      <stop offset="62%" stop-color="#3a5373"/>
      <stop offset="86%" stop-color="#17253a"/>
      <stop offset="100%" stop-color="#09111e"/>
    </linearGradient>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000000" flood-opacity="0.7"/>
    </filter>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="200" r="165" fill="url(#glow)"/>
  <g filter="url(#shadow)">
    <circle cx="200" cy="200" r="105" fill="none" stroke="#04070d" stroke-width="58"/>
    <path d="M109 147.5 A105 105 0 0 1 290.9 147.5" fill="none" stroke="url(#gTop)" stroke-width="46"/>
    <path d="M290.9 147.5 A105 105 0 0 1 200 305" fill="none" stroke="url(#gRight)" stroke-width="46"/>
    <path d="M200 305 A105 105 0 0 1 109 147.5" fill="none" stroke="url(#gLeft)" stroke-width="46"/>
    <path d="M109 147.5 A105 105 0 0 1 290.9 147.5" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.32" transform="translate(-3 -3)"/>
    <path d="M290.9 147.5 A105 105 0 0 1 200 305" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.28" transform="translate(3 -3)"/>
    <path d="M200 305 A105 105 0 0 1 109 147.5" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.28" transform="translate(-3 -3)"/>
    <path d="M267.5 119.6 L290.9 147.5" fill="none" stroke="#04070d" stroke-width="56" stroke-linecap="butt"/>
    <path d="M267.5 119.6 L290.9 147.5" fill="none" stroke="url(#gTop)" stroke-width="46" stroke-linecap="butt"/>
    <path d="M267.2 116.7 L290.6 144.6" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.32" stroke-linecap="butt"/>
    <path d="M235.9 298.7 L200 305" fill="none" stroke="#04070d" stroke-width="56" stroke-linecap="butt"/>
    <path d="M235.9 298.7 L200 305" fill="none" stroke="url(#gRight)" stroke-width="46" stroke-linecap="butt"/>
    <path d="M238.8 295.8 L202.9 302.1" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.28" stroke-linecap="butt"/>
    <path d="M96.6 181.8 L109 147.5" fill="none" stroke="#04070d" stroke-width="56" stroke-linecap="butt"/>
    <path d="M96.6 181.8 L109 147.5" fill="none" stroke="url(#gLeft)" stroke-width="46" stroke-linecap="butt"/>
    <path d="M93.7 178.9 L106.1 144.6" fill="none" stroke="#ffffff" stroke-width="2" opacity="0.28" stroke-linecap="butt"/>
  </g>
</svg>