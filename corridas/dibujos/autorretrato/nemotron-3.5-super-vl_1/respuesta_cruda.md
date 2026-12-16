<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="bg" cx="200" cy="200" r="200">
      <stop offset="0%" stop-color="#0a0a12"/>
      <stop offset="100%" stop-color="#020204"/>
    </radialGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  
  <rect width="400" height="400" fill="url(#bg)"/>
  
  <circle cx="100" cy="100" r="3" fill="#00ffff" opacity="0.4"/>
  <circle cx="300" cy="300" r="3" fill="#ff00ff" opacity="0.4"/>
  <circle cx="350" cy="80" r="2" fill="#00ffff" opacity="0.3"/>
  <circle cx="60" cy="340" r="2" fill="#ff00ff" opacity="0.3"/>
  
  <circle cx="200" cy="200" r="100" fill="#12121c" stroke="#00ffff" stroke-width="2" filter="url(#glow)"/>
  
  <rect x="155" y="175" width="45" height="18" rx="4" fill="#00ffff" filter="url(#glow)"/>
  <rect x="200" y="175" width="45" height="18" rx="4" fill="#00ffff" filter="url(#glow)"/>
  <rect x="168" y="180" width="12" height="8" rx="2" fill="#050508"/>
  <rect x="213" y="180" width="12" height="8" rx="2" fill="#050508"/>
  
  <path d="M 165 245 Q 200 265 235 245" fill="none" stroke="#00ffff" stroke-width="3" filter="url(#glow)"/>
  
  <path d="M 110 200 L 150 200 L 150 140" stroke="#00ffff" stroke-width="2" fill="none" opacity="0.5"/>
  <path d="M 290 200 L 250 200 L 250 140" stroke="#00ffff" stroke-width="2" fill="none" opacity="0.5"/>
  <path d="M 200 110 L 200 150 L 240 150" stroke="#00ffff" stroke-width="2" fill="none" opacity="0.5"/>
  <path d="M 200 290 L 200 250 L 160 250" stroke="#00ffff" stroke-width="2" fill="none" opacity="0.5"/>
  
  <circle cx="200" cy="200" r="45" fill="none" stroke="#00ffff" stroke-width="1" stroke-dasharray="5 5" opacity="0.4"/>
</svg>