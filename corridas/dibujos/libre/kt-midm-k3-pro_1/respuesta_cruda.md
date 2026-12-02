
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#ff9a9e;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#fad0c4;stop-opacity:1"/>
    </linearGradient>
    <linearGradient id="grad2" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#a18cd1;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#fbc2eb;stop-opacity:1"/>
    </linearGradient>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="3"/>
    </filter>
  </defs>
  <rect width="400" height="400" fill="url(#grad1)"/>
  <g filter="url(#blur)">
    <circle cx="120" cy="120" r="80" fill="url(#grad2)" opacity="0.8"/>
    <circle cx="280" cy="120" r="100" fill="url(#grad1)" opacity="0.7"/>
    <circle cx="200" cy="280" r="120" fill="url(#grad2)" opacity="0.6"/>
    <circle cx="120" cy="280" r="60" fill="url(#grad1)" opacity="0.9"/>
    <circle cx="280" cy="280" r="70" fill="url(#grad2)" opacity="0.85"/>
  </g>
  <path d="M50 350 Q200 100 350 350 T50 350" fill="none" stroke="#fff" stroke-width="4" opacity="0.5"/>
  <text x="200" y="380" font-family="Arial" font-size="30" text-anchor="middle" fill="#fff" opacity="0.8">Mi:dm</text>
</svg>