<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="200" cy="150" r="300">
      <stop offset="0%" stop-color="#140e24"/>
      <stop offset="100%" stop-color="#020105"/>
    </radialGradient>
    <linearGradient id="gradA" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ff00cc"/>
      <stop offset="100%" stop-color="#ff00cc" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="gradB" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00eeff"/>
      <stop offset="100%" stop-color="#00eeff" stop-opacity="0"/>
    </linearGradient>
    <filter id="glow">
      <feGaussianBlur stdDeviation="2.5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="glow-rough">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="3" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="3" xChannelSelector="R" yChannelSelector="G"/>
      <feGaussianBlur stdDeviation="1.5"/>
      <feMerge>
        <feMergeNode/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="thin">
      <feGaussianBlur stdDeviation="1"/>
      <feMerge>
        <feMergeNode/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  <style>
    .tent { fill:none; stroke-linecap:round; animation: flow 4s linear infinite; }
    .g1 { animation-duration:3.5s; }
    .g2 { animation-duration:4.5s; }
    .g3 { animation-duration:2.8s; }
    .star { animation: twinkle 3s ease-in-out infinite alternate; }
    @keyframes flow { from { stroke-dashoffset:600; } to { stroke-dashoffset:0; } }
    @keyframes twinkle { to { transform: scale(1.8); } }
  </style>
  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="180" cy="120" r="1.5" fill="#fff" opacity="0.9" class="star"/>
  <circle cx="80" cy="310" r="1" fill="#fff" opacity="0.7" class="star" style="animation-delay:0.5s"/>
  <circle cx="360" cy="90" r="1.8" fill="#eef" opacity="0.8" class="star" style="animation-delay:1.2s"/>
  <circle cx="320" cy="330" r="1.2" fill="#fff" opacity="0.6" class="star" style="animation-delay:2s"/>
  <circle cx="40" cy="180" r="2" fill="#fff" opacity="0.5" class="star" style="animation-delay:0.8s"/>
  <circle cx="280" cy="50" r="1.5" fill="#ccf" opacity="0.9" class="star" style="animation-delay:1.5s"/>
  
  <!-- Main radial tentacles -->
  <path d="M 200,200 C 190,150 150,100 50,50" stroke="url(#gradA)" stroke-width="2.5" class="tent g3" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 C 210,150 250,100 350,50" stroke="url(#gradB)" stroke-width="2.5" class="tent g2" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 C 150,240 50,280 20,380" stroke="url(#gradA)" stroke-width="2.5" class="tent g1" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 C 250,240 350,280 380,380" stroke="url(#gradB)" stroke-width="2.5" class="tent g3" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  <path d="M 200,200 C 240,190 290,140 330,80" stroke="url(#gradA)" stroke-width="2" class="tent g2" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 C 160,190 110,140 70,80" stroke="url(#gradB)" stroke-width="2" class="tent g1" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 C 160,210 110,260 70,320" stroke="url(#gradA)" stroke-width="2" class="tent g3" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  <path d="M 200,200 C 240,210 290,260 330,320" stroke="url(#gradB)" stroke-width="2" class="tent g2" stroke-dasharray="600,500" filter="url(#glow)"/>

  <!-- Secondary braided tentacles with sharp curves -->
  <path d="M 200,200 C 185,135 100,60 30,20" stroke="url(#gradA)" stroke-width="3.5" class="tent g1" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  <path d="M 200,200 C 215,135 300,60 370,20" stroke="url(#gradB)" stroke-width="3.5" class="tent g2" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  <path d="M 200,200 C 145,245 70,340 40,400" stroke="url(#gradA)" stroke-width="3.5" class="tent g3" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 C 255,245 330,340 360,400" stroke="url(#gradB)" stroke-width="3.5" class="tent g1" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  
  <path d="M 200,200 C 175,120 180,40 160,0" stroke="url(#gradA)" stroke-width="2" class="tent g2" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 225,120 220,40 240,0" stroke="url(#gradB)" stroke-width="2" class="tent g3" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 120,230 40,220 0,170" stroke="url(#gradA)" stroke-width="2" class="tent g1" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 280,230 360,220 400,170" stroke="url(#gradB)" stroke-width="2" class="tent g2" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 150,270 100,370 80,400" stroke="url(#gradB)" stroke-width="2" class="tent g3" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 250,270 300,370 320,400" stroke="url(#gradA)" stroke-width="2" class="tent g1" stroke-dasharray="600,500" filter="url(#thin)"/>

  <!-- Floating inner tendrils -->
  <path d="M 200,200 C 190,160 130,110 100,60" stroke="url(#gradA)" stroke-width="4" class="tent g2" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  <path d="M 200,200 C 210,160 270,110 300,60" stroke="url(#gradB)" stroke-width="4" class="tent g3" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  <path d="M 200,200 C 160,170 110,220 60,240" stroke="url(#gradA)" stroke-width="4" class="tent g1" stroke-dasharray="600,500" filter="url(#glow-rough)"/>
  <path d="M 200,200 C 240,170 290,220 340,240" stroke="url(#gradB)" stroke-width="4" class="tent g2" stroke-dasharray="600,500" filter="url(#glow-rough)"/>

  <!-- Central superstructure -->
  <path d="M 200,200 C 195,195 160,180 140,130" stroke="url(#gradB)" stroke-width="1.2" class="tent g1" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 205,195 240,180 260,130" stroke="url(#gradA)" stroke-width="1.2" class="tent g3" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 195,205 160,220 130,250" stroke="url(#gradB)" stroke-width="1.2" class="tent g2" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 205,205 240,220 270,170" stroke="url(#gradA)" stroke-width="1.2" class="tent g1" stroke-dasharray="600,500" filter="url(#thin)"/>

  <!-- Jagged electrical right side fringe -->
  <path d="M 200,200 Q 240,170 250,110 T 280,40" stroke="#ffffff" stroke-width="2" class="tent g3" opacity="0.8" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 Q 260,210 270,160 T 320,100" stroke="#ffffff" stroke-width="1.5" class="tent g1" opacity="0.7" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 Q 280,230 290,180 T 340,120" stroke="#00eeff" stroke-width="2" class="tent g2" opacity="0.9" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 Q 300,190 310,140 T 360,80" stroke="#ff00cc" stroke-width="1.5" class="tent g3" opacity="0.8" stroke-dasharray="600,500" filter="url(#thin)"/>
  
  <!-- Jagged electrical left side fringe -->
  <path d="M 200,200 Q 160,170 150,110 T 120,40" stroke="#ffffff" stroke-width="2" class="tent g1" opacity="0.8" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 Q 140,210 130,160 T 80,100" stroke="#ffffff" stroke-width="1.5" class="tent g2" opacity="0.7" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 Q 120,230 110,180 T 60,120" stroke="#00eeff" stroke-width="2" class="tent g3" opacity="0.9" stroke-dasharray="600,500" filter="url(#glow)"/>
  <path d="M 200,200 Q 100,190 90,140 T 40,80" stroke="#ff00cc" stroke-width="1.5" class="tent g1" opacity="0.8" stroke-dasharray="600,500" filter="url(#thin)"/>

  <!-- Outer erratic specters and drifting lines -->
  <path d="M 200,200 C 150,120 100,50 50,0" stroke="url(#gradB)" stroke-width="1" class="tent g2" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 250,120 300,50 350,0" stroke="url(#gradA)" stroke-width="1" class="tent g1" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 150,250 80,300 20,400" stroke="url(#gradA)" stroke-width="1" class="tent g3" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 250,250 280,300 380,400" stroke="url(#gradB)" stroke-width="1" class="tent g2" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 180,130 50,180 0,150" stroke="url(#gradA)" stroke-width="1" class="tent g1" stroke-dasharray="600,500" filter="url(#thin)"/>
  <path d="M 200,200 C 220,130 350,180 400,150" stroke="url(#gradB)" stroke-width="1" class="tent g3" stroke-dasharray="600,500" filter="url(#thin)"/>
  
  <!-- Strobe effluvium center and subtle black veins -->
  <circle cx="200" cy="200" r="12" fill="#ffffff" filter="url#glow" opacity="0.95"/>
  <circle cx="200" cy="200" r="6" fill="#000000" opacity="0.8"/>
  <path d="M 200,200 L 190,180 M 200,200 L 210,220 M 200,200 L 180,210 M 200,200 L 220,190" stroke="#000" stroke-width="1.5" opacity="0.9"/>
  <path d="M 200,200 L 195,185 M 200,200 L 205,215" stroke="#000" stroke-width="1.5" opacity="0.9"/>
  <path d="M 200,200 L 215,205 M 200,200 L 185,195" stroke="#000" stroke-width="1.5" opacity="0.9"/>

  <!-- Heavy atmosphere fog overlay -->
  <rect width="400" height="400" fill="#04020f" opacity="0.35" style="pointer-events:none;"/>
</svg>