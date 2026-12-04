<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="sky" cx="50%" cy="50%" r="50%" fx="50%" fy="50%">
      <stop offset="0%" style="stop-color:#87CEEB"/>
      <stop offset="100%" style="stop-color:#1E90FF"/>
    </radialGradient>
    <linearGradient id="grass" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#9ACD32"/>
      <stop offset="100%" style="stop-color:#6B8E23"/>
    </linearGradient>
    <linearGradient id="trunk" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#8B4513"/>
      <stop offset="100%" style="stop-color:#5C3317"/>
    </linearGradient>
    <linearGradient id="leaves" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#228B22"/>
      <stop offset="100%" style="stop-color:#006400"/>
    </linearGradient>
  </defs>

  <rect x="0" y="0" width="400" height="300" fill="url(#sky)"/>
  <rect x="0" y="300" width="400" height="100" fill="url(#grass)"/>
  
  <g transform="translate(80,200)">
    <rect x="-20" y="-100" width="40" height="100" fill="url(#trunk)"/>
    <path d="M0,-100 Q60,-40 0,20 Q-60,-40 0,-100z" fill="url(#leaves)"/>
    <circle cx="15" cy="-20" r="10" fill="#FF6347"/>
    <circle cx="-10" cy="-50" r="10" fill="#FF6347"/>
  </g>
  
  <g transform="translate(220,180)">
    <rect x="-20" y="-100" width="40" height="100" fill="url(#trunk)"/>
    <path d="M0,-100 Q60,-40 0,20 Q-60,-40 0,-100z" fill="url(#leaves)"/>
    <circle cx="15" cy="-20" r="10" fill="#FF6347"/>
    <circle cx="-10" cy="-50" r="10" fill="#FF6347"/>
  </g>
  
  <circle cx="330" cy="70" r="45" fill="#FFDB58"/>
  
  <path fill="none" stroke="#F5DEB3" stroke-width="3" d="M70,350 C100,310 200,310 230,350"/>
  <path fill="none" stroke="#F5DEB3" stroke-width="3" d="M200,360 C230,320 330,320 360,360"/>
</svg>