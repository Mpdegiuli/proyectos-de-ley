<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="100%">
      <stop offset="0" stop-color="#101a38"/>
      <stop offset="0.55" stop-color="#34445f"/>
      <stop offset="1" stop-color="#c17f72"/>
    </linearGradient>
    <radialGradient id="halo">
      <stop offset="0" stop-color="#ffe9ae" stop-opacity="0.42"/>
      <stop offset="0.45" stop-color="#ffe9ae" stop-opacity="0.14"/>
      <stop offset="1" stop-color="#ffe9ae" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="lake" x1="0" y1="0" x2="0" y2="100%">
      <stop offset="0" stop-color="#607181"/>
      <stop offset="0.35" stop-color="#314e60"/>
      <stop offset="1" stop-color="#102a38"/>
    </linearGradient>
    <g id="pine">
      <path d="M0 0-18 28-9 25-25 50-13 46-31 73-4 67V88H4V67L31 73 13 46 25 50 9 25 18 28Z" fill="#102630"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>

  <g fill="#fff4d6">
    <circle cx="35" cy="42" r="1.4"/>
    <circle cx="72" cy="76" r="1"/>
    <circle cx="112" cy="35" r="1.2"/>
    <circle cx="151" cy="82" r="0.9"/>
    <circle cx="189" cy="42" r="1.5"/>
    <circle cx="229" cy="72" r="1"/>
    <circle cx="257" cy="29" r="1.3"/>
    <circle cx="341" cy="37" r="1.2"/>
    <circle cx="370" cy="71" r="0.9"/>
    <circle cx="394" cy="28" r="1.4"/>
    <circle cx="25" cy="119" r="0.8"/>
    <circle cx="104" cy="116" r="1.1"/>
    <circle cx="205" cy="108" r="0.8"/>
    <circle cx="348" cy="127" r="1"/>
    <circle cx="279" cy="139" r="0.8"/>
  </g>
  <g stroke="#fff4d6" stroke-linecap="round">
    <path d="M91 54v12M85 60h12" opacity="0.75"/>
    <path d="M321 42v10M316 47h10" opacity="0.65"/>
    <path d="M42 145l24-10" opacity="0.35"/>
  </g>

  <circle cx="300" cy="82" r="70" fill="url(#halo)"/>
  <circle cx="300" cy="82" r="35" fill="#ffedb8"/>
  <g fill="#d9c998" opacity="0.35">
    <circle cx="287" cy="70" r="6"/>
    <circle cx="312" cy="91" r="8"/>
    <circle cx="314" cy="65" r="4"/>
    <circle cx="286" cy="96" r="4"/>
  </g>
  <path d="M232 111c35-13 62-9 83 1 23-9 52-6 72 5-30 8-54 6-75 1-28 10-55 7-80-7Z" fill="#e4e2df" opacity="0.12"/>
  <path d="M18 164c42-15 75-10 105 3 32-12 68-9 96 4-40 8-76 5-105 0-34 7-66 3-96-7Z" fill="#e4e2df" opacity="0.09"/>

  <path d="M0 258 58 190 93 224 154 143 214 218 263 179 340 245 400 211V292H0Z" fill="#3b4a61"/>
  <path d="M154 143 130 174 146 168 154 179 164 165 178 177Z" fill="#c2c1bd" opacity="0.7"/>
  <path d="M58 190 40 211 54 207 61 216 70 207 78 213Z" fill="#b5b5b4" opacity="0.45"/>
  <path d="M263 179 244 205 259 199 266 209 276 198 284 204Z" fill="#b5b5b4" opacity="0.42"/>

  <path d="M0 278 64 218 112 262 183 192 250 262 310 217 400 275V310H0Z" fill="#1d3242"/>
  <path d="M183 192 159 222 176 215 185 225 195 211 207 221Z" fill="#91a0a6" opacity="0.55"/>
  <path d="M0 278Q80 270 154 280T400 274V400H0Z" fill="url(#lake)"/>

  <g fill="none" stroke="#b7c2c4" stroke-linecap="round">
    <path d="M18 292h54M115 288h39M192 296h62M345 289h32" opacity="0.2"/>
    <path d="M41 326h62M135 318h45M202 340h72M319 323h48" opacity="0.13"/>
    <path d="M9 365h78M116 355h55M232 375h83" opacity="0.12"/>
  </g>

  <g fill="none" stroke="#ffe6a3" stroke-linecap="round">
    <path d="M286 286h28" stroke-width="3" opacity="0.6"/>
    <path d="M292 297h17" stroke-width="2" opacity="0.5"/>
    <path d="M282 309h36" stroke-width="3" opacity="0.4"/>
    <path d="M290 322h21" stroke-width="2" opacity="0.35"/>
    <path d="M278 336h45" stroke-width="3" opacity="0.25"/>
    <path d="M288 351h25" stroke-width="2" opacity="0.2"/>
    <path d="M272 368h57" stroke-width="3" opacity="0.13"/>
  </g>

  <ellipse cx="80" cy="269" rx="38" ry="17" fill="#ffc56b" opacity="0.09"/>
  <g transform="translate(55 229)">
    <rect x="4" y="20" width="46" height="29" fill="#18232c"/>
    <path d="M-3 22 27 0 57 22Z" fill="#101a24"/>
    <path d="M39 7V-7h8V15" fill="#101a24"/>
    <rect x="13" y="30" width="13" height="12" rx="1" fill="#ffc86b"/>
    <path d="M19.5 30v12M13 36h13" stroke="#8a5a32" stroke-width="1"/>
    <rect x="35" y="32" width="9" height="17" fill="#0d151c"/>
    <circle cx="42" cy="41" r="1" fill="#d9a75c"/>
    <path d="M-5 50H55" stroke="#0c1a22" stroke-width="3"/>
  </g>

  <use href="#pine" transform="translate(18 190) scale(1.1)"/>
  <use href="#pine" transform="translate(39 207) scale(0.82)"/>
  <use href="#pine" transform="translate(342 207) scale(0.9)"/>
  <use href="#pine" transform="translate(379 180) scale(1.25)"/>
  <use href="#pine" transform="translate(405 198) scale(1.05)"/>

  <path d="M0 354Q65 323 145 360T400 346V400H0Z" fill="#0b1d27"/>
  <path d="M0 374Q83 348 161 378T400 367V400H0Z" fill="#081821"/>
  <g stroke="#102a31" stroke-width="2" stroke-linecap="round">
    <path d="M28 372v-24M28 356l-7-8M28 361l8-10M373 366v-29M373 347l-8-9M373 354l9-12M385 370v-20"/>
  </g>
  <g fill="#ffd47d">
    <circle cx="49" cy="263" r="1.3" opacity="0.8"/>
    <circle cx="103" cy="257" r="1" opacity="0.65"/>
    <circle cx="35" cy="278" r="0.9" opacity="0.55"/>
  </g>
</svg>