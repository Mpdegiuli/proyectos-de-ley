<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="bg" cx="50%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#f9eed7"/>
      <stop offset="100%" stop-color="#adc8e6"/>
    </radialGradient>
    <linearGradient id="sun" x1="50%" y1="60%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#fffad6"/>
      <stop offset="100%" stop-color="#ffd445"/>
    </linearGradient>
    <radialGradient id="flower" cx="50%" cy="50%" r="60%">
      <stop offset="0%" stop-color="#fff"/>
      <stop offset="100%" stop-color="#fa73a6"/>
    </radialGradient>
    <radialGradient id="flower2" cx="50%" cy="50%" r="80%">
      <stop offset="0%" stop-color="#fff"/>
      <stop offset="100%" stop-color="#69c7c4"/>
    </radialGradient>
    <radialGradient id="fld" cx="50%" cy="50%" r="90%">
      <stop offset="0%" stop-color="#fff"/>
      <stop offset="100%" stop-color="#fef098"/>
    </radialGradient>
    <linearGradient id="stem" x1="50%" y1="0%" x2="50%" y2="100%">
      <stop offset="0%" stop-color="#79a82d"/>
      <stop offset="100%" stop-color="#4a7116"/>
    </linearGradient>
    <radialGradient id="leaf" cx="50%" cy="60%" r="60%">
      <stop offset="0%" stop-color="#c4e59a"/>
      <stop offset="100%" stop-color="#5eaa3e"/>
    </radialGradient>
  </defs>
  <!-- BG -->
  <rect width="400" height="400" fill="url(#bg)"/>
  <!-- Sun -->
  <circle cx="350" cy="60" r="38" fill="url(#sun)" opacity=".93"/>
  <!-- Sun rays -->
  <g opacity=".24">
    <rect x="345" y="10" width="9" height="38" rx="4" fill="#ffd445" />
    <rect x="390" y="55" width="9" height="36" rx="4" fill="#ffd445" transform="rotate(45 395 73)"/>
    <rect x="344" y="110" width="9" height="38" rx="4" fill="#ffd445" />
    <rect x="292" y="55" width="9" height="36" rx="4" fill="#ffd445" transform="rotate(-45 302 73)"/>
  </g>
  <!-- Meadow -->
  <ellipse cx="200" cy="380" rx="180" ry="45" fill="#add675"/>
  <ellipse cx="320" cy="388" rx="60" ry="13" fill="#8ba242" opacity=".33"/>
  <ellipse cx="85" cy="396" rx="40" ry="9" fill="#8ba242" opacity=".33"/>
  <!-- Stems -->
  <rect x="190" y="260" width="9" height="85" rx="4.5" fill="url(#stem)"/>
  <rect x="110" y="308" width="6" height="58" rx="3" fill="url(#stem)" transform="rotate(-14 113 337)"/>
  <rect x="274" y="305" width="6" height="69" rx="3" fill="url(#stem)" transform="rotate(17 277 339)"/>
  <!-- Leaves -->
  <ellipse cx="210" cy="318" rx="16" ry="7" fill="url(#leaf)" transform="rotate(-30 210 318)"/>
  <ellipse cx="186" cy="299" rx="13" ry="6" fill="url(#leaf)" transform="rotate(13 186 299)"/>
  <ellipse cx="99" cy="345" rx="12" ry="5" fill="url(#leaf)" transform="rotate(-17 99 345)"/>
  <ellipse cx="280" cy="332" rx="14" ry="5.5" fill="url(#leaf)" transform="rotate(30 280 332)"/>
  <!-- Main flower -->
  <g>
    <!-- Petals -->
    <ellipse cx="195" cy="260" rx="24" ry="10" fill="url(#flower)" transform="rotate(12 195 260)"/>
    <ellipse cx="205" cy="260" rx="24" ry="10" fill="url(#flower)" transform="rotate(-12 205 260)"/>
    <ellipse cx="200" cy="239" rx="26" ry="12" fill="url(#flower)" transform="rotate(0 200 239)"/>
    <ellipse cx="200" cy="276" rx="26" ry="12" fill="url(#flower)" transform="rotate(0 200 276)"/>
    <ellipse cx="180" cy="250" rx="14" ry="8" fill="url(#flower)" transform="rotate(35 180 250)"/>
    <ellipse cx="220" cy="250" rx="14" ry="8" fill="url(#flower)" transform="rotate(-35 220 250)"/>
    <!-- Center -->
    <circle cx="200" cy="260" r="13.5" fill="url(#fld)" stroke="#e7bb30" stroke-width="2.5"/>
  </g>
  <!-- Left blue flower -->
  <g>
    <ellipse cx="113" cy="308" rx="12" ry="7" fill="url(#flower2)" transform="rotate(8 113 308)"/>
    <ellipse cx="122" cy="320" rx="8" ry="4.5" fill="url(#flower2)" transform="rotate(-25 122 320)"/>
    <ellipse cx="112" cy="324" rx="8.5" ry="4.5" fill="url(#flower2)" transform="rotate(-3 112 324)"/>
    <ellipse cx="102" cy="316" rx="7.5" ry="4" fill="url(#flower2)" transform="rotate(20 102 316)"/>
    <circle cx="113" cy="318" r="3.3" fill="#ffeaaa" stroke="#82bfb9" stroke-width="1"/>
  </g>
  <!-- Right blue flower -->
  <g>
    <ellipse cx="276" cy="307" rx="12" ry="7" fill="url(#flower2)" transform="rotate(-9 276 307)"/>
    <ellipse cx="269" cy="320" rx="8" ry="4.5" fill="url(#flower2)" transform="rotate(19 269 320)"/>
    <ellipse cx="279" cy="323" rx="8.5" ry="4.5" fill="url(#flower2)" transform="rotate(5 279 323)"/>
    <ellipse cx="288" cy="315" rx="7.5" ry="4" fill="url(#flower2)" transform="rotate(-15 288 315)"/>
    <circle cx="276" cy="318" r="3.3" fill="#ffeaaa" stroke="#82bfb9" stroke-width="1"/>
  </g>
  <!-- Clouds -->
  <g opacity=".8">
    <ellipse cx="96" cy="77" rx="45" ry="13" fill="#fafaff"/>
    <ellipse cx="71" cy="70" rx="19" ry="12" fill="#fafaff"/>
    <ellipse cx="123" cy="84" rx="18" ry="8" fill="#fafaff"/>
    <ellipse cx="332" cy="102" rx="24" ry="8" fill="#fafaff"/>
    <ellipse cx="356" cy="110" rx="14" ry="5" fill="#fafaff"/>
    <ellipse cx="257" cy="50" rx="22" ry="8" fill="#fafaff"/>
    <ellipse cx="246" cy="55" rx="14" ry="5.5" fill="#fafaff"/>
  </g>
  <!-- Ladybug -->
  <g>
    <ellipse cx="186" cy="389" rx="10" ry="7" fill="#e85454" stroke="#461d1a" stroke-width="2"/>
    <ellipse cx="188" cy="393" rx="4" ry="4" fill="#431b1c"/>
    <ellipse cx="189" cy="387" rx="1.2" ry="1.2" fill="#431b1c"/>
    <ellipse cx="182" cy="391" rx="1.2" ry="1.2" fill="#431b1c"/>
    <ellipse cx="194" cy="391" rx="1.2" ry="1.2" fill="#431b1c"/>
    <path d="M187 382 Q186 380 188 379" stroke="#431b1c" stroke-width="1.5" fill="none"/>
    <line x1="188" y1="382" x2="182" y2="396" stroke="#2c0000" stroke-width=".95"/>
  </g>
</svg>