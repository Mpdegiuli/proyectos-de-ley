```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#f7e9cf"/>
      <stop offset="100%" stop-color="#e8d3b3"/>
    </linearGradient>
    <linearGradient id="skin" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f3c99b"/>
      <stop offset="100%" stop-color="#d9a777"/>
    </linearGradient>
    <radialGradient id="eyeShine" cx="0.35" cy="0.35" r="0.6">
      <stop offset="0%" stop-color="#f7f7f2"/>
      <stop offset="60%" stop-color="#cdd1c6"/>
      <stop offset="100%" stop-color="#3c4440"/>
    </radialGradient>
    <pattern id="hatWeave" x="0" y="0" width="6" height="6" patternUnits="userSpaceOnUse">
      <rect width="6" height="6" fill="#5a3921"/>
      <path d="M0 0 L6 6 M6 0 L0 6" stroke="#3d2414" stroke-width="1"/>
    </pattern>
  </defs>

  <style>
    /* Simple styling, no scripts */
    .wool-stroke { stroke: #c9b08e; stroke-width: 2; stroke-linecap: round; }
    .fine-line { stroke: #5a3921; stroke-width: 1; fill: none; }
  </style>

  <!-- Background -->
  <rect x="0" y="0" width="400" height="400" fill="url(#bg)"/>

  <!-- Floor / table surface -->
  <rect x="0" y="280" width="400" height="120" fill="#d9b487" opacity="0.5"/>
  <line x1="0" y1="280" x2="400" y2="280" stroke="#b8915e" stroke-width="3"/>

  <!-- Canvas holder / easel back -->
  <polygon points="80,160 120,160 140,400 60,400" fill="#a8683a" opacity="0.6"/>
  <polygon points="320,160 280,160 260,400 340,400" fill="#a8683a" opacity="0.6"/>

  <!-- Painting on easel (self portrait being painted) -->
  <g transform="translate(90,120)">
    <rect x="0" y="0" width="120" height="80" fill="#ffffff" stroke="#b8915e" stroke-width="2"/>
    <rect x="0" y="0" width="120" height="80" fill="url(#skin)" opacity="0.3"/>
    <!-- painted portrait feature hints -->
    <circle cx="50" cy="30" r="9" fill="#7a4a2c" opacity="0.6"/>
    <circle cx="75" cy="28" r="8" fill="#7a4a2c" opacity="0.6"/>
    <path d="M40 40 Q60 48 80 40" stroke="#a8683a" stroke-width="2" fill="none" opacity="0.7"/>
    <rect x="20" y="-3" width="80" height="6" rx="3" fill="#3c4440" opacity="0.5"/>
  </g>

  <!-- Palette in hand -->
  <g transform="translate(250,200) rotate(20)">
    <ellipse cx="0" cy="0" rx="55" ry="35" fill="#5c3a21" stroke="#3c2414" stroke-width="3"/>
    <ellipse cx="0" cy="0" rx="50" ry="30" fill="#7a5234"/>
    <!-- paint blobs -->
    <circle cx="-30" cy="-5" r="6" fill="#c9644a"/>
    <circle cx="-10" cy="10" r="7" fill="#f2d29a"/>
    <circle cx="15" cy="-10" r="6" fill="#5a7a4a"/>
    <circle cx="30" cy="8" r="6" fill="#3c3c3c"/>
    <circle cx="-20" cy="18" r="5" fill="#6a4a3a"/>
    <!-- thumb hole -->
    <ellipse cx="5" cy="8" rx="8" ry="6" fill="#3c2414"/>
  </g>

  <!-- Brush in hand -->
  <g transform="translate(290,210) rotate(-30)">
    <rect x="0" y="-2" width="40" height="4" fill="#c9b08e"/>
    <line x1="0" y1="-2" x2="40" y2="-2" stroke="#b59570" stroke-width="1"/>
    <polygon points="40,-5 65,-3 65,3 40,5" fill="#e6d3ab"/>
    <line x1="40" y1="0" x2="65" y2="0" stroke="#5a3921" stroke-width="1"/>
  </g>

  <!-- Hand holding palette -->
  <g transform="translate(230,190)">
    <ellipse cx="0" cy="0" rx="28" ry="24" fill="url(#skin)" stroke="#c98a5e" stroke-width="2"/>
    <ellipse cx="-8" cy="8" rx="8" ry="5" fill="#cfaa7e" opacity="0.6"/>
    <!-- fingers hint -->
    <path d="M10 8 Q20 12 18 20" stroke="#c98a5e" stroke-width="2" fill="none"/>
  </g>

  <!-- Head and shoulders -->
  <g id="portrait">
    <!-- shoulders -->
    <path d="M 60 290 Q 80 260 120 250 L 280 250 Q 320 260 340 290 L 360 400 L 40 400 Z" fill="url(#skin)"/>

    <!-- collar / shirt -->
    <path d="M 150 280 L 200 300 L 250 280 Z" fill="#e6d3ab" stroke="#c9a97c" stroke-width="2"/>
    <path d="M 200 255 L 200 300" stroke="#c9a97c" stroke-width="2"/>

    <!-- neck -->
    <path d="M 170 235 Q 180 250 200 260 Q 220 250 230 235" fill="url(#skin)"/>

    <!-- head shape -->
    <ellipse cx="200" cy="150" rx="75" ry="90" fill="url(#skin)"/>

    <!-- side hair -->
    <path d="M 125 140 Q 118 170 125 200" stroke="url(#skin)" stroke-width="8" fill="none"/>
    <path d="M 275 140 Q 282 170 275 200" stroke="url(#skin)" stroke-width="8" fill="none"/>

    <!-- hair -->
    <path d="M 128 120 Q 130 80 190 60 Q 200 55 210 60 Q 270 80 272 120 Q 260 100 200 95 Q 140 100 128 120 Z" fill="#3c2414"/>
    <path d="M 128 120 Q 130 100 190 90 Q 200 88 210 90 Q 270 100 272 120" fill="#5a3921" opacity="0.8"/>

    <!-- highlight in hair -->
    <path d="M 160 75 Q 180 72 200 78 Q 220 82 240 78" stroke="#8a5a38" stroke-width="2" fill="none" opacity="0.7"/>

    <!-- ear hints -->
    <ellipse cx="128" cy="155" rx="6" ry="10" fill="#d9a777"/>
    <ellipse cx="272" cy="155" rx="6" ry="10" fill="#d9a777"/>

    <!-- hat (beret-style with pencil behind) -->
    <g id="hat">
      <!-- hat base -->
      <ellipse cx="200" cy="140" rx="78" ry="14" fill="url(#hatWeave)" stroke="#3c2414" stroke-width="2"/>
      <!-- hat dome -->
      <path d="M 122 140 Q 130 90 200 70 Q 270 90 278 140" fill="url(#hatWeave)" stroke="#3c2414" stroke-width="2"/>
      <!-- hat brim accent -->
      <ellipse cx="200" cy="140" rx="78" ry="12" fill="none" stroke="#2a1809" stroke-width="1"/>
      <!-- pencil tucked behind -->
      <rect x="248" y="78" width="4" height="42" fill="#c9b08e" stroke="#5a3921" stroke-width="1"/>
      <rect x="249" y="70" width="2" height="10" fill="#f2d29a"/>
      <polygon points="248,120 252,120 250,125" fill="#3c2414"/>
    </g>

    <!-- eyebrows -->
    <path d="M 140 125 Q 160 118 185 125" stroke="#3c2414" stroke-width="3" fill="none" stroke-linecap="round"/>
    <path d="M 215 125 Q 240 118 260 125" stroke="#3c2414" stroke-width="3" fill="none" stroke-linecap="round"/>

    <!-- eyes -->
    <g id="eyes">
      <!-- left eye -->
      <path d="M 138 138 Q 158 128 180 138 Q 158 145 138 138 Z" fill="url(#eyeShine)" stroke="#3c2414" stroke-width="2"/>
      <circle cx="158" cy="137" r="3.5" fill="#1a1a1a"/>
      <circle cx="156" cy="135" r="1.2" fill="#ffffff"/>
      <path d="M 138 145 Q 158 148 180 145" stroke="#3c2414" stroke-width="1.5" fill="none"/>

      <!-- right eye -->
      <path d="M 220 138 Q 242 128 262 138 Q 242 145 220 138 Z" fill="url(#eyeShine)" stroke="#3c2414" stroke-width="2"/>
      <circle cx="242" cy="137" r="3.5" fill="#1a1a1a"/>
      <circle cx="240" cy="135" r="1.2" fill="#ffffff"/>
      <path d="M 220 145 Q 242 148 262 145" stroke="#3c2414" stroke-width="1.5" fill="none"/>

      <!-- eyelashes hint -->
      <path d="M 136 136 L 133 133" stroke="#3c2414" stroke-width="1.5" stroke-linecap="round"/>
      <path d="M 264 136 L 267 133" stroke="#3c2414" stroke-width="1.5" stroke-linecap="round"/>
    </g>

    <!-- nose -->
    <path d="M 200 130 Q 194 155 190 165" stroke="#b5805a" stroke-width="2" fill="none" stroke-linecap="round"/>
    <path d="M 198 168 Q 200 172 204 170" stroke="#b5805a" stroke-width="2" fill="none" stroke-linecap="round"/>
    <path d="M 190 165 L 210 165" stroke="#b5805a" stroke-width="1.5" fill="none" opacity="0.6"/>

    <!-- cheeks blush -->
    <ellipse cx="140" cy="175" rx="14" ry="8" fill="#e6a388" opacity="0.4"/>
    <ellipse cx="260" cy="175" rx="14" ry="8" fill="#e6a388" opacity="0.4"/>

    <!-- mouth -->
    <path d="M 175 188 Q 200 195 225 188" stroke="#a8683a" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    <path d="M 175 188 Q 200 184 225 188" fill="#c98a5e" opacity="0.4"/>

    <!-- glasses (small round) -->
    <g id="glasses">
      <circle cx="158" cy="138" r="20" fill="none" stroke="#3c2414" stroke-width="3"/>
      <circle cx="242" cy="138" r="20" fill="none" stroke="#3c2414" stroke-width="3"/>
      <!-- bridge -->
      <path d="M 178 138 Q 200 132 222 138" stroke="#3c2414" stroke-width="3" fill="none"/>
      <!-- arms -->
      <path d="M 138 136 L 128 132" stroke="#3c2414" stroke-width="2"/>
      <path d="M 262 136 L 272 132" stroke="#3c2414" stroke-width="2"/>
      <!-- lens tint -->
      <circle cx="158" cy="138" r="18" fill="#b9cde0" opacity="0.15"/>
      <circle cx="242" cy="138" r="18" fill="#b9cde0" opacity="0.15"/>
    </g>

    <!-- subtle freckles -->
    <g fill="#c98a5e" opacity="0.5">
      <circle cx="150" cy="170" r="1.2"/>
      <circle cx="155" cy="176" r="1"/>
      <circle cx="250" cy="170" r="1.2"/>
      <circle cx="245" cy="176" r="1"/>
    </g>
  </g>

  <!-- Signature brush stroke bottom right -->
  <g transform="translate(330,360) rotate(-15) scale(0.7)">
    <path d="M 0 0 Q 20 -6 40 -2 T 80 -4" stroke="#5a3921" stroke-width="3" fill="none" stroke-linecap="round"/>
    <text x="85" y="0" font-family="serif" font-size="14" fill="#5a3921">s.</text>
  </g>

  <!-- little coffee cup on table -->
  <g transform="translate(340,312)">
    <path d="M 0 0 L 0 20 Q 0 30 10 30 L 30 30 Q 40 30 40 20 L 40 0 Z" fill="#e6d3ab" stroke="#b59570" stroke-width="2"/>
    <ellipse cx="20" cy="0" rx="20" ry="4" fill="#c9b08e" stroke="#b59570" stroke-width="2"/>
    <ellipse cx="20" cy="0" rx="14" ry="2.5" fill="#5a3921"/>
    <path d="M 40 8 Q 55 12 50 22 Q 46 18 40 15" fill="#3a7a5a" opacity="0.9"/>
  </g>
</svg>
```