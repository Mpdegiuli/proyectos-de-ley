```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#ff6f61;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#6b4226;stop-opacity:1" />
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>
  <rect x="0" y="0" width="400" height="400" fill="url(#grad1)" />
  <path d="M100 100 Q200 50 300 100 T100 300 Q200 350 300 300 T100 100" 
        fill="none" stroke="#ffd700" stroke-width="20" filter="url(#glow)" />
  <circle cx="200" cy="200" r="80" fill="#ffd700" opacity="0.5" />
  <path d="M160 160 L240 240 M240 160 L160 240" stroke="#6b4226" stroke-width="15" stroke-linecap="round" />
  <text x="50%" y="80%" font-family="Verdana" font-size="50" text-anchor="middle" fill="#ffffff" stroke="#6b4226" stroke-width="2">
    ʌ
  </text>
</svg>
```