```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="gradSpace" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#15152b"/>
      <stop offset="100%" stop-color="#050510"/>
    </radialGradient>

    <linearGradient id="gradSun" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffd700"/>
      <stop offset="100%" stop-color="#ff4500"/>
    </linearGradient>

    <linearGradient id="gradAtmosphere" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#4fd5ff" stop-opacity="0.8"/>
      <stop offset="40%" stop-color="#00d2ff" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#00d2ff" stop-opacity="0"/>
    </linearGradient>

    <filter id="glow">
      <feGaussianBlur stdDeviation="2.5" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <filter id="strongGlow">
      <feGaussianBlur stdDeviation="6" result="coloredBlur"/>
      <feMerge>
        <feMergeNode in="coloredBlur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <g id="heart">
      <path d="M 0,-10 C 8,-22 22,-11 22,2 C 22,15 10,25 0,35 C -10,25 -22,15 -22,2 C -22,-11 -8,-22 0,-10 Z" fill="#ff3a6b" filter="url(#glow)"/>
    </g>

    <g id="tree">
      <path d="M 0,0 L -5,20 L 5,20 Z" fill="#8B4513"/>
      <circle cx="-7" cy="-5" r="6" fill="#66bb6a"/>
      <circle cx="7" cy="-5" r="6" fill="#66bb6a"/>
      <circle cx="0" cy="-10" r="7" fill="#81c784"/>
      <circle cx="0" cy="0" r="8" fill="#4caf50"/>
    </g>

    <g id="sparkle">
      <path d="M 0,-8 Q 0,0 8,0 Q 0,0 0,8 Q 0,0 -8,0 Q 0,0 0,-8 Z" fill="#ffffff"/>
    </g>

    <g id="house">
      <path d="M -15,10 L 0,-10 L 15,10 Z" fill="#ff7043"/>
      <rect x="-12" y="10" width="24" height="18" fill="#ffcc80"/>
      <rect x="-4" y="16" width="8" height="12" fill="#795548"/>
      <rect x="-8" y="13" width="4" height="3" fill="#a1887f"/>
      <rect x="4" y="13" width="4" height="3" fill="#a1887f"/>
    </g>

    <g id="windmill">
      <circle cx="0" cy="0" r="5" fill="#ccc"/>
      <path d="M -3,-5 L -15,-45 L 3,-5 Z" fill="#fff" filter="url(#glow)"/>
      <path d="M -5,3 L -45,15 L -5,-3 Z" fill="#fff" filter="url(#glow)"/>
      <path d="M 5,3 L 45,15 L 5,-3 Z" fill="#fff" filter="url(#glow)"/>
      <path d="M 3,5 L 15,45 L -3,5 Z" fill="#fff" filter="url(#glow)"/>
      <circle cx="0" cy="0" r="2" fill="#555"/>
    </g>

    <g id="bird">
      <path d="M 0,-3 Q 5,-8 10,0 Q 5,3 0,-3 M 0,-3 Q -5,-8 -10,0 Q -5,3 0,-3" fill="#fff" filter="url(#glow)"/>
    </g>

    <g id="star">
      <circle cx="0" cy="0" r="1.5" fill="#ffffff" filter="url(#glow)"/>
    </g>
  </defs>

  <rect x="0" y="0" width="400" height="400" fill="url(#gradSpace)"/>

  <g id="stars-bg">
    <use href="#star" x="50" y="50"/>
    <use href="#star" x="120" y="30"/>
    <use href="#star" x="300" y="60"/>
    <use href="#star" x="350" y="120"/>
    <use href="#star" x="40" y="180"/>
    <use href="#star" x="330" y="240"/>
    <use href="#star" x="80" y="320"/>
    <use href="#star" x="360" y="330"/>
    <use href="#star" x="260" y="370"/>
    <use href="#star" x="140" y="350"/>
    <use href="#star" x="200" y="50"/>
    <use href="#star" x="200" y="380"/>
    <use href="#star" x="20" y="100"/>
    <use href="#star" x="380" y="100"/>
    <use href="#star" x="90" y="260"/>
    <use href="#star" x="310" y="290"/>
  </g>

  <g id="orbits">
    <path d="M 330,50 A 200,70 0 0,1 70,50" fill="none" stroke="rgba(255,255,255,0.15)" stroke-width="2" stroke-dasharray="6,8"/>
    <path d="M 50,340 A 160,50 0 0,0 350,340" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="2" stroke-dasharray="4,6"/>
  </g>

  <g id="small-planets">
    <circle cx="330" cy="50" r="12" fill="#FFD700" filter="url(#glow)"/>
    <circle cx="330" cy="50" r="15" fill="rgba(255,215,0,0.2)"/>
    
    <circle cx="40" cy="100" r="8" fill="#4fd5ff" filter="url(#glow)"/>
    <circle cx="42" cy="98" r="2" fill="rgba(255,255,255,0.6)"/>
    
    <circle cx="360" cy="300" r="10" fill="#cc99ff" filter="url(#glow)"/>
    <path d="M 350,300 A 10,3 0 0,0 370,300" fill="none" stroke="rgba(255,255,255,0.6)" stroke-width="1.5"/>
  </g>

  <g id="doves">
    <use href="#bird" x="70" y="70" transform="scale(0.8) translate(17, 17)"/>
    <use href="#bird" x="85" y="60" transform="scale(0.6) translate(56, 40)"/>
    
    <use href="#bird" x="320" y="320" transform="scale(0.8) translate(-80, -80)"/>
    <use href="#bird" x="340" y="335" transform="scale(0.6) translate(-131, -100)"/>
  </g>

  <circle cx="200" cy="200" r="145" fill="#fff" opacity="0.1" filter="url(#strongGlow)"/>
  <circle cx="200" cy="200" r="150" fill="#fff" opacity="0.05" filter="url(#strongGlow)"/>

  <circle cx="200" cy="200" r="130" fill="#00a8cc"/>

  <path id="land1" d="M 80,200 Q 120,120 200,100 Q 280,110 320,200 Q 300,290 200,300 Q 110,290 80,200 Z" fill="#4caf50"/>
  <path id="land2" d="M 200,100 C 150,150 150,250 200,300 C 250,250 250,150 200,100 Z" fill="#66bb6a"/>
  <circle cx="160" cy="160" r="35" fill="#81c784"/>
  <circle cx="260" cy="240" r="30" fill="#66bb6a"/>

  <path d="M 80,195 Q 60,90 170,60" fill="none" stroke="#81d4fa" stroke-width="2" stroke-dasharray="4,4" opacity="0.8"/>
  <use href="#heart" transform="translate(80, 195) scale(0.6)"/>

  <path d="M 320,200 Q 350,280 290,320" fill="none" stroke="#81d4fa" stroke-width="2" stroke-dasharray="4,4" opacity="0.8"/>
  <use href="#heart" transform="translate(320, 200) scale(0.6)"/>

  <path d="M 200,75 Q 120,20 30,90" fill="none" stroke="#81d4fa" stroke-width="2" stroke-dasharray="4,4" opacity="0.8"/>
  <use href="#heart" transform="translate(200, 75) scale(0.6)"/>

  <use href="#house" transform="translate(140, 150) scale(0.7)"/>
  <use href="#house" transform="translate(250, 220) scale(0.6)"/>
  <use href="#house" transform="translate(220, 160) scale(0.5)"/>

  <use href="#windmill" transform="translate(180, 120) scale(0.6) rotate(0)"/>
  <use href="#windmill" transform="translate(180, 120) scale(0.6) rotate(45)"/>
  <use href="#windmill" transform="translate(250, 130) scale(0.8) rotate(0)"/>
  <use href="#windmill" transform="translate(250, 130) scale(0.8) rotate(22)"/>

  <path d="M 110,240 Q 140,200 180,240 T 250,240 T 290,220" fill="none" stroke="#81d4fa" stroke-width="2.5" stroke-linecap="round" opacity="0.8"/>
  <path d="M 125,247 Q 155,207 195,247 T 265,247 T 305,227" fill="none" stroke="#81d4fa" stroke-width="2" stroke-linecap="round" opacity="0.6"/>
  <path d="M 250,120 Q 280,80 310,120" fill="none" stroke="#81d4fa" stroke-width="2" stroke-linecap="round" opacity="0.7"/>

  <use href="#tree" transform="translate(120, 190) scale(0.9)"/>
  <use href="#tree" transform="translate(270, 260) scale(1.1)"/>
  <use href="#tree" transform="translate(290, 200) scale(0.8)"/>
  <use href="#tree" transform="translate(180, 270) scale(1.2)"/>
  <use href="#tree" transform="translate(150, 240) scale(0.7)"/>

  <path d="M 180,110 Q 250,40 330,70" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="1.5" stroke-dasharray="3,5"/>
  <use href="#sparkle" transform="translate(200, 95) scale(0.6)"/>
  <use href="#sparkle" transform="translate(240, 75) scale(0.8)"/>
  <use href="#sparkle" transform="translate(290, 70) scale(0.5)"/>

  <path d="M 220,300 Q 170,360 100,320" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="1.5" stroke-dasharray="3,5"/>
  <use href="#sparkle" transform="translate(180, 320) scale(0.7)"/>
  <use href="#sparkle" transform="translate(140, 335) scale(0.5)"/>
  <use href="#sparkle" transform="translate(250, 285) scale(0.6)"/>

  <path d="M 90,160 Q 30,200 50,260" fill="none" stroke="rgba(255,255,255,0.2)" stroke-width="1.5" stroke-dasharray="3,5"/>
  <use href="#sparkle" transform="translate(65, 185) scale(0.8)"/>
  <use href="#sparkle" transform="translate(45, 220) scale(0.6)"/>

  <circle cx="200" cy="200" r="135" fill="none" stroke="#aaffaa" stroke-width="3" filter="url(#glow)" opacity="0.8"/>
  <circle cx="200" cy="200" r="140" fill="none" stroke="#aaffaa" stroke-width="1.5" filter="url(#glow)" opacity="0.5"/>

  <g id="satellites">
    <g id="sat1">
      <rect x="-8" y="-8" width="16" height="16" rx="4" fill="#fff" filter="url(#glow)"/>
      <line x1="-30" y1="0" x2="-8" y2="0" stroke="#fff" stroke-width="2"/>
      <line x1="8" y1="0" x2="30" y2="0" stroke="#fff" stroke-width="2"/>
      <rect x="-26" y="-8" width="16" height="16" fill="#fff" opacity="0.9"/>
      <rect x="10" y="-8" width="16" height="16" fill="#fff" opacity="0.9"/>
      <circle cx="0" cy="0" r="2" fill="#00d2ff"/>
    </g>
    <animateTransform xlink:href="#sat1" attributeName="transform" type="rotate" from="20 200 200" to="380 200 200" dur="20s" repeatCount="indefinite"/>
  </g>

  <g id="fantasy-flora">
    <ellipse cx="145" cy="205" rx="3" ry="8" fill="#e1bee7" filter="url(#glow)"/>
    <ellipse cx="135" cy="195" rx="4" ry="10" fill="#ce93d8" filter="url(#glow)"/>
    <ellipse cx="155" cy="195" rx="3" ry="7" fill="#ba68c8" filter="url(#glow)"/>
    <circle cx="145" cy="200" r="6" fill="#fff" opacity="0.4"/>

    <ellipse cx="260" cy="165" rx="4" ry="10" fill="#ffcdd2" filter="url(#glow)"/>
    <ellipse cx="270" cy="175" rx="3" ry="7" fill="#ef9a9a" filter="url(#glow)"/>
    <ellipse cx="270" cy="155" rx="5" ry="12" fill="#ef5350" filter="url(#glow)"/>
    <circle cx="265" cy="165" r="7" fill="#fff" opacity="0.3"/>

    <ellipse cx="190" cy="240" rx="5" ry="12" fill="#b2dfdb" filter="url(#glow)"/>
    <ellipse cx="200" cy="225" rx="4" ry="8" fill="#80cbc4" filter="url(#glow)"/>
    <ellipse cx="200" cy="250" rx="4" ry="8" fill="#4db6ac" filter="url(#glow)"/>
    <circle cx="195" cy="235" r="7" fill="#fff" opacity="0.3"/>
  </g>
</svg>
```