```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#f4d7e8"/>
      <stop offset="0.5" stop-color="#cfe6ff"/>
      <stop offset="1" stop-color="#cfe6ff"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#b7e2a8"/>
      <stop offset="1" stop-color="#7bc96b"/>
    </linearGradient>
    <radialGradient id="sun" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#fff3a6"/>
      <stop offset="1" stop-color="#ffd25a"/>
    </radialGradient>
    <radialGradient id="moon" cx="0.4" cy="0.4" r="0.5">
      <stop offset="0" stop-color="#f4f6ff"/>
      <stop offset="1" stop-color="#cfe0f4"/>
    </radialGradient>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>

  <g opacity="0.5">
    <circle cx="290" cy="80" r="20" fill="#f6f9ff"/>
    <circle cx="310" cy="70" r="16" fill="#f6f9ff"/>
    <circle cx="270" cy="92" r="14" fill="#eef2ff"/>
  </g>

  <circle cx="300" cy="90" r="34" fill="url(#sun)"/>

  <g opacity="0.35">
    <rect x="120" y="90" width="4" height="140" fill="#ffd25a"/>
    <rect x="280" y="100" width="4" height="120" fill="#ffd25a"/>
  </g>

  <g>
    <circle cx="100" cy="340" r="14" fill="#7a6fb0"/>
    <circle cx="100" cy="340" r="7" fill="#dfe2ff"/>
    <line x1="100" y1="326" x2="100" y2="316" stroke="#7a6fb0" stroke-width="2"/>
    <line x1="100" y1="354" x2="100" y2="364" stroke="#7a6fb0" stroke-width="2"/>
    <line x1="86" y1="340" x2="76" y2="340" stroke="#7a6fb0" stroke-width="2"/>
    <line x1="114" y1="340" x2="124" y2="340" stroke="#7a6fb0" stroke-width="2"/>
  </g>

  <g>
    <circle cx="320" cy="360" r="12" fill="#eae5f0"/>
    <circle cx="320" cy="360" r="6" fill="#bcd0ff"/>
    <path d="M324 354 q4 6 4 10" stroke="#bcd0ff" stroke-width="1.5" fill="none"/>
    <circle cx="328" cy="368" r="1.2" fill="#bcd0ff"/>
  </g>

  <g>
    <circle cx="70" cy="260" r="10" fill="#ffe9c6"/>
    <circle cx="70" cy="260" r="9" fill="none" stroke="#ffd25a" stroke-width="1"/>
    <path d="M61 260 q4 -5 9 -2" stroke="#ffb06a" stroke-width="1" fill="none"/>
    <path d="M61 264 q5 -2 6 3" stroke="#ffb06a" stroke-width="1" fill="none"/>
  </g>

  <rect x="0" y="210" width="400" height="190" fill="url(#ground)"/>
  <rect x="0" y="210" width="400" height="6" fill="#fff" opacity="0.45"/>

  <g>
    <path d="M50 230 q12 -8 24 -2 q12 6 22 8 q10 4 20 -2 q10 -8 20 -2" stroke="#6ba85a" stroke-width="4" fill="none" stroke-linecap="round"/>
    <path d="M70 245 q10 4 20 4 q12 4 20 -2 q10 -8 20 -2" stroke="#3d7a4a" stroke-width="3" fill="none" stroke-linecap="round"/>
  </g>

  <g>
    <ellipse cx="90" cy="290" rx="13" ry="5" fill="#7a8c55"/>
    <ellipse cx="70" cy="300" rx="15" ry="6" fill="#6a7d48"/>
    <ellipse cx="130" cy="300" rx="12" ry="4" fill="#7a8c55"/>
  </g>

  <g>
    <path d="M62 250 L70 222 L78 250 Z" fill="#b8e090"/>
    <circle cx="70" cy="232" r="7"/>
  </g>
  <g>
    <path d="M120 258 L128 228 L136 258 Z" fill="#b8e090"/>
    <circle cx="128" cy="238" r="7"/>
  </g>
  <g>
    <path d="M180 254 L188 226 L196 254 Z" fill="#b8e090"/>
    <circle cx="188" cy="236" r="7"/>
  </g>

  <path d="M50 295 C65 290 80 300 95 295 C110 290 120 298 135 295 C145 292 150 296 155 295" stroke="#a3c769" stroke-width="2" fill="none"/>
  <path d="M50 305 C65 300 80 310 95 305 C110 300 120 308 135 305 C145 302 150 306 155 305" stroke="#a3c769" stroke-width="2" fill="none"/>

  <g>
    <path d="M77 270 q13 -6 26 0 q13 6 26 0 q13 -6 26 0" stroke="#ffd25a" stroke-width="2" fill="none" stroke-linecap="round"/>
    <path d="M77 278 q13 6 26 0 q13 -6 26 0 q13 6 26 0" stroke="#ffd25a" stroke-width="2" fill="none" stroke-linecap="round"/>
    <circle cx="90" cy="274" r="3" fill="#fff"/>
    <circle cx="116" cy="274" r="3" fill="#fff"/>
    <circle cx="142" cy="274" r="3" fill="#fff"/>
    <circle cx="168" cy="274" r="3" fill="#fff"/>
  </g>

  <g>
    <path d="M180 310 q6 -10 12 -4 q6 6 12 4 q6 -10 12 2 q6 8 12 -4 q6 6 12 0" stroke="#5a7da0" stroke-width="2.5" fill="none" stroke-linecap="round"/>
    <circle cx="192" cy="300" r="5" fill="#a8c8e8"/>
    <circle cx="204" cy="296" r="5" fill="#a8c8e8"/>
    <circle cx="216" cy="300" r="5" fill="#a8c8e8"/>
  </g>

  <g>
    <path d="M220 300 q8 -8 16 -6 q8 -8 16 8 q8 -10 16 4 q8 -6 16 8 q8 -8 16 4" stroke="#6a8bb0" stroke-width="2" fill="none" stroke-linecap="round"/>
  </g>

  <g>
    <path d="M248 250 q12 -16 24 -10 q12 4 24 8 q12 -8 24 0 q12 10 24 6 q12 4 24 -2 q12 -2 24 -6" stroke="#f6f0e8" stroke-width="5" fill="none" stroke-linecap="round"/>
    <path d="M240 250 l4 -4 M270 236 l4 -2 M300 240 l4 -2 M330 252 l4 -2 M360 248 l4 -2" stroke="#f6f0e8" stroke-width="3"/>
  </g>

  <g>
    <path d="M30 300 q10 4 20 0 q10 -4 20 0 q10 4 20 0" stroke="#ffd25a" stroke-width="2" fill="none" stroke-linecap="round"/>
    <circle cx="40" cy="302" r="2" fill="#ffd25a"/>
    <circle cx="60" cy="302" r="2" fill="#ffd25a"/>
    <circle cx="80" cy="302" r="2" fill="#ffd25a"/>
    <circle cx="100" cy="302" r="2" fill="#ffd25a"/>
  </g>

  <rect x="0" y="210" width="400" height="6" fill="#7bc96b" opacity="0.25"/>
  <circle cx="60" cy="60" r="3" fill="#ffd25a" opacity="0.6"/>
  <circle cx="120" cy="40" r="2" fill="#ffd25a" opacity="0.5"/>
  <circle cx="180" cy="50" r="2.5" fill="#ffd25a" opacity="0.55"/>
  <circle cx="240" cy="35" r="2" fill="#ffd25a" opacity="0.5"/>
  <circle cx="320" cy="100" r="2.5" fill="#ffd25a" opacity="0.5"/>
</svg>
```