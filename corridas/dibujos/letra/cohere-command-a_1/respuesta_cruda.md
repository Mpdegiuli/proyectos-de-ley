```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#ff6f61;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#6b4226;stop-opacity:1" />
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="5" />
      <feOffset dx="3" dy="3" result="offsetblur" />
      <feComponentTransfer>
        <feFuncA type="linear" slope="0.5" />
      </feComponentTransfer>
      <feMerge>
        <feMergeNode />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>
  <rect x="0" y="0" width="400" height="400" fill="url(#grad1)" />
  <g filter="url(#shadow)">
    <path d="M100 100 Q200 50 300 100 T400 200 T300 300 T200 350 T100 300 T0 200 Z" 
          fill="#f4f1bb" stroke="#6b4226" stroke-width="5" />
    <circle cx="200" cy="200" r="80" fill="#ff6f61" />
    <text x="160" y="240" font-family="Arial" font-size="60" fill="#6b4226">A</text>
  </g>
</svg>
```