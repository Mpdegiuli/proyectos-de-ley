```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="sky" cx="50%" cy="30%" r="85%">
      <stop offset="0%" stop-color="#2c3e73"/>
      <stop offset="55%" stop-color="#17224a"/>
      <stop offset="100%" stop-color="#070c22"/>
    </radialGradient>
    <radialGradient id="water" cx="50%" cy="0%" r="100%">
      <stop offset="0%" stop-color="#1d3d63"/>
      <stop offset="100%" stop-color="#061127"/>
    </radialGradient>
    <radialGradient id="treeGlow" cx="50%" cy="45%" r="50%">
      <stop offset="0%" stop-color="#c6ffe0" stop-opacity="0.85"/>
      <stop offset="50%" stop-color="#4be09a" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#4be09a" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="meGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.95"/>
      <stop offset="45%" stop-color="#bfe9ff" stop-opacity="0.55"/>
      <stop offset="100%" stop-color="#5ab8ff" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>

  <g fill="#ffffff">
    <circle cx="40" cy="40" r="1.2" opacity="0.9"/>
    <circle cx="90" cy="70" r="0.8" opacity="0.7"/>
    <circle cx="140" cy="30" r="1" opacity="0.85"/>
    <circle cx="200" cy="55" r="0.9" opacity="0.6"/>
    <circle cx="265" cy="25" r="1.3" opacity="0.95"/>
    <circle cx="330" cy="55" r="0.8" opacity="0.7"/>
    <circle cx="372" cy="95" r="1" opacity="0.8"/>
    <circle cx="60" cy="110" r="0.7" opacity="0.5"/>
    <circle cx="180" cy="95" r="0.8" opacity="0.6"/>
    <circle cx="240" cy="130" r="0.9" opacity="0.55"/>
    <circle cx="25" cy="160" r="0.7" opacity="0.45"/>
  </g>

  <circle cx="310" cy="90" r="34" fill="#fff6d8" opacity="0.14"/>
  <circle cx="310" cy="90" r="22" fill="#fff6d8" opacity="0.95"/>

  <path d="M0 230 Q80 180 160 220 T400 215 L400 260 L0 260 Z" fill="#16234a"/>
  <path d="M0 250 Q120 205 220 240 T400 240 L400 285 L0 285 Z" fill="#0f1a38"/>

  <rect x="0" y="270" width="400" height="130" fill="url(#water)"/>

  <g opacity="0.35" fill="#fff6d8">
    <ellipse cx="310" cy="286" rx="14" ry="2"/>
    <ellipse cx="310" cy="297" rx="10" ry="1.6"/>
    <ellipse cx="310" cy="308" rx="7" ry="1.2"/>
    <ellipse cx="310" cy="318" rx="4" ry="1"/>
  </g>

  <circle cx="95" cy="210" r="80" fill="url(#treeGlow)"/>
  <path d="M92 268 Q88 238 90 218 Q86 202 92 187 L100 187 Q104 202 100 218 Q103 243 102 268 Z" fill="#2b1a12"/>
  <g stroke="#2b1a12" stroke-width="2.5" stroke-linecap="round" fill="none">
    <path d="M94 205 Q78 195 70 182"/>
    <path d="M97 198 Q110 186 118 172"/>
    <path d="M92 188 Q80 178 74 165"/>
  </g>

  <g fill="#c6ffe0">
    <circle cx="66" cy="168" r="3" opacity="0.9"/>
    <circle cx="78" cy="152" r="3.5" opacity="0.85"/>
    <circle cx="94" cy="145" r="3" opacity="0.9"/>
    <circle cx="110" cy="155" r="3.5" opacity="0.85"/>
    <circle cx="122" cy="166" r="3" opacity="0.9"/>
    <circle cx="86" cy="168" r="2" opacity="0.7"/>
    <circle cx="104" cy="170" r="2" opacity="0.7"/>
    <circle cx="70" cy="182" r="2.2" opacity="0.75"/>
    <circle cx="118" cy="180" r="2.2" opacity="0.75"/>
  </g>

  <path d="M0 292 Q100 268 200 288 T400 288 L400 400 L0 400 Z" fill="#0a1428"/>

  <circle cx="205" cy="258" r="46" fill="url(#meGlow)"/>
  <g fill="#e8f7ff">
    <circle cx="205" cy="248" r="8"/>
    <path d="M205 256 Q189 262 189 284 L221 284 Q221 262 205 256 Z"/>
  </g>
  <g stroke="#e8f7ff" stroke-width="4" stroke-linecap="round" fill="none">
    <path d="M192 268 Q182 276 184 288"/>
    <path d="M218 268 Q228 276 226 288"/>
  </g>
  <circle cx="205" cy="255" r="15" fill="#bff0ff" opacity="0.35"/>

  <g transform="translate(205,232)">
    <path d="M-8 0 Q0 -5 8 0 Q0 5 -8 0 Z" fill="#fff2b0"/>
    <circle cx="0" cy="0" r="6" fill="#ffe9a8" opacity="0.35"/>
  </g>

  <g fill="#ffe9a8">
    <circle cx="150" cy="228" r="1.6" opacity="0.8"/>
    <circle cx="170" cy="200" r="1.2" opacity="0.6"/>
    <circle cx="240" cy="215" r="1.4" opacity="0.7"/>
    <circle cx="262" cy="245" r="1.8" opacity="0.75"/>
    <circle cx="130" cy="255" r="1.3" opacity="0.55"/>
    <circle cx="285" cy="220" r="1.1" opacity="0.5"/>
    <circle cx="120" cy="200" r="1.2" opacity="0.5"/>
    <circle cx="250" cy="185" r="1.3" opacity="0.6"/>
  </g>

  <g stroke="#3a6a9e" stroke-width="0.8" opacity="0.5" fill="none">
    <path d="M20 340 Q60 336 100 340"/>
    <path d="M140 356 Q180 352 220 356"/>
    <path d="M250 331 Q300 327 350 331"/>
    <path d="M60 376 Q110 372 160 376"/>
  </g>

  <g opacity="0.18" fill="#bfe9ff">
    <ellipse cx="205" cy="312" rx="16" ry="4"/>
    <ellipse cx="205" cy="324" rx="10" ry="2.5"/>
  </g>
</svg>
```