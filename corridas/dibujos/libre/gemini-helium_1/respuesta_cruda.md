<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0b1533"/>
      <stop offset="34%" stop-color="#1e2d57"/>
      <stop offset="60%" stop-color="#5a3b6e"/>
      <stop offset="80%" stop-color="#c45c6a"/>
      <stop offset="93%" stop-color="#f09a60"/>
      <stop offset="100%" stop-color="#f9d48b"/>
    </linearGradient>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5e436c"/>
      <stop offset="18%" stop-color="#2e4268"/>
      <stop offset="52%" stop-color="#163452"/>
      <stop offset="100%" stop-color="#0a1f36"/>
    </linearGradient>
    <radialGradient id="moonGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff4d1" stop-opacity="0.55"/>
      <stop offset="45%" stop-color="#ffd99a" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#ffd99a" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="lanternGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fffdf0" stop-opacity="1"/>
      <stop offset="30%" stop-color="#ffe082" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#ffb74d" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="beamL" x1="1" y1="0.5" x2="0" y2="0.5">
      <stop offset="0%" stop-color="#fff4b8" stop-opacity="0.62"/>
      <stop offset="40%" stop-color="#ffe599" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#ffe599" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="beamR" x1="0" y1="0.5" x2="1" y2="0.5">
      <stop offset="0%" stop-color="#fff4b8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#ffe599" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="towerW" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#fff3dc"/>
      <stop offset="55%" stop-color="#e8dfd3"/>
      <stop offset="100%" stop-color="#9ca6ba"/>
    </linearGradient>
    <linearGradient id="towerR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#e4604e"/>
      <stop offset="55%" stop-color="#be3b36"/>
      <stop offset="100%" stop-color="#6e212e"/>
    </linearGradient>
    <linearGradient id="sailG" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffe9c6"/>
      <stop offset="100%" stop-color="#d49aa0"/>
    </linearGradient>
    <linearGradient id="winGlow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fff6c2"/>
      <stop offset="100%" stop-color="#f7b046"/>
    </linearGradient>
    <linearGradient id="sunRefl" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f5a570" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#f5a570" stop-opacity="0"/>
    </linearGradient>
    <mask id="moonMask">
      <rect width="400" height="400" fill="#fff"/>
      <circle cx="105" cy="78" r="21" fill="#000"/>
    </mask>
    <clipPath id="towerClip">
      <polygon points="278,238 322,238 314,124 286,124"/>
    </clipPath>
    <clipPath id="seaClip">
      <rect x="0" y="255" width="400" height="145"/>
    </clipPath>
  </defs>

  <!-- Sky -->
  <rect x="0" y="0" width="400" height="258" fill="url(#sky)"/>

  <!-- Stars -->
  <g fill="#fff5d6">
    <circle cx="32" cy="28" r="1.1" opacity="0.8"/>
    <circle cx="64" cy="48" r="0.8" opacity="0.6"/>
    <circle cx="152" cy="22" r="1.2" opacity="0.9"/>
    <circle cx="195" cy="54" r="0.9" opacity="0.7"/>
    <circle cx="228" cy="30" r="1.1" opacity="0.85"/>
    <circle cx="268" cy="44" r="0.8" opacity="0.65"/>
    <circle cx="332" cy="24" r="1.3" opacity="0.9"/>
    <circle cx="372" cy="46" r="1" opacity="0.75"/>
    <circle cx="355" cy="78" r="0.8" opacity="0.6"/>
    <circle cx="46" cy="112" r="0.9" opacity="0.6"/>
    <circle cx="168" cy="96" r="1" opacity="0.55"/>
    <circle cx="250" cy="82" r="0.8" opacity="0.55"/>
    <circle cx="384" cy="108" r="0.7" opacity="0.45"/>
    <circle cx="18" cy="68" r="0.9" opacity="0.75"/>
    <circle cx="132" cy="126" r="0.7" opacity="0.45"/>
    <path d="M196 20 l1.3 4 4 1.3-4 1.3-1.3 4-1.3-4-4-1.3 4-1.3z" opacity="0.9"/>
    <path d="M312 46 l1 3 3 1-3 1-1 3-1-3-3-1 3-1z" opacity="0.8"/>
    <path d="M44 82 l0.9 2.7 2.7 0.9-2.7 0.9-0.9 2.7-0.9-2.7-2.7-0.9 2.7-0.9z" opacity="0.7"/>
  </g>

  <!-- Crescent Moon -->
  <circle cx="94" cy="86" r="58" fill="url(#moonGlow)"/>
  <circle cx="94" cy="86" r="22" fill="#fff2cc" mask="url(#moonMask)"/>

  <!-- Lighthouse Beams -->
  <polygon points="292,104 292,118 0,192 0,24" fill="url(#beamL)"/>
  <polygon points="308,106 308,117 400,148 400,72" fill="url(#beamR)"/>

  <!-- Clouds -->
  <g opacity="0.82">
    <path d="M-10 186 Q20 174 52 178 Q72 162 104 166 Q128 168 142 186 Z" fill="#8e5273"/>
    <path d="M-10 186 Q60 181 142 186 L138 189 Q55 186 -10 190 Z" fill="#f3a877" opacity="0.5"/>
    <path d="M168 196 Q188 185 212 188 Q232 176 258 184 Q274 186 284 196 Z" fill="#7c4a72" opacity="0.72"/>
    <path d="M16 140 Q32 132 50 135 Q64 128 80 136 Q90 138 96 142 L12 142 Z" fill="#463765" opacity="0.6"/>
    <path d="M332 172 Q350 162 372 166 Q388 158 412 164 L412 175 L330 175 Z" fill="#6b446f" opacity="0.65"/>
  </g>

  <!-- Distant Headland & Birds -->
  <path d="M0 256 L0 232 Q32 222 58 232 Q88 220 118 236 Q142 246 168 256 Z" fill="#2c2d54"/>
  <path d="M0 256 L0 242 Q40 234 78 244 Q112 246 144 256 Z" fill="#1e2446"/>
  <g fill="none" stroke="#2c1d3d" stroke-width="1.4" stroke-linecap="round">
    <path d="M150 202 q4-4 8 0 q4-4 8 0"/>
    <path d="M168 192 q3-3 6 0 q3-3 6 0"/>
    <path d="M138 214 q3-3 6 0 q3-3 6 0"/>
  </g>

  <!-- Sea -->
  <rect x="0" y="255" width="400" height="145" fill="url(#sea)"/>
  <g clip-path="url(#seaClip)">
    <!-- Horizon & Moon Shimmer -->
    <ellipse cx="94" cy="256" rx="135" ry="26" fill="url(#sunRefl)"/>
    <g fill="#ffe6b0" opacity="0.45">
      <rect x="74" y="261" width="42" height="2" rx="1"/>
      <rect x="82" y="267" width="30" height="1.8" rx="0.9"/>
      <rect x="66" y="274" width="54" height="2" rx="1"/>
      <rect x="80" y="282" width="34" height="1.8" rx="0.9"/>
      <rect x="68" y="292" width="48" height="2.2" rx="1.1"/>
      <rect x="84" y="302" width="26" height="1.8" rx="0.9"/>
      <rect x="72" y="314" width="40" height="2" rx="1"/>
    </g>
    <!-- Subtle horizon sheen -->
    <path d="M0 264 Q80 261 160 265 T320 264 T400 265" stroke="#f5b482" stroke-width="1" fill="none" opacity="0.35"/>
    <path d="M0 278 Q90 274 180 279 T360 278" stroke="#7f6a96" stroke-width="1" fill="none" opacity="0.3"/>

    <!-- Sailboat Reflection -->
    <g opacity="0.22" fill="#f7c594">
      <polygon points="103,286 122,286 103,310"/>
      <polygon points="101,286 84,286 101,306"/>
      <path d="M80 286 L128 286 L122 290 L86 290 Z"/>
    </g>
  </g>

  <!-- Sailboat -->
  <g>
    <line x1="102" y1="238" x2="102" y2="278" stroke="#2c1d2e" stroke-width="1.8"/>
    <path d="M103 240 Q119 256 122 273 L103 275 Z" fill="url(#sailG)"/>
    <path d="M101 244 Q88 258 83 274 L101 275 Z" fill="#f5d5a7"/>
    <path d="M78 276 Q104 278 128 275 L122 284 L84 284 Z" fill="#2b1e2e"/>
    <path d="M82 279 Q104 280 124 278" stroke="#d97b59" stroke-width="1" fill="none" opacity="0.7"/>
  </g>

  <!-- Rocky Cliff / Headland -->
  <g>
    <polygon points="168,324 196,282 222,248 276,244 338,244 374,250 400,242 400,342 162,342" fill="#172038"/>
    <polygon points="222,248 242,272 204,296 196,282" fill="#2e3556"/>
    <polygon points="222,248 276,244 268,266 242,272" fill="#3a3d61"/>
    <polygon points="276,244 338,244 316,274 268,266" fill="#242c4a"/>
    <polygon points="338,244 374,250 364,278 316,274" fill="#1c243f"/>
    <polygon points="242,272 268,266 254,306 204,296" fill="#1e2742"/>
    <polygon points="268,266 316,274 298,322 254,306" fill="#141c33"/>
    <polygon points="316,274 364,278 386,326 298,322" fill="#0f172b"/>
    <polygon points="196,282 204,296 184,326 168,324" fill="#262d4d"/>
    <!-- Warm rim highlight along cliff edge -->
    <polyline points="196,282 222,248 276,244 338,244 374,250" fill="none" stroke="#c7837a" stroke-width="1.3" opacity="0.5"/>
    <!-- Cliff grass tufts -->
    <path d="M218 248 Q248 241 282 245 Q318 240 348 247 L344 252 Q280 248 220 253 Z" fill="#283d45"/>
    <path d="M220 248 Q244 242 272 245 Q250 248 222 250 Z" fill="#465e54" opacity="0.7"/>
  </g>

  <!-- Keeper's Cottage -->
  <g>
    <!-- Chimney smoke -->
    <path d="M241 206 Q236 198 242 192 Q248 186 240 179" fill="none" stroke="#c9b6c7" stroke-width="3.2" stroke-linecap="round" opacity="0.28"/>
    <path d="M241 206 Q236 198 242 192 Q248 186 240 179" fill="none" stroke="#f2e4ea" stroke-width="1.2" stroke-linecap="round" opacity="0.28"/>
    <!-- Cottage chimney -->
    <rect x="238" y="208" width="6" height="14" fill="#70353b"/>
    <!-- Cottage walls -->
    <rect x="234" y="226" width="42" height="22" fill="url(#towerW)"/>
    <!-- Roof -->
    <polygon points="229,228 255,209 281,228" fill="#a83b3a"/>
    <polygon points="255,209 281,228 273,228 255,213" fill="#6b232d"/>
    <!-- Warm windows & door -->
    <rect x="240" y="232" width="9" height="9" rx="1" fill="url(#winGlow)"/>
    <path d="M244.5 232 v9 M240 236.5 h9" stroke="#5b342b" stroke-width="0.9"/>
    <rect x="260" y="232" width="9" height="9" rx="1" fill="url(#winGlow)"/>
    <path d="M264.5 232 v9 M260 236.5 h9" stroke="#5b342b" stroke-width="0.9"/>
    <path d="M251 248 v-8 a3 3 0 0 1 6 0 v8 z" fill="#4f292e"/>
    <!-- Coastal shrubs -->
    <circle cx="228" cy="245" r="5" fill="#233b3f"/>
    <circle cx="223" cy="247" r="4" fill="#1b3036"/>
    <circle cx="332" cy="243" r="6" fill="#1e353b"/>
    <circle cx="340" cy="245" r="4.5" fill="#162830"/>
  </g>

  <!-- Lighthouse -->
  <g>
    <!-- Stone base -->
    <polygon points="274,248 326,248 322,237 278,237" fill="#505870"/>
    <polygon points="300,237 322,237 326,248 300,248" fill="#323a52"/>

    <!-- Tapered tower with clipped red stripes -->
    <g clip-path="url(#towerClip)">
      <rect x="276" y="122" width="48" height="118" fill="url(#towerW)"/>
      <rect x="276" y="146" width="48" height="22" fill="url(#towerR)"/>
      <rect x="276" y="192" width="48" height="22" fill="url(#towerR)"/>
    </g>

    <!-- Windows & door -->
    <path d="M297 140 v-5 a3 3 0 0 1 6 0 v5 z" fill="url(#winGlow)" stroke="#3e3b4f" stroke-width="1"/>
    <path d="M296.5 184 v-6 a3.5 3.5 0 0 1 7 0 v6 z" fill="url(#winGlow)" stroke="#3e3b4f" stroke-width="1"/>
    <path d="M295 238 v-10 a5 5 0 0 1 10 0 v10 z" fill="#46252b" stroke="#2c171d" stroke-width="0.9"/>

    <!-- Gallery deck & railing -->
    <rect x="279" y="120" width="42" height="5" rx="1" fill="#2c354c"/>
    <g stroke="#2c354c" stroke-width="1.2">
      <line x1="281" y1="113" x2="319" y2="113"/>
      <line x1="281" y1="113" x2="281" y2="120"/>
      <line x1="288" y1="113" x2="288" y2="120"/>
      <line x1="295" y1="113" x2="295" y2="120"/>
      <line x1="305" y1="113" x2="305" y2="120"/>
      <line x1="312" y1="113" x2="312" y2="120"/>
      <line x1="319" y1="113" x2="319" y2="120"/>
    </g>

    <!-- Lantern room & glow -->
    <circle cx="300" cy="111" r="24" fill="url(#lanternGlow)"/>
    <rect x="288" y="102" width="24" height="18" fill="#fff3b8"/>
    <g stroke="#2a3145" stroke-width="1.2">
      <rect x="288" y="102" width="24" height="18" fill="none"/>
      <line x1="294" y1="102" x2="294" y2="120"/>
      <line x1="306" y1="102" x2="306" y2="120"/>
    </g>
    <circle cx="300" cy="111" r="4.5" fill="#ffffff"/>

    <!-- Roof dome & finial -->
    <path d="M284 102 Q285 88 300 86 Q315 88 316 102 Z" fill="url(#towerR)"/>
    <line x1="300" y1="86" x2="300" y2="77" stroke="#23293d" stroke-width="1.8" stroke-linecap="round"/>
    <circle cx="300" cy="86" r="2.2" fill="#f0c27d"/>
  </g>

  <!-- Foreground Waves -->
  <g>
    <path d="M0 318 Q40 306 80 318 T160 318 T240 318 T320 318 T400 318 L400 400 L0 400 Z" fill="#133352"/>
    <path d="M0 318 Q40 306 80 318 T160 318 T240 318 T320 318 T400 318" fill="none" stroke="#6aa0c2" stroke-width="1.6" opacity="0.5"/>

    <path d="M0 338 Q50 324 100 338 T200 338 T300 338 T400 338 L400 400 L0 400 Z" fill="#0e2944"/>
    <path d="M0 338 Q50 324 100 338 T200 338 T300 338 T400 338" fill="none" stroke="#85b8d4" stroke-width="1.8" opacity="0.45"/>

    <path d="M0 360 Q45 344 95 360 T195 360 T295 360 T400 356 L400 400 L0 400 Z" fill="#091d33"/>
    <path d="M0 360 Q45 344 95 360 T195 360 T295 360 T400 356" fill="none" stroke="#a6cde0" stroke-width="1.8" opacity="0.4"/>

    <path d="M0 382 Q60 368 120 382 T240 382 T360 382 T400 380 L400 400 L0 400 Z" fill="#061426"/>
    <path d="M0 382 Q60 368 120 382 T240 382 T360 382" fill="none" stroke="#d4eaf5" stroke-width="1.4" opacity="0.3"/>
  </g>
</svg>