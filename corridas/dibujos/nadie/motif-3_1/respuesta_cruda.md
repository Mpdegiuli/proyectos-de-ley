<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bgGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" style="stop-color:#ffffff" />
      <stop offset="100%" style="stop-color:#e0e0e0" />
    </radialGradient>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#0000ff" />
      <stop offset="50%" style="stop-color:#00ff00" />
      <stop offset="100%" style="stop-color:#ffff00" />
    </linearGradient>
    <linearGradient id="grad2" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#ff0000" />
      <stop offset="50%" style="stop-color:#ff8800" />
      <stop offset="100%" style="stop-color:#ffff00" />
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3"/>
      <feOffset dx="2" dy="2" result="offsetblur"/>
      <feComponentTransfer>
        <feFuncA type="linear" slope="0.3"/>
      </feComponentTransfer>
      <feMerge>
        <feMergeNode/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="shadow2" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="2"/>
      <feOffset dx="1.5" dy="1.5" result="offsetblur"/>
      <feComponentTransfer>
        <feFuncA type="linear" slope="0.2"/>
      </feComponentTransfer>
      <feMerge>
        <feMergeNode/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  <rect width="400" height="400" fill="url(#bgGrad)"/>
  <rect x="80" y="280" width="240" height="20" fill="#333333" stroke="#222" stroke-width="1"/>
  <g filter="url(#shadow)">
    <rect x="100" y="250" width="200" height="30" fill="url(#grad1)" stroke="#000" stroke-width="2"/>
    <rect x="100" y="100" width="30" height="150" fill="url(#grad1)" stroke="#000" stroke-width="2"/>
    <path d="M100 100 L300 250" stroke="url(#grad1)" stroke-width="30" fill="none" stroke-linecap="round"/>
  </g>
  <g filter="url(#shadow2)">
    <rect x="150" y="200" width="100" height="20" fill="url(#grad2)" stroke="#000" stroke-width="1.5"/>
    <rect x="150" y="150" width="20" height="80" fill="url(#grad2)" stroke="#000" stroke-width="1.5"/>
    <path d="M150 150 L250 200" stroke="url(#grad2)" stroke-width="20" fill="none" stroke-linecap="round"/>
  </g>
</svg>