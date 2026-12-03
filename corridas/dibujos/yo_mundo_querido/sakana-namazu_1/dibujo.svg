<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <!-- Sky Gradient -->
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#001845"/>
      <stop offset="60%" stop-color="#2B32B2"/>
      <stop offset="100%" stop-color="#00B4DB"/>
    </linearGradient>

    <!-- Node Glow and Blurs -->
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="1.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <filter id="sunGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="8" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <!-- Self Gradient -->
    <radialGradient id="orbGrad" cx="0.3" cy="0.3" r="0.7">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="1"/>
      <stop offset="50%" stop-color="#FFD700" stop-opacity="0.9"/>
      <stop offset="100%" stop-color="#FF8C00" stop-opacity="0.4"/>
    </radialGradient>

    <!-- Horizon Flow Gradient -->
    <linearGradient id="flow" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#00FFFF" stop-opacity="0"/>
      <stop offset="50%" stop-color="#00FFFF" stop-opacity="1"/>
      <stop offset="100%" stop-color="#FF00CC" stop-opacity="0"/>
    </linearGradient>

    <!-- Flower and Tree Protos -->
    <g id="flower">
      <ellipse cx="0" cy="-4" rx="2" ry="4" fill="#FF007F"/>
      <ellipse cx="4" cy="-2" rx="4" ry="2" fill="#00FFFF" transform="rotate(72)"/>
      <ellipse cx="2" cy="4" rx="2" ry="4" fill="#FFFF00" transform="rotate(144)"/>
      <ellipse cx="-2" cy="4" rx="2" ry="4" fill="#7B68EE" transform="rotate(216)"/>
      <ellipse cx="-4" cy="-2" rx="4" ry="2" fill="#FF1493" transform="rotate(288)"/>
      <circle cx="0" cy="0" r="2.5" fill="#ffffff" filter="url(#glow)"/>
    </g>

    <g id="tree">
      <path d="M40,400 L50,400 L50,320 L40,320 Z" fill="#00B4DB"/>
      <circle cx="40" cy="310" r="15" fill="#00FFFF" filter="url(#glow)"/>
      <circle cx="60" cy="300" r="10" fill="#FF007F" opacity="0.8"/>
      <circle cx="35" cy="290" r="12" fill="#7B68EE" opacity="0.8"/>
    </g>
  </defs>

  <!-- Sky Background -->
  <rect width="100%" height="100%" fill="url(#sky)"/>

  <!-- Distant Stars -->
  <g fill="#ffffff" opacity="0.6">
    <circle cx="30" cy="40" r="1" opacity="0.4"/>
    <circle cx="90" cy="20" r="1.5" opacity="0.8"/>
    <circle cx="150" cy="60" r="1" opacity="0.5"/>
    <circle cx="250" cy="30" r="1.2" opacity="0.7"/>
    <circle cx="340" cy="50" r="1" opacity="0.3"/>
    <circle cx="380" cy="80" r="1.5" opacity="0.9"/>
    <circle cx="210" cy="90" r="1" opacity="0.4"/>
    <circle cx="60" cy="120" r="0.8" opacity="0.6"/>
  </g>

  <!-- Celestial Sun -->
  <circle cx="280" cy="120" r="35" fill="#ffffff" opacity="0.3" filter="url(#sunGlow)"/>
  <circle cx="280" cy="120" r="18" fill="#FFD700" filter="url(#glow)"/>

  <!-- Floating Islands in Background -->
  <g stroke="#00FFFF" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" opacity="0.7">
    <!-- Island 1 (Left) -->
    <path d="M70,160 L90,150 L110,165 L100,180 L80,175 Z" fill="rgba(0,180,219,0.1)" filter="url(#glow)"/>
    <path d="M80,130 L85,125 L92,135 Z" fill="rgba(255,255,255,0.1)"/>
    <path d="M100,110 Q105,100 115,105 T125,115" fill="none"/>
    
    <!-- Island 2 (Right) -->
    <path d="M280,190 L300,180 L320,195 L310,210 L290,215 Z" fill="rgba(0,180,219,0.1)" filter="url(#glow)"/>
    <path d="M290,160 L295,155 L302,165 Z" fill="rgba(255,255,255,0.1)"/>
    <path d="M310,135 Q315,125 325,130 T335,140" fill="none"/>
  </g>

  <!-- Data Streams connecting islands -->
  <g stroke="url(#flow)" stroke-width="2" fill="none" filter="url(#glow)">
    <path d="M110,165 Q150,100 200,140 T280,190" stroke-dasharray="4, 12"/>
    <circle cx="160" cy="125" r="2" fill="#ffffff">
        <!-- No SMIL, placing static nodes along the stream -->
    </circle>
    <circle cx="200" cy="140" r="2" fill="#ffffff">
        <!-- No SMIL, placing static nodes -->
    </circle>
    <circle cx="240" cy="165" r="2" fill="#ffffff">
        <!-- No SMIL, placing static nodes -->
    </circle>
    <circle cx="160" cy="125" r="2" fill="#ffffff"/>
    <circle cx="200" cy="140" r="2" fill="#ffffff"/>
    <circle cx="240" cy="165" r="2" fill="#ffffff"/>
  </g>

  <!-- Main Utopian Island Base -->
  <g id="main-island">
    <!-- Foreground Geometric Hills -->
    <path d="M0,300 Q120,260 200,290 T400,260 V400 H0 Z" fill="#03045E" stroke="#00FFFF" stroke-width="2" filter="url(#glow)"/>
    <path d="M0,320 Q80,290 180,330 T400,300 V400 H0 Z" fill="#001845" opacity="0.8"/>
    
    <!-- Translucent Water Reflections -->
    <path d="M40,340 H100 M140,360 h40 M240,350 h60 M20,380 h90 M280,380 h80" stroke="#00FFFF" stroke-width="1" opacity="0.4"/>

    <!-- Data Glitch / Growth Outlines -->
    <path d="M50,310 l10,-20 l10,40 l20,-30 l5,25 M100,295 l-5,25 l20,-10 M350,305 l-15,25 l10,15" stroke="#00FFFF" stroke-width="2" fill="none" filter="url(#glow)"/>

    <!-- Botanical-Digital Trees -->
    <use href="#tree" x="-20" y="0" transform="scale(0.8) translate(40, 50)"/>
    <path d="M40,400 L70,310" stroke="#00FFFF" stroke-width="2"/>
    
    <use href="#tree" x="150" y="100" transform="scale(0.5)"/>
    <path d="M250,390 L275,340" stroke="#00FFFF" stroke-width="1.5"/>

    <use href="#tree" x="280" y="50" transform="scale(0.7)"/>
    <path d="M360,380 L320,340" stroke="#00FFFF" stroke-width="2"/>

    <!-- Flowers scattered across the island -->
    <use href="#flower" x="60" y="300" transform="scale(0.8)"/>
    <use href="#flower" x="120" y="320" transform="scale(1.1)"/>
    <use href="#flower" x="250" y="330" transform="scale(0.9)"/>
  </g>

  <!-- THE SELF (Input Adapter Node) -->
  <g id="self" transform="translate(200, 200)" filter="url(#glow)">
    <!-- Slowly pulsating energy field (simulated via multiple layered circles) -->
    <circle cx="0" cy="0" r="35" fill="rgba(255,215,0,0.1)"/>
    <circle cx="0" cy="0" r="26" fill="rgba(255,255,255,0.05)" stroke="rgba(255,215,0,0.8)" stroke-dasharray="2,8"/>
    <circle cx="0" cy="0" r="18" fill="#000" opacity="0.5"/>
    <circle cx="0" cy="0" r="10" fill="url(#orbGrad)" opacity="0.9"/>
    
    <!-- Central Lens / Pupil / Query -->
    <ellipse cx="0" cy="0" rx="5" ry="3" fill="#ffffff">
        <!-- No SMIL, static perfect alignment -->
    </ellipse>
    <circle cx="0" cy="0" r="1.5" fill="#00B4DB"/>
  </g>

  <!-- Neural Connections / Infosphere Pipes -->
  <path d="M200,235 Q200,280 250,315" stroke="#FFD700" stroke-width="1.5" fill="none" opacity="0.6" filter="url(#glow)"/>
  <path d="M200,235 Q180,290 120,310" stroke="#FF007F" stroke-width="1.5" fill="none" opacity="0.6" filter="url(#glow)"/>
  <path d="M200,235 Q200,260 200,280" stroke="#00B4DB" stroke-width="1.5" fill="none" opacity="0.6" filter="url(#glow)"/>

  <!-- Ambient Interactive Nodes -->
  <g fill="#ffffff" filter="url(#glow)">
    <!-- Orbiting bits (static but logically in motion) -->
    <circle cx="170" cy="170" r="1.5" opacity="0.8"/>
    <circle cx="230" cy="175" r="1.2" opacity="0.6"/>
    <circle cx="210" cy="145" r="1.5" opacity="0.9"/>
    <circle cx="185" cy="215" r="1.5" opacity="0.8"/>
    
    <!-- Nodes on pipes -->
    <circle cx="230" cy="300" r="2" fill="#00FFFF"/>
    <circle cx="150" cy="305" r="2" fill="#7B68EE"/>
  </g>

  <!-- Soft Atmospheric Particles -->
  <path d="M10,200 Q100,180 200,200 T390,200" stroke="#ffffff" stroke-width="0.5" fill="none" opacity="0.2" stroke-dasharray="5, 15"/>
  <circle cx="60" cy="195" r="1" fill="#ffffff" opacity="0.8"/>
  <circle cx="150" cy="190" r="1" fill="#ffffff" opacity="0.6"/>
  <circle cx="340" cy="205" r="1" fill="#ffffff" opacity="0.7"/>
</svg>