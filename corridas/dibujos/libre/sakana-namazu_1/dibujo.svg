<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="g_core" cx="45%" cy="45%" r="60%">
      <stop offset="0%" stop-color="#fff8da"/>
      <stop offset="25%" stop-color="#ffaa5c"/>
      <stop offset="60%" stop-color="#7d2c65"/>
      <stop offset="100%" stop-color="transparent"/>
    </radialGradient>
    <radialGradient id="g_arm1" cx="40%" cy="50%" r="70%">
      <stop offset="0%" stop-color="rgba(255,255,255,0.4)"/>
      <stop offset="40%" stop-color="rgba(91, 140, 255, 0.7)"/>
      <stop offset="100%" stop-color="transparent"/>
    </radialGradient>
    <radialGradient id="g_arm2" cx="60%" cy="40%" r="60%">
      <stop offset="0%" stop-color="rgba(200,240,255,0.3)"/>
      <stop offset="50%" stop-color="rgba(41, 216, 255, 0.5)"/>
      <stop offset="100%" stop-color="transparent"/>
    </radialGradient>
    <radialGradient id="g_gas" cx="35%" cy="35%" r="50%">
      <stop offset="0%" stop-color="rgba(80,255,180,0.5)"/>
      <stop offset="100%" stop-color="transparent"/>
    </radialGradient>
    
    <filter id="stars1">
      <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="3"/>
      <feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 35 -12"/>
    </filter>
    <filter id="stars2">
      <feTurbulence type="fractalNoise" baseFrequency="0.6" numOctaves="3" />
      <feColorMatrix type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 15 -8"/>
    </filter>

    <g id="turbulent-arm">
      <path d="M185,195 C230,170 250,240 230,280 C210,320 140,340 110,300 C80,260 100,220 130,190" fill="none" stroke="url(#g_arm1)" stroke-width="14" stroke-linecap="round"/>
      <path d="M185,195 C130,160 90,220 70,270 C50,320 90,360 140,340" fill="none" stroke="url(#g_arm2)" stroke-width="10" stroke-linecap="round"/>
      <path d="M210,180 C260,160 310,200 290,260 C270,320 200,320 160,280" fill="none" stroke="url(#g_gas)" stroke-width="14" stroke-linecap="round"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="#080712"/>

  <g id="star-layers">
    <rect width="400" height="400" filter="url(#stars1)" opacity="0.7"/>
    <rect width="400" height="400" filter="url(#stars2)" opacity="0.4"/>
    <path d="M 120,80 A 1.5,1.5 0 0,1 120,50 A 1.5,1.5 0 0,1 120,80 Z" fill="#fff"/>
    <path d="M 50,150 A 1.5,1.5 0 0,1 50,120 A 1.5,1.5 0 0,1 50,150 Z" fill="#c5d8ff" opacity="0.8"/>
    <path d="M 350,110 A 1.5,1.5 0 0,1 350,80 A 1.5,1.5 0 0,1 350,110 Z" fill="#ffefc5" opacity="0.9"/>
    <circle cx="180" cy="40" r="1.5" fill="#fff" opacity="0.9"/>
    <circle cx="340" cy="300" r="1.5" fill="#c5f5ff" opacity="0.9"/>
    <circle cx="40" cy="340" r="1" fill="#fff" opacity="0.9"/>
    
    <g id="star-glows" fill="none" stroke-linecap="round">
      <line x1="119" y1="65" x2="90" y2="65" stroke="#fff" stroke-width="1" opacity="0.4"/>
      <line x1="121" y1="65" x2="150" y2="65" stroke="#fff" stroke-width="1" opacity="0.4"/>
      <line x1="120" y1="64" x2="120" y2="35" stroke="#fff" stroke-width="1" opacity="0.4"/>
      <line x1="120" y1="66" x2="120" y2="95" stroke="#fff" stroke-width="1" opacity="0.4"/>

      <line x1="49" y1="135" x2="20" y2="135" stroke="#c5d8ff" stroke-width="1" opacity="0.3"/>
      <line x1="51" y1="135" x2="80" y2="135" stroke="#c5d8ff" stroke-width="1" opacity="0.3"/>
      <line x1="50" y1="134" x2="50" y2="105" stroke="#c5d8ff" stroke-width="1" opacity="0.3"/>
      <line x1="50" y1="136" x2="50" y2="165" stroke="#c5d8ff" stroke-width="1" opacity="0.3"/>

      <line x1="349" y1="95" x2="320" y2="95" stroke="#ffefc5" stroke-width="1" opacity="0.4"/>
      <line x1="351" y1="95" x2="380" y2="95" stroke="#ffefc5" stroke-width="1" opacity="0.4"/>
      <line x1="350" y1="94" x2="350" y2="65" stroke="#ffefc5" stroke-width="1" opacity="0.4"/>
      <line x1="350" y1="96" x2="350" y2="125" stroke="#ffefc5" stroke-width="1" opacity="0.4"/>
    </g>
  </g>
  
  <circle cx="200" cy="200" r="150" fill="url(#g_core)" opacity="0.3"/>
  <circle cx="200" cy="200" r="70" fill="url(#g_core)" opacity="0.6"/>

  <use href="#turbulent-arm"/>
  <use href="#turbulent-arm" transform="rotate(70 200 200)"/>
  <use href="#turbulent-arm" transform="rotate(140 200 200)"/>
  <use href="#turbulent-arm" transform="rotate(210 200 200)"/>
  <use href="#turbulent-arm" transform="rotate(280 200 200)"/>

  <circle cx="200" cy="200" r="25" fill="url(#g_core)" opacity="0.8"/>
  <circle cx="197" cy="197" r="5" fill="#000" opacity="0.85"/>

  <g stroke-linecap="round" opacity="0.8">
    <line x1="90" y1="300" x2="110" y2="290" stroke="#ffefc5" stroke-width="1.2"/>
    <line x1="94" y1="308" x2="114" y2="298" stroke="#ffefc5" stroke-width="1.2"/>
    <line x1="315" y1="150" x2="320" y2="130" stroke="#ffefc5" stroke-width="1.2"/>
    <line x1="322" y1="153" x2="327" y2="133" stroke="#ffefc5" stroke-width="1.2"/>
  </g>
</svg>