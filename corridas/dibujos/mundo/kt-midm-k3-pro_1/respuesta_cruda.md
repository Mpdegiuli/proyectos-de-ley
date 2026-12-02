
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="gradSky" cx="50%" cy="0%" r="70%">
      <stop offset="0%" stop-color="#87CEEB"/>
      <stop offset="100%" stop-color="#4A90E2"/>
    </radialGradient>
    <linearGradient id="gradSurface" x1="0%" y1="100%" x2="0%" y2="0%">
      <stop offset="0%" stop-color="#2ECC71"/>
      <stop offset="100%" stop-color="#27AE60"/>
    </linearGradient>
    <linearGradient id="gradConnection" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#F1C40F"/>
      <stop offset="50%" stop-color="#E74C3C"/>
      <stop offset="100%" stop-color="#9B59B6"/>
    </linearGradient>
  </defs>

  <rect width="400" height="400" fill="url(#gradSky)"/>
  <ellipse cx="200" cy="320" rx="300" ry="80" fill="url(#gradSurface)"/>

  <g id="continents">
    <path d="M100,260 C100,200 150,210 180,250 C190,230 210,220 250,230 C240,280 180,300 150,285 C130,280 100,270 100,260 Z" fill="#F5D76E" opacity="0.8"/>
    <path d="M300,260 C300,210 350,215 380,250 C370,230 340,240 340,280 C320,285 300,270 300,260 Z" fill="#F5D76E" opacity="0.8"/>
    <circle cx="140" cy="160" r="50" fill="#E74C3C" opacity="0.6"/>
    <circle cx="260" cy="160" r="45" fill="#3498DB" opacity="0.6"/>
  </g>

  <g id="network" stroke-width="2" fill="none" stroke="url(#gradConnection)">
    <line x1="140" y1="160" x2="260" y2="160" stroke-dasharray="8,4"/>
    <line x1="100" y1="260" x2="300" y2="260" stroke-dasharray="8,4"/>
    <line x1="150" y1="100" x2="250" y2="100" stroke-dasharray="8,4"/>
    <line x1="150" y1="100" x2="100" y2="260" stroke-dasharray="8,4"/>
    <line x1="250" y1="100" x2="300" y2="260" stroke-dasharray="8,4"/>
  </g>

  <circle cx="200" cy="100" r="30" fill="#FDFF00" opacity="0.8" />
  <text x="200" y="107" font-size="12" text-anchor="middle" fill="#333">Sol</text>
</svg>