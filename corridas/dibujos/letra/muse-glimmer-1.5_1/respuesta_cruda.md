<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="38%" r="75%">
      <stop offset="0%" stop-color="#2e2a6b"/>
      <stop offset="45%" stop-color="#1d1a4a"/>
      <stop offset="100%" stop-color="#0d0b2a"/>
    </radialGradient>
    <linearGradient id="gold" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fff3b0"/>
      <stop offset="28%" stop-color="#ffd94d"/>
      <stop offset="55%" stop-color="#e8a91c"/>
      <stop offset="78%" stop-color="#fff0a1"/>
      <stop offset="100%" stop-color="#c47f0a"/>
    </linearGradient>
    <linearGradient id="gold2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff7eb6"/>
      <stop offset="50%" stop-color="#ff4d8d"/>
      <stop offset="100%" stop-color="#ff9ec6"/>
    </linearGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffd94d" stop-opacity=".55"/>
      <stop offset="100%" stop-color="#ffd94d" stop-opacity="0"/>
    </radialGradient>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="10" stdDeviation="10" flood-color="#000000" flood-opacity="0.55"/>
    </filter>
    <filter id="soft" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="1.2"/>
    </filter>
    <path id="spark" d="M0 -14 C2 -4 4 -2 14 0 C4 2 2 4 0 14 C-2 4 -4 2 -14 0 C-4 -2 -2 -4 0 -14 Z"/>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="200" r="175" fill="url(#glow)"/>

  <g fill="#ffffff" opacity="0.12">
    <circle cx="52" cy="72" r="2.5"/><circle cx="352" cy="48" r="2"/><circle cx="368" cy="142" r="2.5"/>
    <circle cx="36" cy="208" r="2"/><circle cx="360" cy="272" r="2"/><circle cx="88" cy="338" r="2.5"/>
    <circle cx="318" cy="356" r="2.5"/><circle cx="200" cy="28" r="2"/><circle cx="118" cy="46" r="1.8"/>
    <circle cx="284" cy="38" r="1.8"/><circle cx="28" cy="122" r="1.8"/><circle cx="376" cy="212" r="1.8"/>
  </g>

  <rect x="22" y="22" width="356" height="356" rx="28" fill="none" stroke="#ffd94d" stroke-opacity="0.35" stroke-width="1.5"/>
  <rect x="30" y="30" width="340" height="340" rx="22" fill="none" stroke="#ffffff" stroke-opacity="0.08" stroke-width="1"/>

  <g opacity="0.9">
    <circle cx="66" cy="118" r="7" fill="none" stroke="#7ee8fa" stroke-width="2"/>
    <circle cx="66" cy="118" r="2" fill="#7ee8fa"/>
    <circle cx="338" cy="292" r="7" fill="none" stroke="#ff9ec6" stroke-width="2"/>
    <circle cx="338" cy="292" r="2" fill="#ff9ec6"/>
    <circle cx="334" cy="102" r="4" fill="#ffe9a8"/>
    <circle cx="62" cy="288" r="4" fill="#b8f1ff"/>
  </g>

  <g fill="#ffe9a8">
    <use href="#spark" transform="translate(96 78) scale(0.85)"/>
    <use href="#spark" transform="translate(308 76) scale(1.05)" fill="#ff9ec6"/>
    <use href="#spark" transform="translate(82 252) scale(0.7)" fill="#a8e6ff"/>
    <use href="#spark" transform="translate(324 246) scale(0.8)"/>
  </g>

  <!-- Letter A -->
  <g filter="url(#shadow)">
    <path fill="url(#gold)" fill-rule="evenodd" stroke="#fff8cf" stroke-width="3" stroke-linejoin="round"
      d="M200 64 L338 336 L270 336 L244 272 L156 272 L130 336 L62 336 Z M200 156 L234 244 L166 244 Z"/>
  </g>

  <path d="M156 272 L244 272 L244 272 L234 244 L166 244 Z" fill="url(#gold2)" opacity="0.18"/>

  <g filter="url(#soft)">
    <path d="M200 64 L338 336" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" opacity="0.28"/>
    <path d="M200 64 L62 336" fill="none" stroke="#7a4a00" stroke-width="4" stroke-linecap="round" opacity="0.25"/>
  </g>

  <g transform="translate(200 205)">
    <rect x="-18" y="-18" width="36" height="36" rx="9" transform="rotate(45)" fill="url(#gold2)" stroke="#ffffff" stroke-width="2.5"/>
    <circle r="6.5" fill="#ffffff"/>
    <circle r="3" fill="#ff2e7d"/>
  </g>

  <circle cx="200" cy="64" r="9" fill="#ffd94d" stroke="#fff3b0" stroke-width="2.5"/>
  <circle cx="200" cy="64" r="3.5" fill="#ffffff"/>

  <path d="M78 356 Q200 376 322 356" fill="none" stroke="url(#gold)" stroke-width="3" stroke-linecap="round"/>
  <path d="M96 348 Q200 364 304 348" fill="none" stroke="#ff7eb6" stroke-width="1.6" stroke-linecap="round" opacity="0.7"/>

  <g fill="#ffd94d">
    <circle cx="200" cy="361" r="4"/>
    <circle cx="96" cy="352" r="2.5" fill="#ff9ec6"/>
    <circle cx="304" cy="352" r="2.5" fill="#ff9ec6"/>
  </g>
</svg>