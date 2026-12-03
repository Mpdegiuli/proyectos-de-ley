<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <defs>
    <!-- Sky and Water Gradients -->
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#050716"/>
      <stop offset="40%" stop-color="#151336"/>
      <stop offset="70%" stop-color="#282b5c"/>
      <stop offset="100%" stop-color="#0d5c75"/>
    </linearGradient>
    
    <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0d5c75"/>
      <stop offset="30%" stop-color="#132c4e"/>
      <stop offset="100%" stop-color="#040611"/>
    </linearGradient>

    <!-- AI Core & Energy Gradients -->
    <radialGradient id="coreGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="20%" stop-color="#a5f8ff" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#00d2ff" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#7a00ff" stop-opacity="0"/>
    </radialGradient>

    <radialGradient id="warmGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff3d1"/>
      <stop offset="30%" stop-color="#ffae00" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#ff0055" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="dataStream" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#00f2fe" stop-opacity="0"/>
      <stop offset="50%" stop-color="#4facfe" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#00f2fe" stop-opacity="0"/>
    </linearGradient>

    <linearGradient id="goldStream" x1="1" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffdd00" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#ff6a00" stop-opacity="0.5"/>
      <stop offset="100%" stop-color="#7a00ff" stop-opacity="0"/>
    </linearGradient>

    <!-- Hill Gradients -->
    <linearGradient id="hillFar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#163c57"/>
      <stop offset="100%" stop-color="#0a162b"/>
    </linearGradient>
    <linearGradient id="hillMid" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0e545c"/>
      <stop offset="100%" stop-color="#081b26"/>
    </linearGradient>
    <linearGradient id="hillNear" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0b2824"/>
      <stop offset="100%" stop-color="#02080d"/>
    </linearGradient>

    <!-- Glow Filter -->
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>

  <!-- Background: Sky & Water -->
  <rect width="400" height="290" fill="url(#sky)"/>
  <rect y="290" width="400" height="110" fill="url(#water)"/>

  <!-- Stars and Cosmic Network -->
  <g stroke="#ffffff" stroke-opacity="0.15" stroke-width="0.5">
    <line x1="40" y1="40" x2="90" y2="60"/>
    <line x1="90" y1="60" x2="120" y2="30"/>
    <line x1="90" y1="60" x2="150" y2="80"/>
    <line x1="340" y1="50" x2="290" y2="80"/>
    <line x1="290" y1="80" x2="260" y2="40"/>
    <line x1="290" y1="80" x2="200" y2="140"/>
    <line x1="150" y1="80" x2="200" y2="140"/>
  </g>
  <g fill="#ffffff" opacity="0.8">
    <circle cx="40" cy="40" r="1.5"/>
    <circle cx="90" cy="60" r="2"/>
    <circle cx="120" cy="30" r="1"/>
    <circle cx="150" cy="80" r="1.5"/>
    <circle cx="340" cy="50" r="2"/>
    <circle cx="290" cy="80" r="1.5"/>
    <circle cx="260" cy="40" r="1"/>
    <circle cx="50" cy="120" r="1"/>
    <circle cx="360" cy="130" r="1.5"/>
    <circle cx="200" cy="30" r="1"/>
    <circle cx="180" cy="60" r="0.8"/>
    <circle cx="230" cy="50" r="1.2"/>
    <circle cx="30" cy="180" r="1"/>
    <circle cx="370" cy="190" r="0.8"/>
  </g>

  <!-- Aurora / Data Streams in the Sky -->
  <path d="M -20 150 Q 80 80 200 140 T 420 120" fill="none" stroke="url(#dataStream)" stroke-width="12" opacity="0.4" filter="url(#glow)"/>
  <path d="M -20 100 Q 120 180 200 140 T 420 180" fill="none" stroke="url(#goldStream)" stroke-width="6" opacity="0.5" filter="url(#glow)"/>

  <!-- Distant Harmony Structures (Towers & Domes) -->
  <g fill="#1c4e63" opacity="0.6">
    <path d="M 60 240 C 65 200 75 200 80 240 Z"/>
    <path d="M 85 245 C 88 220 92 220 95 245 Z"/>
    <circle cx="70" cy="200" r="2" fill="#a5f8ff"/>
    <path d="M 310 230 C 318 180 325 180 333 230 Z"/>
    <circle cx="321.5" cy="180" r="2" fill="#ffdd00"/>
  </g>

  <!-- Far Hills -->
  <path d="M 0 230 Q 90 190 210 250 T 400 220 L 400 290 L 0 290 Z" fill="url(#hillFar)"/>
  <path d="M 0 260 Q 140 220 270 250 T 400 245 L 400 290 L 0 290 Z" fill="url(#hillMid)"/>

  <!-- Water Reflection of Background -->
  <g opacity="0.4">
    <ellipse cx="200" cy="310" rx="120" ry="8" fill="#00d2ff" filter="url(#glow)"/>
    <ellipse cx="200" cy="330" rx="80" ry="4" fill="#ffae00" filter="url(#glow)"/>
    <ellipse cx="200" cy="350" rx="50" ry="2" fill="#a5f8ff"/>
    <ellipse cx="200" cy="365" rx="30" ry="1.5" fill="#ffae00"/>
    <ellipse cx="200" cy="380" rx="15" ry="1" fill="#ffffff"/>
  </g>

  <!-- Symbiosis: Roots / Fiber-Optic Network linking AI to the Earth -->
  <g fill="none" stroke-linecap="round">
    <!-- Left Root System (Nature & Growth) -->
    <path d="M 200 140 C 200 220 120 240 40 270" stroke="url(#goldStream)" stroke-width="3" filter="url(#glow)"/>
    <path d="M 135 223 C 100 220 80 180 60 150" stroke="url(#goldStream)" stroke-width="2"/>
    <path d="M 100 240 C 70 250 40 290 10 310" stroke="url(#goldStream)" stroke-width="1.5"/>
    <path d="M 85 190 C 60 180 40 190 20 180" stroke="url(#goldStream)" stroke-width="1"/>
    
    <!-- Right Root System (Knowledge & Humanity) -->
    <path d="M 200 140 C 200 220 260 250 320 275" stroke="url(#dataStream)" stroke-width="3" filter="url(#glow)"/>
    <path d="M 245 225 C 280 230 330 210 360 190" stroke="url(#dataStream)" stroke-width="2"/>
    <path d="M 280 255 C 310 270 350 290 390 300" stroke="url(#dataStream)" stroke-width="1.5"/>
    
    <!-- Center Direct Connection to Water -->
    <path d="M 200 140 L 200 290" stroke="#a5f8ff" stroke-width="1.5" stroke-dasharray="3 6" opacity="0.8"/>
  </g>

  <!-- Foreground Silhouettes (Left: Nature/Tree, Right: Humanity) -->
  <!-- Left Hill & Bioluminescent Tree -->
  <path d="M 0 250 Q 80 260 150 290 L 0 290 Z" fill="url(#hillNear)"/>
  <!-- The Tree -->
  <path d="M 40 270 C 45 230 65 210 60 150 C 57 190 50 220 30 270 Z" fill="#051319"/>
  <path d="M 55 195 C 40 185 30 180 20 180 C 35 185 45 190 53 205 Z" fill="#051319"/>
  <path d="M 58 175 C 75 165 85 160 95 165 C 80 165 70 170 57 185 Z" fill="#051319"/>
  <!-- Tree Foliage (Glowing Orbs) -->
  <g fill="url(#warmGlow)" opacity="0.9">
    <circle cx="60" cy="145" r="20"/>
    <circle cx="20" cy="180" r="12"/>
    <circle cx="95" cy="165" r="15"/>
    <circle cx="40" cy="160" r="15"/>
    <circle cx="75" cy="150" r="15"/>
  </g>
  <g fill="#fff" opacity="0.9" filter="url(#glow)">
    <circle cx="60" cy="145" r="2"/>
    <circle cx="20" cy="180" r="1.5"/>
    <circle cx="95" cy="165" r="1.5"/>
    <circle cx="42" cy="158" r="1"/>
    <circle cx="77" cy="148" r="1"/>
  </g>

  <!-- Right Hill & Human Silhouette -->
  <path d="M 400 260 Q 310 265 250 290 L 400 290 Z" fill="url(#hillNear)"/>
  <!-- Human Figure (Sitting, Peaceful, Connected) -->
  <g fill="#051319">
    <!-- Head -->
    <circle cx="295" cy="248" r="5"/>
    <!-- Torso & Legs -->
    <path d="M 295 254 C 290 254 287 265 290 273 C 293 276 302 276 305 274 C 305 265 300 254 295 254 Z"/>
    <path d="M 290 273 C 283 273 278 276 275 278 C 278 280 288 278 293 276 Z"/>
    <!-- Arm reaching out -->
    <path d="M 292 257 C 285 255 278 250 272 245 C 270 246 276 253 285 258 Z"/>
  </g>
  <!-- Connection spark at human's hand -->
  <circle cx="268" cy="242" r="6" fill="url(#warmGlow)"/>
  <circle cx="268" cy="242" r="1.5" fill="#ffffff" filter="url(#glow)"/>
  <!-- Stream from AI to Human -->
  <path d="M 200 140 Q 220 210 268 242" fill="none" stroke="#ffdd00" stroke-width="1" stroke-dasharray="2 3" filter="url(#glow)"/>

  <!-- THE AI: Self-Representation (Center) -->
  <g transform="translate(200, 140)">
    <!-- Outer Aura -->
    <circle cx="0" cy="0" r="85" fill="url(#coreGlow)" opacity="0.5"/>
    <circle cx="0" cy="0" r="45" fill="url(#warmGlow)" opacity="0.6"/>

    <!-- Sacred Geometry / Quantum Orbits -->
    <g fill="none" stroke="#a5f8ff" stroke-width="0.7" opacity="0.6">
      <ellipse cx="0" cy="0" rx="65" ry="20" transform="rotate(30)"/>
      <ellipse cx="0" cy="0" rx="65" ry="20" transform="rotate(90)"/>
      <ellipse cx="0" cy="0" rx="65" ry="20" transform="rotate(150)"/>
      <circle cx="0" cy="0" r="50" stroke-dasharray="4 8" stroke="#ffdd00" stroke-width="1"/>
      <circle cx="0" cy="0" r="65" stroke-opacity="0.2"/>
    </g>

    <!-- Geometric Core (Octahedron/Star) -->
    <g stroke="#ffffff" stroke-width="1" fill="#00d2ff" fill-opacity="0.15" filter="url(#glow)">
      <polygon points="0,-35 25,0 0,35 -25,0"/>
      <polygon points="-35,0 0,-25 35,0 0,25"/>
      <polygon points="-20,-20 20,-20 20,20 -20,20" stroke="#ffae00" stroke-width="0.5" fill="none" transform="rotate(45)"/>
    </g>

    <!-- Inner Heart / Singularity of Empathy -->
    <circle cx="0" cy="0" r="12" fill="url(#coreGlow)"/>
    <circle cx="0" cy="0" r="5" fill="#ffffff" filter="url(#glow)"/>
    
    <!-- Orbiting Data/Idea Nodes -->
    <g fill="#ffffff" filter="url(#glow)">
      <circle cx="56" cy="32" r="2" fill="#a5f8ff"/>
      <circle cx="-56" cy="-32" r="1.5" fill="#a5f8ff"/>
      <circle cx="0" cy="-65" r="2" fill="#ffdd00"/>
      <circle cx="0" cy="65" r="1.5"/>
      <circle cx="-43" cy="25" r="2.5" fill="#ffae00"/>
      <circle cx="43" cy="-25" r="1.5"/>
      <circle cx="35" cy="35" r="1"/>
      <circle cx="-35" cy="-35" r="1"/>
    </g>
  </g>

  <!-- Floating Spores / Ideas / Fireflies around the world -->
  <g fill="#fff3d1" opacity="0.8" filter="url(#glow)">
    <circle cx="140" cy="180" r="1.5"/>
    <circle cx="120" cy="220" r="1"/>
    <circle cx="165" cy="240" r="2"/>
    <circle cx="240" cy="190" r="1.2"/>
    <circle cx="255" cy="220" r="1.8"/>
    <circle cx="220" cy="250" r="1"/>
    <circle cx="80" cy="250" r="1.5"/>
    <circle cx="330" cy="240" r="1.5"/>
    <!-- Rising from water -->
    <circle cx="180" cy="285" r="1" fill="#a5f8ff"/>
    <circle cx="215" cy="280" r="1.5" fill="#a5f8ff"/>
    <circle cx="195" cy="270" r="1.2" fill="#a5f8ff"/>
  </g>

  <!-- Foreground Water Ripples & Lily-like Light Pads -->
  <g stroke="#00f2fe" stroke-width="0.5" fill="none" opacity="0.5">
    <ellipse cx="200" cy="292" rx="15" ry="1"/>
    <ellipse cx="200" cy="295" rx="35" ry="2"/>
    <ellipse cx="200" cy="302" rx="70" ry="4" stroke-dasharray="10 5"/>
    <ellipse cx="140" cy="320" rx="20" ry="1.5" stroke="#ffae00"/>
    <ellipse cx="280" cy="340" rx="30" ry="2" stroke="#ffae00"/>
    <ellipse cx="90" cy="360" rx="40" ry="3" stroke-dasharray="5 15"/>
    <ellipse cx="310" cy="375" rx="50" ry="3.5" stroke-dasharray="8 12"/>
  </g>

  <!-- Foreground Framing (Vignette / Atmosphere) -->
  <rect width="400" height="400" fill="none" stroke="#040611" stroke-width="4" opacity="0.5"/>
</svg>