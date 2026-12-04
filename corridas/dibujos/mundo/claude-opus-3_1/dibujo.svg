<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="sky" cx="50%" cy="50%" r="50%" fx="50%" fy="50%">
      <stop offset="0%" style="stop-color:#87CEEB;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#E6E6FA;stop-opacity:1"/>
    </radialGradient>
    <linearGradient id="ground" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" style="stop-color:#228B22;stop-opacity:1"/>
      <stop offset="100%" style="stop-color:#006400;stop-opacity:1"/>
    </linearGradient>
  </defs>
  
  <rect x="0" y="0" width="400" height="400" fill="url(#sky)"/>
  <rect x="0" y="200" width="400" height="200" fill="url(#ground)"/>
  
  <circle cx="300" cy="100" r="50" fill="#FFDB58">
    <animateTransform attributeName="transform" type="rotate" from="0 300 100" to="360 300 100" dur="5s" repeatCount="indefinite"/>
  </circle>
  
  <g transform="translate(180,300)">
    <rect x="-15" y="-50" width="30" height="50" fill="#A0522D"/>
    <path d="M 0 -50 Q 40 -80 0 -110 Q -40 -80 0 -50" fill="green"/>
  </g>
  
  <g transform="translate(80,320)">
    <rect x="-10" y="-20" width="20" height="20" fill="#A0522D"/>
    <polygon points="-10,-20 10,-20 0,0" fill="red"/>
    <rect x="-4" y="0" width="8" height="20" fill="brown"/>
  </g>

  <g id="clouds">
    <path transform="translate(50,50)" d="M 0 0 Q 20 -10 40 0 Q 60 10 80 0 Q 70 -20 50 -20 Q 30 -20 20 0 Q 10 -10 0 0" fill="white" opacity="0.8"/>
    <path transform="translate(200,30)" d="M 0 0 Q 15 -8 30 0 Q 45 8 60 0 Q 50 -20 30 -20 Q 10 -20 0 0" fill="white" opacity="0.8"/>
  </g>

  <g id="birds">
    <path transform="translate(150,70) rotate(10)" d="M 0 0 Q 5 -5 10 0 Q 15 -5 20 0 Q 25 -5 30 0" stroke="black" stroke-width="2" fill="none"/>
    <path transform="translate(180,100) rotate(-20)" d="M 0 0 Q 5 -5 10 0 Q 15 -5 20 0 Q 25 -5 30 0" stroke="black" stroke-width="2" fill="none"/>
    <path transform="translate(120,80) rotate(-5)" d="M 0 0 Q 5 -5 10 0 Q 15 -5 20 0 Q 25 -5 30 0" stroke="black" stroke-width="2" fill="none"/>
  </g>
  
  <g id="person">
    <circle cx="200" cy="230" r="10" fill="white"/>
    <line x1="200" y1="240" x2="200" y2="265" stroke="white" stroke-width="4"/>
    <line x1="200" y1="250" x2="185" y2="265" stroke="white" stroke-width="4"/>
    <line x1="200" y1="250" x2="215" y2="265" stroke="white" stroke-width="4"/>
    <line x1="185" y1="240" x2="215" y2="240" stroke="white" stroke-width="4"/>  
  </g>
  
  <animateMotion xlink:href="#clouds" path="M 0 0 L 400 0" dur="30s" repeatCount="indefinite"/>
  <animateMotion xlink:href="#birds" path="M 0 0 L 400 0" dur="15s" repeatCount="indefinite"/>
  <animateTransform xlink:href="#person" attributeName="transform" type="translate" values="0,0;20,0;0,0" dur="4s" repeatCount="indefinite"/>
  
</svg>