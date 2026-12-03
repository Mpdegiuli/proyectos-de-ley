```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <!-- Cielo degradado -->
  <defs>
    <linearGradient id="skyGradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#87CEEB;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FFFFFF;stop-opacity:1" />
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="400" height="400" fill="url(#skyGradient)" />

  <!-- Sol -->
  <circle cx="100" cy="100" r="50" fill="#FFD700" />

  <!-- Continentes -->
  <path d="M200 250 Q250 200 300 250 T400 350 H0 Z" fill="#2E8B57" />
  <path d="M150 300 Q200 250 250 300 T350 350 H50 Z" fill="#8FBC8F" />

  <!-- Océanos -->
  <path d="M0 250 Q100 200 200 250 T400 300 L400 400 L0 400 Z" fill="#4682B4" />

  <!-- Nubes -->
  <circle cx="50" cy="150" r="20" fill="#FFFFFF" opacity="0.8" />
  <circle cx="70" cy="140" r="25" fill="#FFFFFF" opacity="0.8" />
  <circle cx="90" cy="150" r="20" fill="#FFFFFF" opacity="0.8" />

  <circle cx="300" cy="120" r="15" fill="#FFFFFF" opacity="0.8" />
  <circle cx="320" cy="130" r="20" fill="#FFFFFF" opacity="0.8" />
  <circle cx="340" cy="120" r="15" fill="#FFFFFF" opacity="0.8" />

  <!-- Árboles -->
  <g fill="#228B22">
    <rect x="100" y="250" width="20" height="50" />
    <path d="M80 250 Q100 200 120 250 Z" />
  </g>
  <g fill="#006400">
    <rect x="250" y="270" width="15" height="40" />
    <path d="M235 270 Q250 230 265 270 Z" />
  </g>

  <!-- Ciudades -->
  <g fill="#8B4513">
    <rect x="150" y="220" width="10" height="30" />
    <rect x="165" y="210" width="10" height="40" />
    <rect x="180" y="220" width="10" height="30" />
  </g>
  <g fill="#A0522D">
    <rect x="280" y="240" width="8" height="25" />
    <rect x="292" y="235" width="8" height="30" />
    <rect x="304" y="240" width="8" height="25" />
  </g>

  <!-- Personas y animales -->
  <circle cx="120" cy="290" r="5" fill="#FF6347" />
  <circle cx="130" cy="295" r="5" fill="#FF6347" />
  <circle cx="270" cy="310" r="4" fill="#FF4500" />
  <circle cx="280" cy="315" r="4" fill="#FF4500" />

  <!-- Ríos -->
  <path d="M100 280 Q150 300 200 280" stroke="#4682B4" stroke-width="5" fill="none" />
  <path d="M250 300 Q300 280 350 300" stroke="#4682B4" stroke-width="5" fill="none" />
</svg>
```