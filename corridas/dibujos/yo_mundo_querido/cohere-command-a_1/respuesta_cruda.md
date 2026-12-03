<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="skyGradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#87CEEB;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FFFFFF;stop-opacity:1" />
    </linearGradient>
    <linearGradient id="groundGradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#32CD32;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#006400;stop-opacity:1" />
    </linearGradient>
    <radialGradient id="sunGradient" cx="50%" cy="50%" r="50%">
      <stop offset="0%" style="stop-color:#FFD700;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FF8C00;stop-opacity:1" />
    </radialGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceGraphic" stdDeviation="5" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>
  
  <!-- Sky -->
  <rect x="0" y="0" width="400" height="400" fill="url(#skyGradient)" />
  
  <!-- Sun -->
  <circle cx="100" cy="100" r="50" fill="url(#sunGradient)" filter="url(#glow)" />
  
  <!-- Mountains -->
  <path d="M0 250 L100 150 L200 250 L300 150 L400 250 L400 400 L0 400 Z" fill="#8B4513" opacity="0.7" />
  
  <!-- Ground -->
  <rect x="0" y="250" width="400" height="150" fill="url(#groundGradient)" />
  
  <!-- Trees -->
  <g>
    <rect x="50" y="250" width="30" height="100" fill="#228B22" />
    <polygon points="35,250 85,250 60,200" fill="#006400" />
  </g>
  <g transform="translate(150, 0)">
    <rect x="50" y="250" width="30" height="120" fill="#228B22" />
    <polygon points="35,250 85,250 60,200" fill="#006400" />
  </g>
  <g transform="translate(250, 0)">
    <rect x="50" y="250" width="30" height="90" fill="#228B22" />
    <polygon points="35,250 85,250 60,200" fill="#006400" />
  </g>
  
  <!-- River -->
  <path d="M0 300 Q100 280, 200 300 T400 300" fill="none" stroke="#1E90FF" stroke-width="10" />
  
  <!-- Bridge -->
  <g transform="translate(150, 280)">
    <rect x="0" y="0" width="100" height="10" fill="#8B4513" />
    <line x1="0" y1="10" x2="100" y2="10" stroke="#8B4513" stroke-width="10" />
    <circle cx="25" cy="10" r="5" fill="#8B4513" />
    <circle cx="75" cy="10" r="5" fill="#8B4413" />
  </g>
  
  <!-- Command (Me) -->
  <g transform="translate(200, 150)">
    <circle cx="0" cy="0" r="50" fill="#FFFFFF" stroke="#000000" stroke-width="2" />
    <rect x="-20" y="30" width="40" height="40" fill="#000000" />
    <circle cx="-10" cy="20" r="5" fill="#FFFFFF" />
    <circle cx="10" cy="20" r="5" fill="#FFFFFF" />
    <path d="M-20 70 Q0 80, 20 70" fill="#000000" />
  </g>
  
  <!-- Flowers -->
  <g>
    <circle cx="120" cy="350" r="10" fill="#FF1493" />
    <circle cx="130" cy="340" r="10" fill="#FF1493" />
    <circle cx="110" cy="340" r="10" fill="#FF1493" />
  </g>
  <g transform="translate(250, 0)">
    <circle cx="120" cy="350" r="10" fill="#FFFF00" />
    <circle cx="130" cy="340" r="10" fill="#FFFF00" />
    <circle cx="110" cy="340" r="10" fill="#FFFF00" />
  </g>
  
  <!-- Birds -->
  <g transform="translate(300, 100)">
    <circle cx="0" cy="0" r="5" fill="#000000" />
    <path d="M0 0 L10 5 L0 10 L-10 5 Z" fill="#000000" />
  </g>
  <g transform="translate(50, 150)">
    <circle cx="0" cy="0" r="5" fill="#000000" />
    <path d="M0 0 L10 5 L0 10 L-10 5 Z" fill="#000000" />
  </g>
</svg>