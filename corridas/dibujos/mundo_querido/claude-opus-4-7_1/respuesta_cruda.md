<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="sky" cx="50%" cy="40%" r="70%">
      <stop offset="0%" stop-color="#ffe9a8"/>
      <stop offset="50%" stop-color="#8ecae6"/>
      <stop offset="100%" stop-color="#4a7fa7"/>
    </radialGradient>
    <radialGradient id="sun" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff6c2"/>
      <stop offset="60%" stop-color="#ffd166"/>
      <stop offset="100%" stop-color="#ffd166" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="earth" x1="0" x2="0" y1="0" y2="1">
      <stop offset="0%" stop-color="#6ab04c"/>
      <stop offset="100%" stop-color="#2d5a3d"/>
    </linearGradient>
    <linearGradient id="sea" x1="0" x2="0" y1="0" y2="1">
      <stop offset="0%" stop-color="#5bc0eb"/>
      <stop offset="100%" stop-color="#1b7ba7"/>
    </linearGradient>
  </defs>

  <!-- cielo -->
  <rect width="400" height="400" fill="url(#sky)"/>

  <!-- sol -->
  <circle cx="200" cy="140" r="90" fill="url(#sun)"/>
  <circle cx="200" cy="140" r="38" fill="#fff2a8"/>

  <!-- pájaros -->
  <path d="M60 90 q8 -8 16 0 q8 -8 16 0" stroke="#2b2b2b" stroke-width="2" fill="none" stroke-linecap="round"/>
  <path d="M310 70 q6 -6 12 0 q6 -6 12 0" stroke="#2b2b2b" stroke-width="2" fill="none" stroke-linecap="round"/>
  <path d="M340 110 q5 -5 10 0 q5 -5 10 0" stroke="#2b2b2b" stroke-width="2" fill="none" stroke-linecap="round"/>

  <!-- montañas lejanas -->
  <polygon points="0,260 80,180 150,250 220,190 300,255 400,200 400,300 0,300" fill="#6b8ca8" opacity="0.7"/>
  <polygon points="0,280 60,220 130,275 210,225 290,280 400,235 400,320 0,320" fill="#4a6b85" opacity="0.8"/>

  <!-- mar -->
  <path d="M0,300 Q100,290 200,300 T400,300 L400,340 L0,340 Z" fill="url(#sea)"/>
  <path d="M0,310 Q50,305 100,310 T200,310 T300,310 T400,310" stroke="#ffffff" stroke-width="1" fill="none" opacity="0.5"/>
  <path d="M0,325 Q50,320 100,325 T200,325 T300,325 T400,325" stroke="#ffffff" stroke-width="1" fill="none" opacity="0.4"/>

  <!-- tierra -->
  <path d="M0,330 Q200,315 400,335 L400,400 L0,400 Z" fill="url(#earth)"/>

  <!-- casita -->
  <rect x="170" y="330" width="60" height="45" fill="#f4a261"/>
  <polygon points="165,330 235,330 200,300" fill="#c1443b"/>
  <rect x="192" y="348" width="16" height="27" fill="#5a3a22"/>
  <rect x="177" y="340" width="10" height="10" fill="#cde8f6"/>
  <rect x="213" y="340" width="10" height="10" fill="#cde8f6"/>
  <rect x="207" y="300" width="6" height="14" fill="#8b4a3b"/>
  <path d="M210 290 q10 0 8 10 q-8 2 -8 -10" fill="#dcdcdc" opacity="0.8"/>

  <!-- árboles -->
  <g>
    <rect x="78" y="340" width="6" height="22" fill="#5a3a22"/>
    <circle cx="81" cy="335" r="18" fill="#4a9d4a"/>
    <circle cx="70" cy="340" r="12" fill="#5fb15f"/>
    <circle cx="92" cy="340" r="12" fill="#5fb15f"/>
  </g>
  <g>
    <rect x="310" y="345" width="6" height="22" fill="#5a3a22"/>
    <circle cx="313" cy="340" r="16" fill="#4a9d4a"/>
    <circle cx="302" cy="345" r="10" fill="#5fb15f"/>
    <circle cx="324" cy="345" r="10" fill="#5fb15f"/>
  </g>
  <g>
    <rect x="350" y="350" width="5" height="18" fill="#5a3a22"/>
    <circle cx="352" cy="346" r="12" fill="#4a9d4a"/>
  </g>
  <g>
    <rect x="40" y="355" width="5" height="18" fill="#5a3a22"/>
    <circle cx="42" cy="351" r="11" fill="#4a9d4a"/>
  </g>

  <!-- flores -->
  <g fill="#ff6b9d">
    <circle cx="130" cy="378" r="3"/>
    <circle cx="250" cy="382" r="3"/>
    <circle cx="275" cy="375" r="3"/>
    <circle cx="150" cy="385" r="3"/>
  </g>
  <g fill="#ffd166">
    <circle cx="140" cy="380" r="2.5"/>
    <circle cx="260" cy="378" r="2.5"/>
    <circle cx="290" cy="385" r="2.5"/>
    <circle cx="115" cy="385" r="2.5"/>
  </g>

  <!-- figuras tomadas de la mano: diversidad y paz -->
  <g>
    <!-- persona 1 -->
    <circle cx="105" cy="360" r="4" fill="#3a2518"/>
    <path d="M101 364 L101 375 L109 375 L109 364 Z" fill="#e63946"/>
    <line x1="101" y1="368" x2="95" y2="372" stroke="#3a2518" stroke-width="2" stroke-linecap="round"/>
    <line x1="109" y1="368" x2="115" y2="372" stroke="#3a2518" stroke-width="2" stroke-linecap="round"/>
    <!-- persona 2 -->
    <circle cx="125" cy="358" r="4" fill="#f4c28a"/>
    <path d="M121 362 L121 376 L129 376 L129 362 Z" fill="#06a77d"/>
    <line x1="121" y1="366" x2="115" y2="372" stroke="#f4c28a" stroke-width="2" stroke-linecap="round"/>
    <line x1="129" y1="366" x2="135" y2="372" stroke="#f4c28a" stroke-width="2" stroke-linecap="round"/>
    <!-- persona 3 -->
    <circle cx="145" cy="360" r="4" fill="#c28e5a"/>
    <path d="M141 364 L141 376 L149 376 L149 364 Z" fill="#2a9df4"/>
    <line x1="141" y1="368" x2="135" y2="372" stroke="#c28e5a" stroke-width="2" stroke-linecap="round"/>
    <line x1="149" y1="368" x2="155" y2="372" stroke="#c28e5a" stroke-width="2" stroke-linecap="round"/>
    <!-- persona 4 -->
    <circle cx="165" cy="362" r="4" fill="#8b5a3c"/>
    <path d="M161 366 L161 378 L169 378 L169 366 Z" fill="#ffb703"/>
    <line x1="161" y1="370" x2="155" y2="372" stroke="#8b5a3c" stroke-width="2" stroke-linecap="round"/>
    <line x1="169" y1="370" x2="175" y2="374" stroke="#8b5a3c" stroke-width="2" stroke-linecap="round"/>
  </g>

  <!-- corazón sobre la casa -->
  <path d="M200 265 q-8 -12 -16 -4 q-8 10 16 22 q24 -12 16 -22 q-8 -8 -16 4 z" fill="#e63946" opacity="0.9"/>

  <!-- arco iris sutil -->
  <path d="M60 300 Q200 180 340 300" stroke="#e63946" stroke-width="3" fill="none" opacity="0.4"/>
  <path d="M65 300 Q200 188 335 300" stroke="#ffb703" stroke-width="3" fill="none" opacity="0.4"/>
  <path d="M70 300 Q200 196 330 300" stroke="#fff176" stroke-width="3" fill="none" opacity="0.4"/>
  <path d="M75 300 Q200 204 325 300" stroke="#06a77d" stroke-width="3" fill="none" opacity="0.4"/>
  <path d="M80 300 Q200 212 320 300" stroke="#2a9df4" stroke-width="3" fill="none" opacity="0.4"/>
  <path d="M85 300 Q200 220 315 300" stroke="#9b5de5" stroke-width="3" fill="none" opacity="0.4"/>
</svg>