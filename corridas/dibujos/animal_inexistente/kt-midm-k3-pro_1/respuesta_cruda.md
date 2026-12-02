
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
<defs>
  <linearGradient id="bodyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
    <stop offset="0%" stop-color="#ff9a9e"/>
    <stop offset="100%" stop-color="#fad0c4"/>
  </linearGradient>
  <linearGradient id="wingGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="#a18cd1"/>
    <stop offset="100%" stop-color="#fbc2eb"/>
  </linearGradient>
  <filter id="glow">
    <feGaussianBlur stdDeviation="3" result="blur"/>
    <feMerge>
      <feMergeNode in="blur"/>
      <feMergeNode in="SourceGraphic"/>
    </feMerge>
  </filter>
</defs>
<g filter="url(#glow)">
  <ellipse cx="200" cy="210" rx="110" ry="90" fill="url(#bodyGrad)" stroke="#d56797" stroke-width="4"/>
  <path d="M150 150 Q190 80 250 150" fill="none" stroke="url(#wingGrad)" stroke-width="12" stroke-linecap="round"/>
  <circle cx="180" cy="190" r="15" fill="#fff"/>
  <circle cx="180" cy="190" r="6" fill="#000"/>
  <circle cx="220" cy="190" r="15" fill="#fff"/>
  <circle cx="220" cy="190" r="6" fill="#000"/>
  <path d="M165 260 Q190 310 205 260 Q220 250 235 260" fill="none" stroke="#d56797" stroke-width="6" stroke-linecap="round"/>
  <path d="M210 260 L210 300 L190 340 L200 350 L210 340 L230 350 L240 340 L240 300 Z" fill="#ffb3b3" stroke="#d56797" stroke-width="2"/>
  <ellipse cx="200" cy="210" rx="30" ry="20" fill="#ffb3b3" opacity="0.6"/>
</g>
</svg>