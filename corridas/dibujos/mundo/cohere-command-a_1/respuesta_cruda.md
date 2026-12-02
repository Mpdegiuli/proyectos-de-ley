```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="skyGradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#87CEEB;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#1E90FF;stop-opacity:1" />
    </linearGradient>
    <linearGradient id="earthGradient" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#2E8B57;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#006400;stop-opacity:1" />
    </linearGradient>
    <filter id="blurFilter">
      <feGaussianBlur stdDeviation="2" />
    </filter>
  </defs>
  
  <!-- Cielo -->
  <rect x="0" y="0" width="400" height="400" fill="url(#skyGradient)" />
  
  <!-- Tierra -->
  <circle cx="200" cy="300" r="100" fill="url(#earthGradient)" filter="url(#blurFilter)" />
  
  <!-- Sol -->
  <circle cx="50" cy="50" r="30" fill="#FFD700" filter="url(#blurFilter)" />
  
  <!-- Nubes -->
  <path d="M100 100 Q120 80 140 100 T180 100 T220 100 T260 100 Q280 80 300 100 T340 100" fill="#FFFFFF" opacity="0.8" />
  <path d="M120 120 Q140 100 160 120 T200 120 T240 120 T280 120 Q300 100 320 120 T360 120" fill="#FFFFFF" opacity="0.8" />
  
  <!-- Árboles -->
  <g>
    <rect x="150" y="250" width="20" height="50" fill="#8B4513" />
    <path d="M130 250 Q150 200 170 250" fill="#228B22" />
    <rect x="250" y="250" width="20" height="50" fill="#8B4513" />
    <path d="M230 250 Q250 200 270 250" fill="#228B22" />
  </g>
  
  <!-- Ríos -->
  <path d="M50 200 C100 220 150 200 200 220 C250 240 300 220 350 200" stroke="#1E90FF" stroke-width="10" fill="none" />
  
  <!-- Montañas -->
  <polygon points="0,300 50,200 100,300" fill="#8B4513" />
  <polygon points="300,300 350,200 400,300" fill="#8B4513" />
  
  <!-- Pájaro -->
  <path d="M300 150 L310 140 L320 150 L310 160 Z" fill="#000000" transform="rotate(45 310 150)" />
</svg>
```