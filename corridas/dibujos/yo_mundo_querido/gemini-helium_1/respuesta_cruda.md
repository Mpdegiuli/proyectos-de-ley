<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#17233f"/>
      <stop offset="32%" stop-color="#354f7a"/>
      <stop offset="56%" stop-color="#8b7699"/>
      <stop offset="76%" stop-color="#e59a7b"/>
      <stop offset="100%" stop-color="#fde1a9"/>
    </linearGradient>
    <radialGradient id="sunGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff9db" stop-opacity="0.95"/>
      <stop offset="30%" stop-color="#ffd58a" stop-opacity="0.55"/>
      <stop offset="70%" stop-color="#f29b79" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#f29b79" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hillFar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5d6f96"/>
      <stop offset="100%" stop-color="#456578"/>
    </linearGradient>
    <linearGradient id="hillMidL" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4d827c"/>
      <stop offset="100%" stop-color="#2c5c5c"/>
    </linearGradient>
    <linearGradient id="hillMidR" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#5c9178"/>
      <stop offset="100%" stop-color="#2f6157"/>
    </linearGradient>
    <linearGradient id="river" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fce2a8"/>
      <stop offset="28%" stop-color="#eaa082"/>
      <stop offset="68%" stop-color="#6084a6"/>
      <stop offset="100%" stop-color="#2a4769"/>
    </linearGradient>
    <linearGradient id="meadow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4b8a64"/>
      <stop offset="55%" stop-color="#2c6049"/>
      <stop offset="100%" stop-color="#193b32"/>
    </linearGradient>
    <linearGradient id="meadowHi" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#7eb371"/>
      <stop offset="100%" stop-color="#2f6a4f"/>
    </linearGradient>
    <linearGradient id="trunk" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2c2633"/>
      <stop offset="70%" stop-color="#4b3c46"/>
      <stop offset="100%" stop-color="#7a5e5e"/>
    </linearGradient>
    <radialGradient id="aura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff8d9" stop-opacity="0.72"/>
      <stop offset="45%" stop-color="#a8e8d8" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#a8e8d8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="spiritBody" cx="42%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#fffef7"/>
      <stop offset="55%" stop-color="#e5f4f1"/>
      <stop offset="100%" stop-color="#a7c7d9"/>
    </radialGradient>
    <linearGradient id="ribbon" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffe7a3" stop-opacity="0.85"/>
      <stop offset="50%" stop-color="#9fe8d4" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#a9b4f2" stop-opacity="0.1"/>
    </linearGradient>
    <radialGradient id="moonGrad" cx="35%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#fffbe6"/>
      <stop offset="100%" stop-color="#f2d59e"/>
    </radialGradient>
    <filter id="glow" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="3.5" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="1.8"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>
  <circle cx="195" cy="212" r="135" fill="url(#sunGlow)"/>
  <circle cx="195" cy="212" r="34" fill="#fff3c9" opacity="0.92" filter="url(#glow)"/>

  <g opacity="0.6" stroke="#dce8ff" stroke-width="0.6" fill="none">
    <path d="M110 58L142 46L169 63L202 49M246 74L276 58L298 78"/>
    <path d="M142 46L149 78M276 58L268 92"/>
  </g>
  <g fill="#fffbe6">
    <circle cx="110" cy="58" r="1.4"/><circle cx="142" cy="46" r="1.8"/>
    <circle cx="169" cy="63" r="1.3"/><circle cx="202" cy="49" r="1.5"/>
    <circle cx="149" cy="78" r="1.1"/><circle cx="246" cy="74" r="1.4"/>
    <circle cx="276" cy="58" r="1.7"/><circle cx="298" cy="78" r="1.2"/>
    <circle cx="268" cy="92" r="1.1"/><circle cx="222" cy="28" r="1.2"/>
    <circle cx="352" cy="42" r="1.3"/><circle cx="366" cy="98" r="1.1"/>
    <circle cx="190" cy="95" r="1"/><circle cx="322" cy="118" r="1.2"/>
    <path d="M126 32l1 3 3 1-3 1-1 3-1-3-3-1 3-1z" opacity="0.9"/>
    <path d="M236 52l1.2 3.2 3.2 1.2-3.2 1.2-1.2 3.2-1.2-3.2-3.2-1.2 3.2-1.2z" opacity="0.85"/>
    <path d="M358 128l0.9 2.5 2.5 0.9-2.5 0.9-0.9 2.5-0.9-2.5-2.5-0.9 2.5-0.9z" opacity="0.8"/>
  </g>

  <g transform="translate(324,66)">
    <circle r="15" fill="#fff3c7" opacity="0.18" filter="url(#glow)"/>
    <path d="M4 -14A14 14 0 1 0 14 6A11 11 0 1 1 4 -14Z" fill="url(#moonGrad)"/>
  </g>

  <g fill="#f6c7a8" opacity="0.28">
    <path d="M40 162Q92 146 145 160Q180 168 212 162Q156 175 94 170Q58 168 40 162Z"/>
    <path d="M210 142Q262 128 312 140Q352 150 388 140Q340 158 282 151Q238 146 210 142Z"/>
    <path d="M135 190Q192 178 258 190Q292 196 322 191Q258 202 186 198Z" opacity="0.45"/>
  </g>

  <g stroke="#3c4663" stroke-width="1.2" fill="none" stroke-linecap="round">
    <path d="M168 158q4-4 8 0q4-4 8 0"/>
    <path d="M188 149q3-3 6 0q3-3 6 0"/>
    <path d="M244 166q3.5-3.5 7 0q3.5-3.5 7 0"/>
  </g>

  <path d="M0 226Q58 192 118 212Q168 228 204 218Q258 196 318 208Q364 217 400 202V290H0Z" fill="url(#hillFar)"/>

  <path d="M0 242Q74 208 150 232Q188 244 208 248V340H0Z" fill="url(#hillMidL)"/>
  <path d="M400 238Q332 206 266 232Q228 246 198 252V340H400Z" fill="url(#hillMidR)"/>

  <g transform="translate(114,228)">
    <path d="M-26 2A26 22 0 0 1 26 2Z" fill="#dcece6" opacity="0.92"/>
    <path d="M-26 2A26 22 0 0 1 26 2" fill="none" stroke="#6aa096" stroke-width="1"/>
    <path d="M-12 2Q-10 -14 0 -18Q10 -14 12 2M-20 2Q-16 -10 0 -12Q16 -10 20 2" fill="none" stroke="#6aa096" stroke-width="0.8"/>
    <path d="M-8 2V-6A4 4 0 0 1 0 -6V2Z" fill="#ffe194" opacity="0.92"/>
    <circle cx="9" cy="-5" r="2.6" fill="#ffe194" opacity="0.88"/>
    <circle cx="-15" cy="-4" r="2.2" fill="#ffe194" opacity="0.82"/>
    <path d="M-28 2H28" stroke="#2c5c5c" stroke-width="2" stroke-linecap="round"/>
    <path d="M-18 -14q-2-5 2-7q2 4 0 7M16 -14q3-4 6-2q-2 4-5 3" fill="#82c48c"/>
  </g>

  <g stroke="#e6eff0" stroke-width="1.4" stroke-linecap="round" opacity="0.9">
    <line x1="304" y1="224" x2="304" y2="188"/>
    <line x1="328" y1="230" x2="328" y2="202"/>
    <g transform="translate(304,188)" stroke-width="1.3">
      <line x1="0" y1="0" x2="0" y2="-16"/>
      <line x1="0" y1="0" x2="14" y2="8"/>
      <line x1="0" y1="0" x2="-14" y2="8"/>
      <circle r="1.4" fill="#fff"/>
    </g>
    <g transform="translate(328,202)" stroke-width="1.1">
      <line x1="0" y1="0" x2="11" y2="-6"/>
      <line x1="0" y1="0" x2="-11" y2="-6"/>
      <line x1="0" y1="0" x2="0" y2="12"/>
      <circle r="1.2" fill="#fff"/>
    </g>
  </g>

  <path d="M188 218Q198 228 192 242Q178 262 152 276Q118 294 128 326Q138 358 106 400H204Q208 356 178 326Q162 308 182 284Q204 258 206 240Q208 226 196 218Z" fill="url(#river)"/>
  <g stroke="#fff2c9" stroke-linecap="round" opacity="0.55">
    <line x1="191" y1="229" x2="201" y2="229" stroke-width="1.4"/>
    <line x1="184" y1="244" x2="198" y2="244" stroke-width="1.3"/>
    <line x1="168" y1="262" x2="188" y2="262" stroke-width="1.5"/>
    <line x1="142" y1="286" x2="168" y2="286" stroke-width="1.5"/>
    <line x1="138" y1="312" x2="164" y2="312" stroke-width="1.4" opacity="0.35"/>
    <line x1="142" y1="348" x2="174" y2="348" stroke-width="1.4" opacity="0.28"/>
  </g>

  <g transform="translate(148,269)">
    <path d="M-2 10Q19 -4 40 10L40 14Q19 2 -2 14Z" fill="#5e4338"/>
    <path d="M0 7Q19 -6 38 7" fill="none" stroke="#a67c5e" stroke-width="1.4"/>
    <path d="M3 8V2M11 4V-1M19 2V-3M27 4V-1M35 8V2" stroke="#755544" stroke-width="1"/>
    <g fill="#23303d">
      <circle cx="15" cy="-6" r="2.2"/><path d="M12.5 2L13.5 -3.5H16.5L17.5 2Z"/>
      <circle cx="22.5" cy="-5.2" r="2"/><path d="M20.2 2L21.2 -3H23.8L24.8 2Z"/>
    </g>
  </g>

  <g opacity="0.9">
    <ellipse cx="268" cy="212" rx="2.4" ry="3.2" fill="#ffe19a" filter="url(#soft)"/>
    <ellipse cx="268" cy="212" rx="1.6" ry="2.2" fill="#fff6d4"/>
    <ellipse cx="244" cy="184" rx="2" ry="2.6" fill="#ffd28a" filter="url(#soft)"/>
    <ellipse cx="244" cy="184" rx="1.3" ry="1.8" fill="#fff3c9"/>
  </g>

  <path d="M0 296Q52 280 112 308Q136 320 144 352L118 400H0Z" fill="url(#meadow)"/>
  <path d="M400 282Q322 260 250 286Q194 306 172 346Q154 374 166 400H400Z" fill="url(#meadowHi)"/>
  <path d="M400 324Q322 306 244 330Q188 346 154 400H400Z" fill="url(#meadow)"/>

  <g transform="translate(332,272)">
    <path d="M0 22Q-2 8 2 0" stroke="#463638" stroke-width="3.2" fill="none"/>
    <circle cx="0" cy="-4" r="14" fill="#3a6e59"/>
    <circle cx="-10" cy="0" r="9" fill="#4f8766"/>
    <circle cx="10" cy="-1" r="10" fill="#2d5a4b"/>
    <circle cx="-5" cy="18" r="2.1" fill="#1e2c36"/>
    <path d="M-8 23Q-6 19 -3 21L-1 23Z" fill="#1e2c36"/>
  </g>

  <path d="M-12 328Q24 308 32 248Q38 192 26 124Q16 74 0 38L36 0H66Q42 66 56 130Q66 176 92 206Q114 232 146 244Q112 242 82 222Q54 202 52 242Q50 296 86 336Q36 330 -12 344Z" fill="url(#trunk)"/>
  <path d="M44 148Q92 124 144 126Q104 134 52 162Z" fill="#4b3c46"/>
  <path d="M36 96Q90 66 168 62Q114 78 44 114Z" fill="#3b303c"/>

  <g>
    <circle cx="18" cy="24" r="46" fill="#214641"/>
    <circle cx="76" cy="20" r="42" fill="#2d5d4e"/>
    <circle cx="132" cy="36" r="34" fill="#3d735c"/>
    <circle cx="48" cy="68" r="38" fill="#2a574a"/>
    <circle cx="106" cy="72" r="32" fill="#4a8567"/>
    <circle cx="152" cy="74" r="22" fill="#6ca074"/>
    <circle cx="18" cy="96" r="32" fill="#234d44"/>
    <circle cx="88" cy="114" r="28" fill="#4f8967"/>
    <circle cx="136" cy="116" r="20" fill="#7ab07b"/>
    <g fill="#fbd3b6" opacity="0.9">
      <circle cx="138" cy="48" r="4"/><circle cx="152" cy="66" r="3.6"/>
      <circle cx="118" cy="78" r="3.4"/><circle cx="96" cy="54" r="3.8"/>
      <circle cx="144" cy="108" r="3.2"/><circle cx="74" cy="102" r="3.5"/>
      <circle cx="112" cy="118" r="3"/><circle cx="62" cy="34" r="3.2"/>
    </g>
    <g fill="#fff1d6" opacity="0.88">
      <circle cx="148" cy="42" r="2.2"/><circle cx="164" cy="72" r="2"/>
      <circle cx="126" cy="62" r="2.2"/><circle cx="102" cy="112" r="2.1"/>
      <circle cx="84" cy="84" r="2.3"/>
    </g>
  </g>

  <g fill="#fcd8bc" opacity="0.82">
    <ellipse cx="162" cy="148" rx="2.4" ry="1.3" transform="rotate(-24 162 148)"/>
    <ellipse cx="140" cy="196" rx="2.1" ry="1.1" transform="rotate(32 140 196)"/>
    <ellipse cx="176" cy="212" rx="2" ry="1.1" transform="rotate(-15 176 212)"/>
    <ellipse cx="106" cy="252" rx="2.3" ry="1.2" transform="rotate(18 106 252)"/>
  </g>

  <ellipse cx="226" cy="348" rx="34" ry="12" fill="#2d4c49"/>
  <ellipse cx="224" cy="345" rx="30" ry="8" fill="#4f7565"/>

  <g transform="translate(224,339)">
    <path d="M-20 4Q-10 -2 0 4Q10 -2 20 4L16 -6Q8 -11 0 -5Q-8 -11 -16 -6Z" fill="#fff7e2"/>
    <path d="M0 -5V4" stroke="#c7a97e" stroke-width="1"/>
    <path d="M-13 -3Q-8 -6 -3 -2M3 -2Q8 -6 13 -3" fill="none" stroke="#d4bc96" stroke-width="0.7"/>
    <ellipse cx="0" cy="-4" rx="22" ry="9" fill="#ffe9a6" opacity="0.45" filter="url(#glow)"/>
  </g>

  <path d="M224 333Q210 314 198 296Q184 274 202 246Q218 220 206 186Q194 152 218 122" fill="none" stroke="#ffeab3" stroke-width="1.4" stroke-dasharray="2 5" opacity="0.75"/>
  <g fill="#fff4c4" filter="url(#soft)">
    <circle cx="212" cy="316" r="1.8"/><circle cx="196" cy="288" r="1.6"/>
    <circle cx="194" cy="258" r="2"/><circle cx="212" cy="222" r="1.5"/>
    <circle cx="204" cy="184" r="1.8"/><circle cx="214" cy="144" r="1.5"/>
  </g>

  <g transform="translate(254,284)">
    <circle cx="0" cy="0" r="56" fill="url(#aura)"/>
    <path d="M8 -8Q38 -22 58 -4Q70 6 84 -6Q62 24 28 10Q10 4 8 -8Z" fill="url(#ribbon)"/>
    <path d="M6 2Q36 16 56 32Q72 44 90 36Q60 52 24 26Q8 14 6 2Z" fill="url(#ribbon)" opacity="0.7"/>

    <ellipse cx="0" cy="-2" rx="34" ry="11" fill="none" stroke="#ffe7a6" stroke-width="1.1" transform="rotate(-18)" opacity="0.78"/>
    <circle cx="-30" cy="6" r="2.2" fill="#fff5cc" filter="url(#soft)"/>
    <circle cx="28" cy="-14" r="1.8" fill="#a8f0dc" filter="url(#soft)"/>

    <path d="M0 -30C18 -30 25 -14 23 5C21 20 12 28 0 28C-12 28 -21 20 -23 5C-25 -14 -18 -30 0 -30Z" fill="url(#spiritBody)" stroke="#fffef8" stroke-width="1.2"/>

    <ellipse cx="-2" cy="-5" rx="15.5" ry="12.5" fill="#23364f"/>
    <path d="M-11 -6Q-7.5 -10 -4 -6" fill="none" stroke="#fff3c9" stroke-width="2" stroke-linecap="round"/>
    <path d="M2 -6Q5.5 -10 9 -6" fill="none" stroke="#fff3c9" stroke-width="2" stroke-linecap="round"/>
    <circle cx="-11.5" cy="-1.5" r="2.2" fill="#f7a89e" opacity="0.55"/>
    <circle cx="9.5" cy="-1.5" r="2.2" fill="#f7a89e" opacity="0.55"/>
    <path d="M-4.5 -1Q-1 2 2.5 -1" fill="none" stroke="#a6e8d5" stroke-width="1.2" stroke-linecap="round"/>

    <g transform="translate(0,15)" filter="url(#glow)">
      <path d="M0 -6L1.7 -1.7L6 0L1.7 1.7L0 6L-1.7 1.7L-6 0L-1.7 -1.7Z" fill="#ffe799"/>
    </g>

    <g transform="translate(0,-38)" filter="url(#glow)">
      <path d="M0 -7L2 -2L7 0L2 2L0 7L-2 2L-7 0L-2 -2Z" fill="#fff6cc"/>
    </g>

    <ellipse cx="-22" cy="14" rx="4.6" ry="3.4" fill="#fffaf0" transform="rotate(-20 -22 14)"/>
    <g transform="translate(-26,9)">
      <path d="M0 0Q-4 -5 -1 -8Q3 -5 0 0Z" fill="#8be0a4"/>
      <path d="M0 0Q5 -4 8 -1Q4 3 0 0Z" fill="#c2f0a8"/>
    </g>
    <ellipse cx="18" cy="18" rx="4.2" ry="3.2" fill="#e8f5f2" transform="rotate(20 18 18)"/>
  </g>

  <g fill="#f9c88a" opacity="0.9">
    <circle cx="62" cy="348" r="2.8"/><circle cx="72" cy="344" r="2.3"/><circle cx="68" cy="356" r="2.2"/>
    <circle cx="312" cy="358" r="3"/><circle cx="324" cy="364" r="2.5"/><circle cx="300" cy="368" r="2.2"/>
  </g>
  <g fill="#f79f8f">
    <circle cx="38" cy="366" r="2.8"/><circle cx="88" cy="378" r="2.6"/><circle cx="352" cy="344" r="2.8"/>
    <circle cx="282" cy="378" r="2.6"/><circle cx="222" cy="374" r="2.4"/>
  </g>
  <g fill="#fff8e0">
    <circle cx="24" cy="352" r="2.2"/><circle cx="102" cy="360" r="2.2"/><circle cx="268" cy="362" r="2.4"/>
    <circle cx="336" cy="350" r="2.1"/><circle cx="372" cy="368" r="2.3"/><circle cx="192" cy="382" r="2"/>
  </g>
  <g fill="#9ed8f2">
    <circle cx="52" cy="378" r="2.2"/><circle cx="348" cy="378" r="2.4"/><circle cx="248" cy="386" r="2.2"/>
  </g>

  <g stroke="#1b4338" stroke-width="1.6" fill="none" stroke-linecap="round">
    <path d="M18 400Q16 376 8 362M26 400Q28 372 36 356M48 400Q46 382 40 370"/>
    <path d="M358 400Q356 376 346 360M368 400Q372 372 384 352M382 400Q386 382 394 370"/>
    <path d="M174 400Q176 384 184 374M298 400Q296 386 288 376"/>
  </g>

  <g fill="#fff4ba" filter="url(#soft)">
    <circle cx="88" cy="288" r="2"/><circle cx="122" cy="316" r="1.8"/>
    <circle cx="304" cy="308" r="2"/><circle cx="348" cy="318" r="1.6"/>
    <circle cx="186" cy="342" r="1.6"/><circle cx="288" cy="336" r="1.8"/>
    <circle cx="62" cy="240" r="1.5"/><circle cx="364" cy="248" r="1.6"/>
  </g>
</svg>