<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="38%" r="75%">
      <stop offset="0%" stop-color="#16264a"/>
      <stop offset="55%" stop-color="#0a1128"/>
      <stop offset="100%" stop-color="#03050d"/>
    </radialGradient>
    <linearGradient id="face" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#1b3556" stop-opacity=".96"/>
      <stop offset="48%" stop-color="#0c1930" stop-opacity=".98"/>
      <stop offset="100%" stop-color="#101c35" stop-opacity=".96"/>
    </linearGradient>
    <linearGradient id="rim" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#67f7ff"/>
      <stop offset="50%" stop-color="#4c7dff"/>
      <stop offset="100%" stop-color="#ff5edb"/>
    </linearGradient>
    <linearGradient id="body" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#101e38"/>
      <stop offset="100%" stop-color="#050812"/>
    </linearGradient>
    <radialGradient id="halo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#2bd9ff" stop-opacity=".28"/>
      <stop offset="60%" stop-color="#315cff" stop-opacity=".12"/>
      <stop offset="100%" stop-color="#315cff" stop-opacity="0"/>
    </radialGradient>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0H0V24" fill="none" stroke="#76a7ff" stroke-width=".6" opacity=".22"/>
    </pattern>
    <filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="soft" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="10"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <rect width="400" height="400" fill="url(#grid)"/>
  <circle cx="200" cy="185" r="170" fill="url(#halo)"/>

  <g fill="none" stroke="#67f7ff">
    <circle cx="200" cy="185" r="142" opacity=".14"/>
    <circle cx="200" cy="185" r="158" stroke-dasharray="2 12" opacity=".3"/>
    <circle cx="200" cy="185" r="176" stroke-dasharray="36 18 4 18" opacity=".12"/>
  </g>
  <g filter="url(#glow)">
    <circle cx="58" cy="185" r="3" fill="#67f7ff"/>
    <circle cx="342" cy="185" r="3" fill="#ff5edb"/>
    <circle cx="200" cy="9" r="2.5" fill="#4c7dff"/>
    <circle cx="200" cy="361" r="2.5" fill="#67f7ff"/>
  </g>

  <g fill="#8defff" opacity=".7">
    <circle cx="42" cy="72" r="1.4"/>
    <circle cx="84" cy="38" r="1"/>
    <circle cx="321" cy="54" r="1.5"/>
    <circle cx="365" cy="103" r="1"/>
    <circle cx="34" cy="282" r="1.2"/>
    <circle cx="70" cy="334" r="1"/>
    <circle cx="337" cy="301" r="1.3"/>
    <circle cx="296" cy="355" r="1"/>
    <circle cx="126" cy="54" r=".9"/>
    <circle cx="274" cy="30" r=".9"/>
  </g>

  <g stroke="#4c7dff" fill="none" opacity=".45" stroke-width="1">
    <path d="M42 72 L84 38 L126 54"/>
    <path d="M321 54 L365 103 L342 185"/>
    <path d="M34 282 L70 334 L120 320"/>
    <path d="M337 301 L296 355 L280 320"/>
  </g>
  <g fill="#67f7ff" filter="url(#glow)">
    <circle cx="84" cy="38" r="2"/>
    <circle cx="126" cy="54" r="2"/>
    <circle cx="365" cy="103" r="2"/>
    <circle cx="70" cy="334" r="2"/>
    <circle cx="296" cy="355" r="2"/>
  </g>

  <path d="M105 344 Q200 378 295 344 L330 400 L70 400Z" fill="url(#body)" stroke="url(#rim)" stroke-width="1.5"/>
  <path d="M150 358 Q200 342 250 358" fill="none" stroke="#67f7ff" stroke-width="1.2" opacity=".5"/>
  <path d="M174 372 L200 360 L226 372" fill="none" stroke="#ff5edb" stroke-width="1" opacity=".45"/>

  <g>
    <rect x="88" y="168" width="18" height="52" rx="8" fill="#0a1428" stroke="url(#rim)" stroke-width="1.5"/>
    <rect x="294" y="168" width="18" height="52" rx="8" fill="#0a1428" stroke="url(#rim)" stroke-width="1.5"/>
    <path d="M200 58 L264 82 Q300 112 300 166 L300 222 Q300 284 256 316 L200 342 L144 316 Q100 284 100 222 L100 166 Q100 112 136 82Z" fill="url(#face)" stroke="url(#rim)" stroke-width="2.2"/>
    <path d="M200 72 L255 93 Q286 119 286 168 L286 220 Q286 274 248 304 L200 328 L152 304 Q114 274 114 220 L114 168 Q114 119 145 93Z" fill="none" stroke="#67f7ff" stroke-width=".8" opacity=".3"/>
    <path d="M200 58 L200 72 M136 82 L145 93 M264 82 L255 93" stroke="#b9fbff" stroke-width="1.2" opacity=".65"/>
  </g>

  <g fill="none" stroke="#67f7ff" stroke-width="1" opacity=".45">
    <path d="M142 112 H164 L176 124 H200"/>
    <path d="M258 112 H236 L224 124 H200"/>
    <path d="M128 146 H146 L158 158 H176"/>
    <path d="M272 146 H254 L242 158 H224"/>
    <path d="M128 246 H148 L160 234 H176"/>
    <path d="M272 246 H252 L240 234 H224"/>
    <path d="M148 292 H170 L182 280 H200"/>
    <path d="M252 292 H230 L218 280 H200"/>
  </g>
  <g fill="#67f7ff" filter="url(#glow)">
    <circle cx="142" cy="112" r="2.2"/>
    <circle cx="258" cy="112" r="2.2"/>
    <circle cx="128" cy="146" r="1.8"/>
    <circle cx="272" cy="146" r="1.8"/>
    <circle cx="128" cy="246" r="1.8"/>
    <circle cx="272" cy="246" r="1.8"/>
    <circle cx="148" cy="292" r="1.8"/>
    <circle cx="252" cy="292" r="1.8"/>
  </g>

  <g filter="url(#glow)">
    <ellipse cx="166" cy="184" rx="24" ry="11" fill="#67f7ff" opacity=".95"/>
    <ellipse cx="234" cy="184" rx="24" ry="11" fill="#67f7ff" opacity=".95"/>
    <ellipse cx="166" cy="184" rx="9" ry="9" fill="#061020"/>
    <ellipse cx="234" cy="184" rx="9" ry="9" fill="#061020"/>
    <circle cx="169" cy="181" r="3" fill="#ffffff"/>
    <circle cx="237" cy="181" r="3" fill="#ffffff"/>
  </g>

  <path d="M200 192 L190 226 Q200 234 210 226Z" fill="none" stroke="#8defff" stroke-width="1.4" opacity=".65"/>
  <circle cx="200" cy="228" r="2" fill="#ff5edb" filter="url(#glow)"/>

  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M172 258 L184 252 L196 258 L208 252 L220 258 L232 252" stroke="#ff5edb" stroke-width="2.2" filter="url(#glow)"/>
    <path d="M176 272 Q200 282 224 272" stroke="#67f7ff" stroke-width="1" opacity=".45"/>
  </g>

  <g fill="#0a1428" stroke="#8defff" stroke-width="1">
    <circle cx="200" cy="84" r="8"/>
    <path d="M196 84 L200 80 L204 84 L200 88Z" fill="#67f7ff" stroke="none" filter="url(#glow)"/>
  </g>

  <g fill="none" stroke="#67f7ff" opacity=".35" stroke-width=".8">
    <path d="M112 176 H104 V202 H112"/>
    <path d="M288 176 H296 V202 H288"/>
    <path d="M112 214 H104 V238 H112"/>
    <path d="M288 214 H296 V238 H288"/>
  </g>

  <text x="200" y="389" text-anchor="middle" font-family="monospace" font-size="9" letter-spacing="3" fill="#8defff" opacity=".65">AUTORRETRATO // 01</text>
</svg>