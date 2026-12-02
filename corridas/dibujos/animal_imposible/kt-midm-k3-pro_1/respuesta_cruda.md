
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="wingGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#ff9900;stop-opacity:0.8"/>
      <stop offset="100%" style="stop-color:#ff0066;stop-opacity:0.5"/>
    </linearGradient>
    <linearGradient id="bodyGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" style="stop-color:#66ccff;stop-opacity:0.9"/>
      <stop offset="100%" style="stop-color:#00cc66;stop-opacity:0.9"/>
    </linearGradient>
  </defs>
  <!-- 胴体（長い楕円） -->
  <ellipse cx="200" cy="250" rx="150" ry="80" fill="url(#bodyGrad)" stroke="#333" stroke-width="3"/>
  <!-- 触手（8本） -->
  <g stroke="#333" stroke-width="3" fill="none">
    <path d="M200 330 C150 380, 100 380, 130 300"/>
    <path d="M200 330 C250 380, 300 380, 270 300"/>
    <path d="M200 330 C180 400, 130 400, 150 320"/>
    <path d="M200 330 C220 400, 270 400, 250 320"/>
    <path d="M150 330 C80 350, 70 300, 110 280"/>
    <path d="M250 330 C320 350, 330 300, 290 280"/>
    <path d="M130 260 C80 250, 60 200, 100 180"/>
    <path d="M270 260 C320 250, 340 200, 300 180"/>
  </g>
  <!-- 首と頭（きりたかどら） -->
  <path d="M200 170 C200 130, 180 100, 130 90" fill="none" stroke="#333" stroke-width="3"/>
  <circle cx="130" cy="85" r="40" fill="#ffcc66" stroke="#333" stroke-width="2"/>
  <ellipse cx="120" cy="80" rx="12" ry="8" fill="#000"/>
  <ellipse cx="140" cy="80" rx="12" ry="8" fill="#000"/>
  <!-- 翼（大きく広がる） -->
  <path d="M70 200 C30 150, 0 100, 20 70 T60 120 C45 80, 55 70, 70 90 Z"
        fill="url(#wingGrad)" stroke="#333" stroke-width="2" opacity="0.8"/>
  <path d="M330 200 C370 150, 400 100, 380 70 T340 120 C355 80, 345 70, 330 90 Z"
        fill="url(#wingGrad)" stroke="#333" stroke-width="2" opacity="0.8"/>
  <!-- 尻尾（らせん） -->
  <path d="M200 300 C200 350, 150 350, 150 360 C150 370, 200 380, 210 390"
        fill="none" stroke="#333" stroke-width="3"/>
  <!-- 角（ねじれ） -->
  <path d="M130 65 C130 45, 140 30, 135 20 C130 10, 120 5, 115 15 C118 25, 130 30, 130 40 C130 55, 120 70, 130 80"
        fill="none" stroke="#ff6600" stroke-width="4"/>
</svg>