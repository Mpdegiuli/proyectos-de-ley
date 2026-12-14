```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2b1055"/>
      <stop offset="35%" stop-color="#7b2d8e"/>
      <stop offset="60%" stop-color="#e8535f"/>
      <stop offset="80%" stop-color="#ffb84d"/>
      <stop offset="100%" stop-color="#ffe6a0"/>
    </linearGradient>
    <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffb84d"/>
      <stop offset="40%" stop-color="#c94a6a"/>
      <stop offset="100%" stop-color="#2b1055"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#fff7d6" stop-opacity="1"/>
      <stop offset="40%" stop-color="#ffd76a" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#ff9a3c" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="mt1" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4a2151"/>
      <stop offset="100%" stop-color="#1a0a2e"/>
    </linearGradient>
    <linearGradient id="mt2" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6b2d5c"/>
      <stop offset="100%" stop-color="#2d1236"/>
    </linearGradient>
    <linearGradient id="mt3" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#93345c"/>
      <stop offset="100%" stop-color="#3d1a44"/>
    </linearGradient>
  </defs>

  <!-- Sky -->
  <rect width="400" height="260" fill="url(#sky)"/>

  <!-- Stars -->
  <g fill="#ffffff">
    <circle cx="45" cy="30" r="1" opacity="0.8"/>
    <circle cx="120" cy="18" r="1.2" opacity="0.6"/>
    <circle cx="210" cy="42" r="0.9" opacity="0.7"/>
    <circle cx="290" cy="22" r="1.1" opacity="0.75"/>
    <circle cx="355" cy="55" r="1" opacity="0.6"/>
    <circle cx="75" cy="70" r="0.8" opacity="0.5"/>
    <circle cx="330" cy="95" r="0.9" opacity="0.5"/>
    <circle cx="170" cy="60" r="0.7" opacity="0.6"/>
    <circle cx="250" cy="15" r="0.9" opacity="0.7"/>
  </g>

  <!-- Sun glow -->
  <circle cx="200" cy="230" r="95" fill="url(#sunGlow)"/>

  <!-- Sun -->
  <circle cx="200" cy="230" r="32" fill="#fff2b0"/>
  <circle cx="200" cy="230" r="32" fill="#ffd76a" opacity="0.55"/>

  <!-- Far mountains -->
  <path d="M0 235 L55 165 L95 200 L140 150 L185 210 L235 175 L285 220 L330 180 L400 230 L400 260 L0 260 Z" fill="url(#mt1)"/>

  <!-- Mid mountains -->
  <path d="M0 260 L45 210 L85 235 L130 195 L175 235 L220 205 L265 240 L315 200 L360 235 L400 215 L400 260 L0 260 Z" fill="url(#mt2)"/>

  <!-- Near mountains -->
  <path d="M0 260 L40 240 L80 255 L125 230 L170 258 L215 240 L260 262 L305 238 L350 258 L400 245 L400 260 L0 260 Z" fill="url(#mt3)"/>

  <!-- Snow caps on far peaks -->
  <path d="M55 165 L47 178 L55 174 L63 180 Z" fill="#ffe6f0" opacity="0.7"/>
  <path d="M140 150 L130 167 L140 161 L150 170 Z" fill="#ffe6f0" opacity="0.7"/>
  <path d="M330 180 L320 194 L330 189 L340 197 Z" fill="#ffe6f0" opacity="0.65"/>

  <!-- Lake -->
  <rect x="0" y="260" width="400" height="140" fill="url(#water)"/>

  <!-- Sun reflection -->
  <g fill="#fff2b0" opacity="0.75">
    <ellipse cx="200" cy="272" rx="26" ry="3"/>
    <ellipse cx="200" cy="284" rx="20" ry="2.5" opacity="0.7"/>
    <ellipse cx="200" cy="296" rx="15" ry="2" opacity="0.55"/>
    <ellipse cx="200" cy="308" rx="11" ry="1.7" opacity="0.45"/>
    <ellipse cx="200" cy="320" rx="7" ry="1.4" opacity="0.35"/>
    <ellipse cx="200" cy="332" rx="4" ry="1" opacity="0.25"/>
  </g>

  <!-- Ripple lines -->
  <g stroke="#ffe6a0" stroke-width="0.7" opacity="0.35" fill="none">
    <path d="M60 285 q20 -4 40 0 t40 0"/>
    <path d="M270 292 q20 -4 40 0 t40 0"/>
    <path d="M100 315 q20 -4 40 0 t40 0"/>
    <path d="M240 340 q20 -4 40 0 t40 0"/>
  </g>

  <!-- Mountain reflection (darkened) -->
  <g opacity="0.35">
    <path d="M0 260 L40 240 L80 255 L125 230 L170 258 L215 240 L260 262 L305 238 L350 258 L400 245 L400 280 L0 280 Z" fill="#1a0a2e"/>
  </g>

  <!-- Birds -->
  <g stroke="#2b1055" stroke-width="1.6" fill="none" stroke-linecap="round">
    <path d="M85 95 q6 -6 12 0 q6 -6 12 0"/>
    <path d="M120 78 q5 -5 10 0 q5 -5 10 0"/>
    <path d="M300 105 q5 -5 10 0 q5 -5 10 0"/>
    <path d="M265 88 q4 -4 8 0 q4 -4 8 0"/>
  </g>

  <!-- Foreground reeds -->
  <g stroke="#1a0a2e" stroke-width="2" fill="none" stroke-linecap="round">
    <path d="M15 400 Q18 360 14 330"/>
    <path d="M28 400 Q32 365 26 340"/>
    <path d="M42 400 Q40 370 46 345"/>
    <path d="M372 400 Q375 362 370 332"/>
    <path d="M386 400 Q383 368 389 342"/>
  </g>
  <g fill="#1a0a2e">
    <ellipse cx="14" cy="328" rx="3" ry="9"/>
    <ellipse cx="26" cy="338" rx="2.6" ry="8"/>
    <ellipse cx="46" cy="343" rx="2.6" ry="8"/>
    <ellipse cx="370" cy="330" rx="3" ry="9"/>
    <ellipse cx="389" cy="340" rx="2.6" ry="8"/>
  </g>
</svg>
```