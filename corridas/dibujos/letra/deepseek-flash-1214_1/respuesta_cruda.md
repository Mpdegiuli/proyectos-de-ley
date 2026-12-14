```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#1b1b3a"/>
      <stop offset="1" stop-color="#0f172a"/>
    </linearGradient>
    <linearGradient id="gold" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ffe89c"/>
      <stop offset="0.45" stop-color="#f6a85a"/>
      <stop offset="1" stop-color="#e76f51"/>
    </linearGradient>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="7" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect width="400" height="400" rx="30" fill="url(#bg)"/>

  <g opacity="0.4" transform="translate(10,12)">
    <path d="M 100 320 L 200 80 L 300 320" fill="none" stroke="#000" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M 150 242 L 250 242" fill="none" stroke="#000" stroke-width="42" stroke-linecap="round"/>
  </g>

  <g filter="url(#glow)">
    <path d="M 100 320 L 200 80 L 300 320" fill="none" stroke="url(#gold)" stroke-width="54" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M 150 242 L 250 242" fill="none" stroke="url(#gold)" stroke-width="42" stroke-linecap="round"/>
  </g>

  <path d="M 112 312 L 200 92 L 288 312" fill="none" stroke="#ffffff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity="0.35"/>

  <circle cx="200" cy="80" r="9" fill="#ffe89c"/>
  <circle cx="100" cy="320" r="9" fill="#e76f51"/>
  <circle cx="300" cy="320" r="9" fill="#e76f51"/>

  <circle cx="60" cy="60" r="4" fill="#ffe89c" opacity="0.6"/>
  <circle cx="340" cy="60" r="4" fill="#ffe89c" opacity="0.6"/>
  <circle cx="60" cy="340" r="4" fill="#ffe89c" opacity="0.4"/>
  <circle cx="340" cy="340" r="4" fill="#ffe89c" opacity="0.4"/>
</svg>
```