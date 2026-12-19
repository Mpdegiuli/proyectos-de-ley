```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" >
  <defs>
    <radialGradient id="sky" cx="0.5" cy="0.4" r="0.8">
      <stop offset="0%" stop-color="#9dd9f9"/>
      <stop offset="100%" stop-color="#1e3c72"/>
    </radialGradient>
    <linearGradient id="sunGlow" x1="0.5" y1="0.5" x2="0.5" y2="1" >
      <stop offset="0%" stop-color="#ffdd55" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#ffbb33" stop-opacity="0"/>
    </linearGradient>
    <filter id="softGlow" x="-20%" y="-20%" width="140%" height="140%" >
      <feDropShadow dx="0" dy="0" stdDeviation="3" flood-color="#ffd" flood-opacity="0.6"/>
    </filter>
    <pattern id="leafPattern" patternUnits="userSpaceOnUse" width="10" height="10">
      <circle cx="5" cy="5" r="4" fill="#4c9a2a"/>
      <line x1="5" y1="1" x2="5" y2="9" stroke="#3b7d1e" stroke-width="1"/>
      <line x1="1" y1="5" x2="9" y2="5" stroke="#3b7d1e" stroke-width="1"/>
    </pattern>
  </defs>

  <!-- Background sky -->
  <rect width="400" height="400" fill="url(#sky)"/>
  
  <!-- Sun with gentle glow -->
  <circle cx="320" cy="80" r="40" fill="url(#sunGlow)" filter="url(#softGlow)"/>
  <circle cx="320" cy="80" r="25" fill="#fff38a"/>
  
  <!-- Mountain silhouette with forest -->
  <path d="M0 280 L80 150 L150 210 L210 160 L280 230 L350 140 L400 280 L400 400 L0 400 Z" fill="#2e4c27"/>
  <path d="M40 280 L90 200 L140 260 L180 210 L230 260 L270 210 L320 270 L360 210 L400 280 L400 400 L0 400 Z" fill="#3e6a37" opacity="0.7"/>
  
  <!-- Ground river -->
  <path d="M0 400 L0 320 Q100 300 200 320 Q300 340 400 320 L400 400 Z" fill="#4a90e2" opacity="0.9"/>
  
  <!-- Trees along river, pattern leaves -->
  <g fill="url(#leafPattern)" stroke="#2a5a12" stroke-width="1" >
    <ellipse cx="60" cy="320" rx="15" ry="50"/>
    <ellipse cx="140" cy="335" rx="12" ry="45"/>
    <ellipse cx="230" cy="330" rx="14" ry="47"/>
    <ellipse cx="310" cy="320" rx="13" ry="49"/>
    <ellipse cx="370" cy="330" rx="11" ry="43"/>
  </g>
  
  <!-- Me: stylized with harmonious colors, peaceful expression -->
  <g transform="translate(180, 230)">
    <!-- Body -->
    <ellipse cx="0" cy="50" rx="40" ry="60" fill="#8dcbbd" stroke="#366659" stroke-width="3"/>
    <!-- Head -->
    <circle cx="0" cy="0" r="30" fill="#ffe0bb" stroke="#d8ac7a" stroke-width="2" />
    <!-- Eyes - open, kind -->
    <ellipse cx="-10" cy="-5" rx="6" ry="8" fill="#2c3e50"/>
    <ellipse cx="10" cy="-5" rx="6" ry="8" fill="#2c3e50"/>
    <circle cx="-10" cy="-5" r="3" fill="#e6faff"/>
    <circle cx="10" cy="-5" r="3" fill="#e6faff"/>
    <!-- Mouth - gentle smile -->
    <path d="M -12 15 Q 0 25 12 15" stroke="#a45c3b" stroke-width="2" fill="none" />
    <!-- Hair - soft and free -->
    <path d="M -25 -20 Q -35 -40 -20 -55 Q -5 -70 0 -50 Q 10 -75 25 -55 Q 40 -40 30 -20" 
          stroke="#5a3a2a" stroke-width="4" fill="none" stroke-linecap="round"/>
    <!-- Arms open in embrace -->
    <path d="M -40 50 Q -70 0 -35 -15" stroke="#8dcbbd" stroke-width="12" stroke-linecap="round" />
    <path d="M 40 50 Q 70 0 35 -15" stroke="#8dcbbd" stroke-width="12" stroke-linecap="round" />
    <!-- Heart atop chest -->
    <path d="M0 35
             C5 20 25 20 22 40 
             A12 12 0 0 1 0 62 
             A12 12 0 0 1 -22 40
             C-25 20 -5 20 0 35 Z" fill="#e94f4f" filter="url(#softGlow)"/>
  </g>

  <!-- Birds in sky, symbol of freedom -->
  <g stroke="#f5f3ce" stroke-width="2" fill="none" >
    <path d="M70 60 Q80 50 90 60"/>
    <path d="M85 55 Q95 45 105 55"/>
    <path d="M130 90 Q140 80 150 90"/>
    <path d="M140 85 Q155 70 165 85"/>
  </g>

  <!-- Floating lanterns: light, hope, community -->
  <g fill="#fff1b8" stroke="#e6d77d" stroke-width="1" filter="url(#softGlow)">
    <ellipse cx="60" cy="180" rx="15" ry="22" />
    <ellipse cx="110" cy="140" rx="12" ry="18" />
    <ellipse cx="160" cy="190" rx="18" ry="25" />
    <ellipse cx="210" cy="150" rx="10" ry="16" />
    <ellipse cx="255" cy="180" rx="14" ry="22" />
  </g>
  
  <!-- Text: harmony, peace, unity -->
  <text x="200" y="390" font-family="Verdana" font-size="20" fill="#ffffff" text-anchor="middle" filter="url(#softGlow)">
    Mundo de Paz y Vida
  </text>
  
</svg>
```