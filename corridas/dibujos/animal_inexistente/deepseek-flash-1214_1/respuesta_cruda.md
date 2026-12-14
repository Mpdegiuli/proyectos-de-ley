```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="40%" r="70%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="58%" stop-color="#eaf6f8"/>
      <stop offset="100%" stop-color="#cbe6ee"/>
    </radialGradient>
    <linearGradient id="bodyG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a2ead9"/>
      <stop offset="100%" stop-color="#3a9bb3"/>
    </linearGradient>
    <linearGradient id="headG" x1="0" y1="0" x2="0.15" y2="1">
      <stop offset="0%" stop-color="#bdf3e6"/>
      <stop offset="100%" stop-color="#5cb8c9"/>
    </linearGradient>
    <linearGradient id="legG" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fbc7b2"/>
      <stop offset="100%" stop-color="#e08e75"/>
    </linearGradient>
    <radialGradient id="eyeG" cx="38%" cy="32%" r="72%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#d5ecf1"/>
    </radialGradient>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="205" r="152" fill="#ffffff" opacity="0.5"/>

  <g fill="#ffd489" opacity="0.9">
    <path d="M0,-9 L2.5,-2.5 L9,0 L2.5,2.5 L0,9 L-2.5,2.5 L-9,0 L-2.5,-2.5 Z" transform="translate(56 66)"/>
    <path d="M0,-7 L2,-2 L7,0 L2,2 L0,7 L-2,2 L-7,0 L-2,-2 Z" transform="translate(348 104)"/>
    <path d="M0,-6 L1.7,-1.7 L6,0 L1.7,1.7 L0,6 L-1.7,1.7 L-6,0 L-1.7,-1.7 Z" transform="translate(64 320)"/>
    <path d="M0,-8 L2.2,-2.2 L8,0 L2.2,2.2 L0,8 L-2.2,2.2 L-8,0 L-2.2,-2.2 Z" transform="translate(336 288)"/>
  </g>

  <ellipse cx="200" cy="358" rx="122" ry="13" fill="#2a6b7a" opacity="0.13"/>

  <!-- alas -->
  <ellipse cx="112" cy="208" rx="44" ry="24" transform="rotate(-22 112 208)" fill="#c6ecf7" opacity="0.85" stroke="#7fc6dc" stroke-width="2"/>
  <ellipse cx="288" cy="208" rx="44" ry="24" transform="rotate(22 288 208)" fill="#c6ecf7" opacity="0.85" stroke="#7fc6dc" stroke-width="2"/>

  <!-- cola en espiral -->
  <path d="M268 292 C318 302 350 264 332 234 C318 212 292 220 298 244" fill="none" stroke="#2e8a9c" stroke-width="13" stroke-linecap="round"/>
  <circle cx="299" cy="245" r="13" fill="#fbc7b2" stroke="#cf7c64" stroke-width="2.5"/>

  <!-- patas traseras -->
  <rect x="140" y="292" width="24" height="58" rx="12" fill="url(#legG)" stroke="#cf7c64" stroke-width="2"/>
  <ellipse cx="152" cy="350" rx="17" ry="9" fill="#fbc7b2" stroke="#cf7c64" stroke-width="2"/>
  <rect x="236" y="292" width="24" height="58" rx="12" fill="url(#legG)" stroke="#cf7c64" stroke-width="2"/>
  <ellipse cx="248" cy="350" rx="17" ry="9" fill="#fbc7b2" stroke="#cf7c64" stroke-width="2"/>

  <!-- cuerpo -->
  <ellipse cx="200" cy="255" rx="80" ry="70" fill="url(#bodyG)" stroke="#2b7f92" stroke-width="3"/>
  <ellipse cx="200" cy="272" rx="48" ry="38" fill="#eefaf6" opacity="0.55"/>
  <ellipse cx="168" cy="226" rx="20" ry="12" transform="rotate(-28 168 226)" fill="#ffffff" opacity="0.4"/>
  <g fill="#d3f6ec" opacity="0.55">
    <circle cx="150" cy="236" r="9"/>
    <circle cx="252" cy="238" r="8"/>
    <circle cx="144" cy="272" r="6"/>
    <circle cx="256" cy="278" r="7"/>
  </g>

  <!-- patas delanteras -->
  <rect x="174" y="292" width="24" height="58" rx="12" fill="url(#legG)" stroke="#cf7c64" stroke-width="2"/>
  <ellipse cx="186" cy="350" rx="17" ry="9" fill="#fbc7b2" stroke="#cf7c64" stroke-width="2"/>
  <rect x="202" y="292" width="24" height="58" rx="12" fill="url(#legG)" stroke="#cf7c64" stroke-width="2"/>
  <ellipse cx="214" cy="350" rx="17" ry="9" fill="#fbc7b2" stroke="#cf7c64" stroke-width="2"/>

  <!-- antenas -->
  <g fill="none" stroke="#e08e75" stroke-width="6" stroke-linecap="round">
    <path d="M187 102 C181 72 173 58 166 54"/>
    <path d="M215 102 C221 72 229 58 236 54"/>
  </g>
  <circle cx="165" cy="52" r="9" fill="#fbc7b2" stroke="#cf7c64" stroke-width="2"/>
  <circle cx="237" cy="52" r="9" fill="#fbc7b2" stroke="#cf7c64" stroke-width="2"/>

  <!-- orejas -->
  <path d="M162 128 C144 110 126 96 118 84 C138 88 162 100 178 116 Z" fill="#4fb0c2" stroke="#2b7f92" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M238 128 C256 110 274 96 282 84 C262 88 238 100 222 116 Z" fill="#4fb0c2" stroke="#2b7f92" stroke-width="2.5" stroke-linejoin="round"/>

  <!-- cabeza -->
  <circle cx="200" cy="145" r="56" fill="url(#headG)" stroke="#2b7f92" stroke-width="3"/>
  <ellipse cx="176" cy="118" rx="11" ry="7" transform="rotate(-20 176 118)" fill="#ffffff" opacity="0.42"/>

  <!-- ojos -->
  <circle cx="178" cy="142" r="19" fill="url(#eyeG)" stroke="#1e5f6e" stroke-width="3"/>
  <circle cx="182" cy="145" r="10" fill="#123c47"/>
  <circle cx="177" cy="139" r="4" fill="#ffffff"/>
  <circle cx="222" cy="142" r="19" fill="url(#eyeG)" stroke="#1e5f6e" stroke-width="3"/>
  <circle cx="218" cy="145" r="10" fill="#123c47"/>
  <circle cx="213" cy="139" r="4" fill="#ffffff"/>

  <!-- tercer ojo -->
  <circle cx="200" cy="106" r="11" fill="url(#eyeG)" stroke="#1e5f6e" stroke-width="2.5"/>
  <circle cx="200" cy="107" r="5.5" fill="#123c47"/>
  <circle cx="198" cy="104" r="2.2" fill="#ffffff"/>

  <!-- mejillas y boca -->
  <ellipse cx="156" cy="166" rx="12" ry="8" fill="#f7a3a3" opacity="0.5"/>
  <ellipse cx="244" cy="166" rx="12" ry="8" fill="#f7a3a3" opacity="0.5"/>
  <path d="M186 168 Q200 187 214 168" fill="none" stroke="#1e5f6e" stroke-width="4" stroke-linecap="round"/>
</svg>
```