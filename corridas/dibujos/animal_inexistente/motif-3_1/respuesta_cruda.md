```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0f0f1a;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#1a1a2e;stop-opacity:1"/>
    </linearGradient>
    <radialGradient id="eyeGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" style="stop-color:#0ff;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#0000;stop-opacity:0"/>
    </radialGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect width="100%" height="100%" fill="url(#bg)"/>
  <ellipse cx="200" cy="200" rx="110" ry="70" fill="#8ff" stroke="#0ff" stroke-width="2"/>
  <circle cx="200" cy="130" r="45" fill="#8ff" stroke="#0ff" stroke-width="2"/>
  <circle cx="190" cy="125" r="18" fill="#000" stroke="#333" stroke-width="1"/>
  <circle cx="190" cy="125" r="8" fill="url(#eyeGlow)"/>
  <path d="M200 130 L205 70 L210 130 Z" fill="#fff" stroke="#fff" stroke-width="1" filter="url(#glow)"/>
  <path d="M200 100 Q260 40 320 100 L310 160 Q270 120 200 160 Z" fill="#f0f" stroke="#aaf" stroke-width="2"/>
  <path d="M200 100 Q140 40 80 100 L90 160 Q130 120 200 160 Z" fill="#0ff" stroke="#00f" stroke-width="2"/>
  <path d="M290 230 Q340 210 380 250 Q350 270 290 250 Z" fill="#0ff" stroke="#00f" stroke-width="1"/>
  <circle cx="185" cy="280" r="12" fill="#0ff" stroke="#00f" stroke-width="1"/>
  <circle cx="215" cy="280" r="12" fill="#0ff" stroke="#00f" stroke-width="1"/>
  <g fill="#fff" stroke="#fff" stroke-width="1">
    <polygon points="60,350 66,342 76,342 69,332 74,322 83,332 74,342 80,350 72,360 77,370 66,360 69,350"/>
    <polygon points="340,30 346,22 356,22 349,12 353,2 361,12 353,22 359,30 351,40 355,50 346,40 349,30"/>
  </g>
</svg>
```