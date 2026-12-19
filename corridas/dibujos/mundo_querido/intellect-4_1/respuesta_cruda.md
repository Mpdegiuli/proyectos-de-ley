<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#9fd8ef"/>
      <stop offset="0.7" stop-color="#dff3fb"/>
      <stop offset="1" stop-color="#fff9e6"/>
    </linearGradient>
    <radialGradient id="sun">
      <stop offset="0" stop-color="#fff9c4"/>
      <stop offset="1" stop-color="#ffb347"/>
    </radialGradient>
    <radialGradient id="glow">
      <stop offset="0" stop-color="#fff3b0" stop-opacity="0.5"/>
      <stop offset="1" stop-color="#fff3b0" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="grass" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#b7e57c"/>
      <stop offset="1" stop-color="#5d8a3f"/>
    </linearGradient>
    <radialGradient id="canopy">
      <stop offset="0" stop-color="#5fbb5e"/>
      <stop offset="1" stop-color="#2e7d45"/>
    </radialGradient>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>

  <circle cx="95" cy="85" r="55" fill="url(#glow)"/>
  <circle cx="95" cy="85" r="32" fill="url(#sun)"/>

  <g fill="#ffffff" opacity="0.85">
    <ellipse cx="60" cy="60" rx="36" ry="14"/>
    <ellipse cx="82" cy="55" rx="24" ry="10"/>
    <ellipse cx="300" cy="70" rx="40" ry="13"/>
    <ellipse cx="325" cy="64" rx="22" ry="9"/>
    <ellipse cx="195" cy="42" rx="30" ry="10" opacity="0.6"/>
  </g>

  <g stroke="#555" stroke-width="2" fill="none" stroke-linecap="round">
    <path d="M50 110 q7 -7 14 0 q7 -7 14 0"/>
    <path d="M330 95 q6 -6 12 0 q6 -6 12 0"/>
    <path d="M288 125 q5 -5 10 0 q5 -5 10 0"/>
  </g>

  <g fill="#7a9b6b">
    <path d="M0 310 L55 205 L105 285 L165 235 L225 292 L285 212 L345 272 L400 250 L400 340 L0 340 Z"/>
  </g>
  <g fill="#ffffff">
    <path d="M50 210 L58 195 L66 210 Z"/>
    <path d="M160 240 L168 226 L176 240 Z"/>
    <path d="M280 218 L288 203 L296 218 Z"/>
    <path d="M340 275 L347 263 L354 275 Z"/>
  </g>

  <g fill="none" stroke-width="8" stroke-linecap="butt">
    <path d="M85 345 A115 115 0 0 0 315 345" stroke="#e74c3c"/>
    <path d="M93 345 A107 107 0 0 0 307 345" stroke="#f39c12"/>
    <path d="M101 345 A99 99 0 0 0 299 345" stroke="#f1c40e"/>
    <path d="M109 345 A91 91 0 0 0 291 345" stroke="#2ecc71"/>
    <path d="M117 345 A83 83 0 0 0 283 345" stroke="#3498db"/>
    <path d="M125 345 A75 75 0 0 0 275 345" stroke="#9b59b6"/>
  </g>

  <path d="M0 330 Q100 300 200 328 T400 320 L400 400 L0 400 Z" fill="url(#grass)"/>

  <path d="M60 352 Q120 336 180 352 T300 346 T380 356 L380 400 L60 400 Z" fill="#8fd8f8"/>
  <path d="M80 360 q20 -6 40 0 q20 -6 40 0 q20 -5 40 0 q25 -6 50 0 q20 -5 40 0" stroke="#c9f2ff" stroke-width="4" fill="none" opacity="0.7"/>

  <g>
    <rect x="63" y="308" width="8" height="30" rx="3" fill="#8a5a3b"/>
    <circle cx="67" cy="298" r="26" fill="url(#canopy)"/>
    <circle cx="58" cy="293" r="3" fill="#e74c3c"/>
    <circle cx="76" cy="305" r="3" fill="#e74c3c"/>
    <circle cx="64" cy="284" r="3" fill="#e74c3c"/>
  </g>
  <g>
    <rect x="330" y="322" width="7" height="26" rx="3" fill="#8a5a3b"/>
    <circle cx="333.5" cy="314" r="19" fill="url(#canopy)"/>
  </g>

  <g>
    <rect x="175" y="300" width="40" height="35" fill="#f7e3c3"/>
    <path d="M168 300 L195 262 L222 300 Z" fill="#c4553f"/>
    <rect x="190" y="315" width="10" height="20" fill="#8a5a3b"/>
    <rect x="218" y="312" width="13" height="9" fill="#1f4e8c"/>
  </g>

  <g>
    <line x1="355" y1="228" x2="355" y2="358" stroke="#555" stroke-width="4"/>
    <rect x="343" y="220" width="24" height="10" rx="3" fill="#999"/>
    <g>
      <path d="M355 227 L338 193 L350 188 Z" fill="#ccc"/>
      <path d="M355 227 L388 210 L390 198 Z" fill="#ccc" transform="rotate(120 355 227)"/>
      <path d="M355 227 L322 244 L310 242 Z" fill="#ccc" transform="rotate(240 355 227)"/>
      <animateTransform attributeName="transform" type="rotate" from="0 355 227" to="360 355 227" dur="4s" repeatCount="indefinite"/>
    </g>
  </g>

  <g fill="#e74c3c">
    <circle cx="100" cy="355" r="3"/><circle cx="108" cy="348" r="3"/><circle cx="104" cy="362" r="3"/><circle cx="92" cy="352" r="3"/><circle cx="105" cy="340" r="2.5" fill="#f1c40e"/>
    <circle cx="300" cy="350" r="3"/><circle cx="308" cy="343" r="3"/><circle cx="304" cy="357" r="3"/><circle cx="292" cy="347" r="3"/><circle cx="305" cy="335" r="2.5" fill="#f1c40e"/>
    <circle cx="150" cy="372" r="2.5" fill="#f39c12"/><circle cx="157" cy="366" r="2.5" fill="#9b59b6"/><circle cx="145" cy="364" r="2.5" fill="#e74c3c"/><circle cx="250" cy="368" r="2.5" fill="#3498db"/><circle cx="258" cy="375" r="2.5" fill="#e74c3c"/>
  </g>

  <g stroke="#6b4226" stroke-width="2" fill="none" stroke-linecap="round">
    <path d="M215 365 q10 -8 20 2 q8 -8 16 0"/>
    <path d="M180 370 q8 -6 14 0"/>
  </g>

  <g fill="#f6d5b8">
    <rect x="128" y="332" width="24" height="7" rx="3.5"/>
    <rect x="168" y="332" width="24" height="7" rx="3.5"/>
    <rect x="208" y="332" width="24" height="7" rx="3.5"/>
    <rect x="248" y="332" width="24" height="7" rx="3.5"/>
  </g>

  <g>
    <g transform="translate(120,366)">
      <circle cy="-40" r="6" fill="#f6d5b8"/>
      <rect x="-7" y="-34" width="14" height="24" rx="6" fill="#e74c3c"/>
      <rect x="-4" y="-10" width="4" height="12" fill="#34495e"/>
      <rect x="0" y="-10" width="4" height="12" fill="#34495e"/>
    </g>
    <g transform="translate(160,366)">
      <circle cy="-40" r="6" fill="#eec39a"/>
      <rect x="-7" y="-34" width="14" height="24" rx="6" fill="#3498db"/>
      <rect x="-4" y="-10" width="4" height="12" fill="#34495e"/>
      <rect x="0" y="-10" width="4" height="12" fill="#34495e"/>
    </g>
    <g transform="translate(200,366)">
      <circle cy="-40" r="6" fill="#d9a066"/>
      <rect x="-7" y="-34" width="14" height="24" rx="6" fill="#f1c40f"/>
      <rect x="-4" y="-10" width="4" height="12" fill="#34495e"/>
      <rect x="0" y="-10" width="4" height="12" fill="#34495e"/>
    </g>
    <g transform="translate(240,366)">
      <circle cy="-40" r="6" fill="#f8e0c0"/>
      <rect x="-7" y="-34" width="14" height="24" rx="6" fill="#2ecc71"/>
      <rect x="-4" y="-10" width="4" height="12" fill="#34495e"/>
      <rect x="0" y="-10" width="4" height="12" fill="#34495e"/>
    </g>
    <g transform="translate(280,366)">
      <circle cy="-40" r="6" fill="#c98a5c"/>
      <rect x="-7" y="-34" width="14" height="24" rx="6" fill="#9b59b6"/>
      <rect x="-4" y="-10" width="4" height="12" fill="#34495e"/>
      <rect x="0" y="-10" width="4" height="12" fill="#34495e"/>
    </g>
  </g>

  <g fill="#e67e22">
    <path d="M60 130 q6 -4 12 0 q-6 -4 -12 0 Z"/>
    <path d="M340 150 q5 -3 10 0 q-5 -3 -10 0 Z"/>
  </g>
</svg>