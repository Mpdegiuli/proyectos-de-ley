<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="skyG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#16123d"/>
      <stop offset=".35" stop-color="#5d2b78"/>
      <stop offset=".65" stop-color="#c94f7a"/>
      <stop offset=".85" stop-color="#ff8a5c"/>
      <stop offset="1" stop-color="#ffc46b"/>
    </linearGradient>
    <radialGradient id="sunG" cx=".5" cy=".5" r=".5">
      <stop offset="0" stop-color="#fff3c4"/>
      <stop offset="1" stop-color="#ffd98a"/>
    </radialGradient>
    <radialGradient id="glowG" cx=".5" cy=".5" r=".5">
      <stop offset="0" stop-color="#ffd98a" stop-opacity=".5"/>
      <stop offset="1" stop-color="#ffd98a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="lakeG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ff9e4f"/>
      <stop offset=".15" stop-color="#7a3a6e"/>
      <stop offset=".5" stop-color="#2a1a4a"/>
      <stop offset="1" stop-color="#0d0826"/>
    </linearGradient>
  </defs>

  <rect x="0" y="0" width="400" height="236" fill="url(#skyG)"/>

  <g fill="#fff">
    <circle cx="40" cy="40" r="1.1" opacity=".9"/>
    <circle cx="90" cy="25" r=".8" opacity=".6"/>
    <circle cx="150" cy="60" r="1" opacity=".8"/>
    <circle cx="230" cy="35" r=".9" opacity=".5"/>
    <circle cx="300" cy="70" r="1.2" opacity=".7"/>
    <circle cx="350" cy="30" r=".8" opacity=".4"/>
    <circle cx="370" cy="110" r="1" opacity=".6"/>
    <circle cx="60" cy="130" r=".9" opacity=".5"/>
    <circle cx="280" cy="120" r="1.1" opacity=".4"/>
  </g>

  <circle cx="200" cy="235" r="75" fill="url(#glowG)"/>
  <circle cx="200" cy="235" r="30" fill="url(#sunG)"/>

  <g fill="#33205e" opacity=".75">
    <ellipse cx="80" cy="70" rx="45" ry="14"/>
    <ellipse cx="120" cy="56" rx="35" ry="12"/>
    <ellipse cx="52" cy="88" rx="30" ry="10"/>
  </g>
  <g fill="#2a1a52" opacity=".6">
    <ellipse cx="300" cy="92" rx="40" ry="12"/>
    <ellipse cx="335" cy="78" rx="30" ry="10"/>
    <ellipse cx="268" cy="104" rx="25" ry="8"/>
  </g>

  <path d="M0 236 L70 148 L130 236 L190 165 L250 236 L310 138 L400 236 Z" fill="#332063"/>
  <path d="M70 148 L130 236 M190 165 L250 236 M310 138 L400 236" stroke="#7a5fbd" stroke-width="1.5" opacity=".4" fill="none"/>

  <path d="M0 236 L90 205 L150 236 L210 195 L270 236 L340 215 L400 236 Z" fill="#140b2e"/>
  <path d="M90 205 L150 236 M210 195 L270 236 M340 215 L400 236" stroke="#4a3a7a" stroke-width="2" opacity=".3" fill="none"/>

  <rect x="0" y="235" width="400" height="165" fill="url(#lakeG)"/>

  <g stroke="#ffcf8a" fill="none" stroke-linecap="round">
    <path d="M160 250 q40 8 80 0" stroke-width="3" opacity=".9"/>
    <path d="M165 270 q35 7 70 0" stroke-width="2.5" opacity=".75"/>
    <path d="M172 295 q27 6 55 0" stroke-width="2" opacity=".55"/>
    <path d="M180 325 q20 5 40 0" stroke-width="1.8" opacity=".35"/>
    <path d="M187 360 q12 4 25 0" stroke-width="1.5" opacity=".2"/>
    <path d="M192 390 q8 3 15 0" stroke-width="1.2" opacity=".12"/>
  </g>
  <g stroke="#8a6aa8" fill="none" stroke-width="1" opacity=".25">
    <path d="M60 310 q50 6 100 0"/>
    <path d="M250 330 q60 -5 120 0"/>
    <path d="M140 370 q70 4 140 0" opacity=".15"/>
  </g>

  <g>
    <path d="M90 335 L130 335 L120 346 L100 346 Z" fill="#140b28"/>
    <line x1="110" y1="298" x2="110" y2="340" stroke="#140b28" stroke-width="2"/>
    <path d="M110 298 L104 336 L122 336 Z" fill="#24123f"/>
    <path d="M110 298 L110 286 L102 286 Z" fill="#ff6b6b"/>
  </g>

  <g stroke="#fff" stroke-width="2" fill="none" opacity=".8" stroke-linecap="round">
    <path d="M70 90 q9 -7 18 0 q9 -7 18 0"/>
    <path d="M300 60 q7 -5 14 0 q7 -5 14 0" opacity=".6"/>
    <path d="M250 122 q6 -5 12 0 q6 -5 12 0" opacity=".7"/>
  </g>

  <rect x="0" y="360" width="400" height="40" fill="#08041a" opacity=".35"/>
</svg>