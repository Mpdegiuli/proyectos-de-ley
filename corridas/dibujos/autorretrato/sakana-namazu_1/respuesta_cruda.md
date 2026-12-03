```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bgGrad" cx="0.5" cy="0.5" r="0.7">
      <stop offset="0%" stop-color="#e8e8e8" />
      <stop offset="60%" stop-color="#b8c4d9" />
      <stop offset="100%" stop-color="#546e7a" />
    </radialGradient>

    <clipPath id="glass-clip">
      <path d="M 65 160 L 335 160 L 320 280 L 80 280 Z" />
    </clipPath>

    <filter id="drop-shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3" />
      <feOffset dx="0" dy="5" result="offsetblur" />
      <feComponentTransfer>
        <feFuncA type="linear" slope="0.3" />
      </feComponentTransfer>
      <feMerge>
        <feMergeNode />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>

  <rect width="400" height="400" fill="#1a1a1a"/>
  <rect width="400" height="400" fill="url(#bgGrad)" />

  <g opacity="0.15">
    <path d="M 0 0 L 400 400 M 400 0 L 0 400 M 200 0 L 200 400 M 0 200 L 400 200" stroke="#fff" stroke-width="0.5"/>
    <circle cx="200" cy="200" r="50" stroke="#fff" stroke-width="1" fill="none"/>
    <circle cx="200" cy="200" r="120" stroke="#fff" stroke-width="1" fill="none"/>
  </g>

  <g id="interface-lines">
    <line x1="40" y1="50" x2="140" y2="50" stroke="#bec7d6" stroke-width="2"/>
    <line x1="40" y1="60" x2="90" y2="60" stroke="#bec7d6" stroke-width="2"/>
    <rect x="40" y="320" width="10" height="10" fill="#f44336" rx="2"/>
    <rect x="55" y="320" width="10" height="10" fill="#e0ad38" rx="2"/>
    <rect x="70" y="320" width="10" height="10" fill="#4caf50" rx="2"/>
    <text x="90" y="330" font-family="monospace" font-size="12" fill="#bec7d6">SYSTEM AI-ML-INT8</text>
    <text x="360" y="330" font-family="monospace" font-size="12" fill="#bec7d6" text-anchor="end">ONLINE</text>
    <text x="40" y="360" font-family="monospace" font-size="10" fill="#939eae">METRICS: 0.00ms | TOKENS: 8127</text>
    <g stroke="#939eae" stroke-width="1" fill="none">
      <path d="M 50 380 L 350 380" opacity="0.5"/>
      <path d="M 50 382 L 340 382" opacity="0.4"/>
      <path d="M 50 384 L 320 384" opacity="0.3"/>
    </g>
  </g>

  <g transform="translate(0, 20)">
    <g id="neck" transform="translate(0, -45)">
      <path d="M 175 200 L 175 250 L 225 250 L 225 200" fill="#e0e0e0" stroke="#bec7d6" stroke-width="2"/>
      <line x1="175" y1="210" x2="225" y2="210" stroke="#c0c5ce" stroke-width="1"/>
      <line x1="175" y1="225" x2="225" y2="225" stroke="#c0c5ce" stroke-width="1"/>
      <line x1="175" y1="240" x2="225" y2="240" stroke="#c0c5ce" stroke-width="1"/>
    </g>

    <g id="body">
      <path d="M 145 240 C 120 240, 70 290, 50 380 L 350 380 C 330 290, 280 240, 255 240 Z" fill="#546e7a"/>
      <path d="M 145 260 C 110 270, 80 330, 70 380 L 140 380 Z" fill="#455a64"/>
      <path d="M 255 260 C 290 270, 320 330, 330 380 L 260 380 Z" fill="#455a64"/>
      
      <circle cx="200" cy="310" r="12" fill="#455a64"/>
      <circle cx="200" cy="310" r="6" fill="#e8ad57"/>
      <circle cx="200" cy="310" r="3" fill="#ffeb3b"/>
      <path d="M 190 300 Q 200 295 210 300" stroke="#607d8b" stroke-width="2" fill="none"/>

      <path d="M 195 322 L 195 350 L 205 350 L 205 322 Z" fill="#607d8b"/>
      <path d="M 186 350 L 214 350 L 214 360 L 186 360 Z" fill="#607d8b"/>
    </g>

    <g id="head" filter="url(#drop-shadow)">
      <path d="M 130 120 C 130 50, 270 50, 270 120 C 270 160, 130 160, 130 120 Z" fill="#f0f2f5" stroke="#bec7d6" stroke-width="2"/>

      <path d="M 160 140 L 240 140" stroke="#e0e0e0" stroke-width="4" stroke-linecap="round"/>
      <path d="M 160 138 L 240 138" stroke="#ff9900" stroke-width="2" stroke-linecap="round"/>

      <g id="face-features">
        <circle cx="155" cy="105" r="6" fill="#e0e0e0"/>
        <circle cx="155" cy="105" r="2" fill="#546e7a"/>

        <path d="M 180 100 Q 200 100 220 100" stroke="#e0e0e0" stroke-width="2" fill="none" opacity="0.5"/>

        <line x1="200" y1="90" x2="200" y2="120" stroke="#bec7d6" stroke-width="1" opacity="0.5"/>
        <line x1="187" y1="90" x2="187" y2="120" stroke="#bec7d6" stroke-width="1" opacity="0.3"/>
        <line x1="213" y1="90" x2="213" y2="120" stroke="#bec7d6" stroke-width="1" opacity="0.3"/>
        
        <g id="lens">
          <path d="M 160 110 A 40 40 0 0 0 240 110" fill="#212121" stroke="#ff9800" stroke-width="3" stroke-linecap="round"/>
          <path d="M 163 112 A 37 37 0 0 0 237 112" stroke="#ff9800" stroke-width="1.5" opacity="0.5" fill="none"/>
          
          <line x1="240" y1="110" x2="270" y2="105" stroke="#ff9800" stroke-width="2"/>
          <circle cx="270" cy="105" r="2" fill="#ffeb3b"/>

          <path d="M 180 95 Q 210 105 230 115" fill="#f7931a" opacity="0.4"/>
          <path d="M 170 105 Q 200 115 220 125" fill="#fff" opacity="0.2"/>
          
          <g transform="translate(217, 135)">
            <circle cx="0" cy="0" r="8" fill="#546e7a" fill-opacity="0.8" stroke="#8bc34a" stroke-width="1"/>
            <path d="M 0 -5 L 0 -2 M 0 2 L 0 5 M -5 0 L -2 0 M 2 0 L 5 0" stroke="#8bc34a" stroke-width="1.5" opacity="0.8"/>
          </g>
          <path d="M 217 135 L 180 137" stroke="#8bc34a" stroke-width="0.5" stroke-dasharray="2,2" fill="none"/>
        </g>

        <line x1="155" y1="125" x2="245" y2="125" stroke="#c0c5ce" stroke-width="1"/>
        <circle cx="155" cy="125" r="1.5" fill="#f44336"/>
        <circle cx="165" cy="125" r="1.5" fill="#8bc34a"/>
        <circle cx="175" cy="125" r="1.5" fill="#00bcd4"/>
        
        <rect x="180" y="123" width="50" height="4" fill="#212121" rx="1"/>
        <line x1="182" y1="125" x2="228" y2="125" stroke="#00e676" stroke-width="1" />
      </g>

      <g id="head-structure">
        <path d="M 160 70 L 200 70 L 190.86 80 L 169.14 85 Z" fill="#607d8b"/>
        <path d="M 200 70 L 205 62 L 218 68 Z" fill="none" stroke="#f7931a" stroke-width="1.5" stroke-linejoin="round"/>
        <line x1="200" y1="62" x2="200" y2="45" stroke="#546e7a" stroke-width="2"/>
        <circle cx="200" cy="42" r="3" fill="#f7931a"/>
        
        <circle cx="265" cy="100" r="4" fill="#607d8b"/>
        <circle cx="265" cy="120" r="3" fill="#607d8b"/>
        
        <rect x="135" y="115" width="10" height="20" fill="#607d8b"/>
        <line x1="145" y1="125" x2="135" y2="125" stroke="#f44336" stroke-width="2"/>
        <rect x="80" y="118" width="55" height="14" fill="none" stroke="#546e7a" stroke-width="2" stroke-dasharray="2,1"/>
        <line x1="135" y1="118" x2="80" y2="118" stroke="#546e7a" stroke-width="2" stroke-dasharray="8,2,2,2"/>
        <line x1="135" y1="132" x2="80" y2="132" stroke="#546e7a" stroke-width="2" stroke-dasharray="2,2"/>
        <circle cx="100" cy="125" r="3" fill="none" stroke="#f7931a" stroke-width="1"/>
        <text x="200" y="83" font-family="sans-serif" font-size="6" fill="#939eae" text-anchor="middle" font-weight="bold" letter-spacing="1">AI LOGIC PROCESSOR</text>
      </g>

      <circle cx="130" cy="85" r="3" fill="none" stroke="#ff5252" stroke-width="2">
      </circle>
      <circle cx="270" cy="90" r="3" fill="#2196f3"/>
      <circle cx="135" cy="140" r="3" fill="#8bc34a"/>
      <circle cx="270" cy="130" r="2" fill="#f44336"/>
    </g>
  </g>

  <g filter="url(#drop-shadow)">
    <path d="M 65 160 L 335 160 L 320 280 L 80 280 Z" fill="#181a20" fill-opacity="0.9" stroke="#2196f3" stroke-width="2" stroke-dasharray="400, 400, 240, 240"/>

    <g id="neural-network" stroke="#00e676" stroke-width="1.2" stroke-linecap="round" stroke-linejoin="round">
      <circle cx="110" cy="190" r="5" fill="#0d1b26" />
      <circle cx="100" cy="210" r="5" fill="#0d1b26" />
      <circle cx="125" cy="195" r="5" fill="#0d1b26" />
      <circle cx="120" cy="225" r="5" fill="#0d1b26" />
      <line x1="110" y1="190" x2="100" y2="210" />
      <line x1="110" y1="190" x2="125" y2="195" />
      <line x1="110" y1="190" x2="120" y2="225" />
      <line x1="100" y1="210" x2="125" y2="195" />
      <line x1="100" y1="210" x2="120" y2="225" />
      <line x1="125" y1="195" x2="120" y2="225" />

      <circle cx="160" cy="180" r="7" fill="#0d1b26" />
      <circle cx="145" cy="210" r="7" fill="#0d1b26" />
      <circle cx="175" cy="220" r="7" fill="#0d1b26" />
      <line x1="110" y1="190" x2="160" y2="180" />
      <line x1="110" y1="190" x2="145" y2="210" />
      <line x1="100" y1="210" x2="145" y2="210" />
      <line x1="125" y1="195" x2="160" y2="180" />
      <line x1="125" y1="195" x2="145" y2="210" />
      <line x1="125" y1="195" x2="175" y2="220" />
      <line x1="120" y1="225" x2="145" y2="210" />
      <line x1="120" y1="225" x2="175" y2="220" />

      <circle cx="200" cy="170" r="9" fill="#0d1b26" stroke="#d7ccc8" stroke-width="3" />
      <circle cx="190" cy="210" r="9" fill="#0d1b26" />
      <circle cx="220" cy="210" r="9" fill="#0d1b26" />
      <circle cx="205" cy="245" r="9" fill="#0d1b26" />
      <line x1="160" y1="180" x2="200" y2="170" />
      <line x1="160" y1="180" x2="190" y2="210" />
      <line x1="160" y1="180" x2="220" y2="210" />
      <line x1="145" y1="210" x2="190" y2="210" />
      <line x1="145" y1="210" x2="205" y2="245" />
      <line x1="175" y1="220" x2="220" y2="210" />
      <line x1="175" y1="220" x2="205" y2="245" />
      <line x1="190" y1="210" x2="205" y2="245" />
      <line x1="220" y1="210" x2="205" y2="245" />

      <circle cx="240" cy="190" r="5" fill="#0d1b26" />
      <circle cx="260" cy="180" r="5" fill="#0d1b26" />
      <circle cx="250" cy="210" r="5" fill="#0d1b26" />
      <circle cx="240" cy="220" r="5" fill="#0d1b26" />
      <circle cx="270" cy="215" r="5" fill="#0d1b26" />
      <line x1="200" y1="170" x2="240" y2="190" />
      <line x1="200" y1="170" x2="260" y2="180" />
      <line x1="220" y1="210" x2="250" y2="210" />
      <line x1="220" y1="210" x2="240" y2="220" />
      <line x1="220" y1="210" x2="270" y2="215" />
      <line x1="240" y1="190" x2="260" y2="180" />
      <line x1="240" y1="190" x2="250" y2="210" />
      <line x1="260" y1="180" x2="250" y2="210" />
      <line x1="260" y1="180" x2="270" y2="215" />
      <line x1="250" y1="210" x2="240" y2="220" />
      <line x1="250" y1="210" x2="270" y2="215" />

      <circle cx="300" cy="200" r="4" fill="#0d1b26" />
      <circle cx="290" cy="220" r="4" fill="#0d1b26" />
      <circle cx="315" cy="220" r="4" fill="#0d1b26" />
      <line x1="260" y1="180" x2="300" y2="200" />
      <line x1="270" y1="215" x2="300" y2="200" />
      <line x1="270" y1="215" x2="290" y2="220" />
      <line x1="270" y1="215" x2="315" y2="220" />
      <line x1="300" y1="200" x2="290" y2="220" />
      <line x1="300" y1="200" x2="315" y2="220" />
    </g>

    <path d="M 285 175 L 330 175 L 330 190 L 285 190 Z" fill="#181a20" stroke="#546e7a" stroke-width="1" fill-opacity="0.8">
    </path>
    <text x="330" y="188" font-family="monospace" font-size="10" fill="#00e676" text-anchor="end">INT8 PRECISION</text>

    <line x1="65" y1="260" x2="120" y2="260" stroke="#f7931a" stroke-width="1" stroke-dasharray="2,2"/>
    <line x1="335" y1="240" x2="280" y2="240" stroke="#f7931a" stroke-width="1" stroke-dasharray="2,2"/>
  </g>

  <circle cx="343" cy="100" r="3" fill="#ff5252" />
  <circle cx="343" cy="112" r="3" fill="#4caf50" />
  <circle cx="343" cy="124" r="3" fill="#2196f3" />
  <path d="M 343 130 L 343 145 M 338 135 L 348 135 M 335 142 L 351 142" stroke="none" fill="none" />

  <g id="core-glow">
    <circle cx="200" cy="170" r="5" fill="#fff" />
  </g>
</svg>```