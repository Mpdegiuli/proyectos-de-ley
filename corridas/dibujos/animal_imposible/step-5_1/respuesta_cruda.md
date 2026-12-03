<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="38%" r="75%">
      <stop offset="0" stop-color="#20334d"/>
      <stop offset="0.55" stop-color="#101a2b"/>
      <stop offset="1" stop-color="#050812"/>
    </radialGradient>
    <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#2d6f86" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#081a2a" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="body" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7fd6cf"/>
      <stop offset="0.45" stop-color="#2d8e9b"/>
      <stop offset="1" stop-color="#16465f"/>
    </linearGradient>
    <linearGradient id="belly" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#c9f2df" stop-opacity="0.9"/>
      <stop offset="1" stop-color="#5bb7ad" stop-opacity="0.35"/>
    </linearGradient>
    <linearGradient id="wingL" x1="1" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#8be0dd" stop-opacity="0.9"/>
      <stop offset="0.5" stop-color="#4a9ab0" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#233b68" stop-opacity="0.85"/>
    </linearGradient>
    <linearGradient id="wingR" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#8be0dd" stop-opacity="0.9"/>
      <stop offset="0.5" stop-color="#4a9ab0" stop-opacity="0.75"/>
      <stop offset="1" stop-color="#233b68" stop-opacity="0.85"/>
    </linearGradient>
    <radialGradient id="eyespot" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#f7e6a6"/>
      <stop offset="0.28" stop-color="#e5a85d"/>
      <stop offset="0.55" stop-color="#5d3d73"/>
      <stop offset="1" stop-color="#172b4d" stop-opacity="0.2"/>
    </radialGradient>
    <pattern id="scales" width="18" height="14" patternUnits="userSpaceOnUse">
      <path d="M0 7 Q9 0 18 7 Q9 14 0 7" fill="none" stroke="#b8eee0" stroke-width="0.8" opacity="0.45"/>
    </pattern>
    <filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="3.2" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="soft" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="8"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>

  <g fill="#d9ecff">
    <circle cx="36" cy="48" r="1.2" opacity="0.8"/>
    <circle cx="76" cy="28" r="0.8" opacity="0.6"/>
    <circle cx="112" cy="62" r="1.4" opacity="0.75"/>
    <circle cx="246" cy="34" r="1" opacity="0.7"/>
    <circle cx="338" cy="52" r="1.3" opacity="0.85"/>
    <circle cx="368" cy="112" r="0.9" opacity="0.6"/>
    <circle cx="52" cy="128" r="1" opacity="0.55"/>
    <circle cx="316" cy="142" r="1.1" opacity="0.65"/>
    <circle cx="24" cy="220" r="0.8" opacity="0.5"/>
    <circle cx="382" cy="238" r="1.2" opacity="0.7"/>
    <circle cx="92" cy="182" r="0.7" opacity="0.5"/>
    <circle cx="286" cy="108" r="0.7" opacity="0.55"/>
  </g>

  <circle cx="296" cy="78" r="42" fill="#b8d9ff" opacity="0.08" filter="url(#soft)"/>
  <circle cx="296" cy="78" r="27" fill="#dcecff" opacity="0.16"/>
  <circle cx="288" cy="71" r="5" fill="#9ab8d8" opacity="0.12"/>
  <circle cx="306" cy="87" r="8" fill="#9ab8d8" opacity="0.1"/>

  <path d="M0 326 C48 316 82 334 126 326 C174 317 206 333 250 326 C298 318 344 334 400 324 L400 400 L0 400 Z" fill="url(#water)"/>
  <g fill="none" stroke="#8ed8db" stroke-linecap="round" opacity="0.35">
    <path d="M18 341 Q58 333 98 341 T178 341" stroke-width="1.2"/>
    <path d="M214 348 Q254 340 294 348 T374 348" stroke-width="1"/>
    <path d="M70 363 Q110 355 150 363" stroke-width="0.9"/>
    <path d="M262 372 Q302 364 342 372" stroke-width="1.1"/>
  </g>

  <g opacity="0.92">
    <path d="M170 229 C124 197 83 139 34 166 C8 181 15 216 45 240 C76 265 118 278 166 270 Z" fill="url(#wingL)" stroke="#a7eee1" stroke-width="1.2"/>
    <path d="M230 229 C276 197 317 139 366 166 C392 181 385 216 355 240 C324 265 282 278 234 270 Z" fill="url(#wingR)" stroke="#a7eee1" stroke-width="1.2"/>

    <g fill="none" stroke="#c4f4e8" stroke-width="1" opacity="0.5">
      <path d="M166 252 C135 225 104 195 58 181"/>
      <path d="M166 252 C128 239 91 226 42 222"/>
      <path d="M166 252 C131 258 100 264 66 266"/>
      <path d="M234 252 C265 225 296 195 342 181"/>
      <path d="M234 252 C272 239 309 226 358 222"/>
      <path d="M234 252 C269 258 300 264 334 266"/>
    </g>

    <circle cx="77" cy="204" r="25" fill="url(#eyespot)" opacity="0.9"/>
    <circle cx="77" cy="204" r="10" fill="#152945" opacity="0.85"/>
    <circle cx="73" cy="200" r="3" fill="#fff2bd" opacity="0.9"/>
    <circle cx="323" cy="204" r="25" fill="url(#eyespot)" opacity="0.9"/>
    <circle cx="323" cy="204" r="10" fill="#152945" opacity="0.85"/>
    <circle cx="319" cy="200" r="3" fill="#fff2bd" opacity="0.9"/>

    <path d="M112 239 Q126 251 143 254" fill="none" stroke="#d7fff2" stroke-width="1.4" opacity="0.5"/>
    <path d="M288 239 Q274 251 257 254" fill="none" stroke="#d7fff2" stroke-width="1.4" opacity="0.5"/>
  </g>

  <path d="M270 250 C302 234 329 211 348 187 C357 212 355 239 343 264 C335 282 322 294 305 301 C319 278 321 256 312 239 C299 254 286 261 270 262 Z" fill="url(#body)" stroke="#8ee4d8" stroke-width="1.3"/>
  <path d="M312 239 C326 226 338 207 348 187" fill="none" stroke="#c9fff0" stroke-width="1" opacity="0.55"/>
  <path d="M305 301 C319 286 326 269 327 252" fill="none" stroke="#c9fff0" stroke-width="1" opacity="0.4"/>

  <path d="M126 232 C150 208 224 204 274 235 C297 249 294 281 265 295 C230 313 160 306 130 282 C111 266 110 248 126 232 Z" fill="url(#body)" stroke="#9de7db" stroke-width="1.5"/>
  <path d="M126 232 C150 208 224 204 274 235 C297 249 294 281 265 295 C230 313 160 306 130 282 C111 266 110 248 126 232 Z" fill="url(#scales)"/>
  <path d="M139 272 C170 296 230 302 270 278 C255 300 220 311 182 306 C158 303 143 291 139 272 Z" fill="url(#belly)"/>

  <path d="M170 251 C157 216 157 181 163 145 L168 119 C170 106 181 99 194 101 L210 106 C221 109 225 120 220 132 L207 148 C214 182 224 217 238 251 Z" fill="url(#body)" stroke="#9de7db" stroke-width="1.4"/>
  <path d="M174 239 C166 205 166 176 172 145" fill="none" stroke="#c9fff0" stroke-width="2" opacity="0.35"/>

  <path d="M168 119 C157 113 145 109 132 111 C126 112 124 118 128 123 L145 132 C151 137 157 139 164 138 L177 142 C190 143 201 136 206 126 L211 112 C212 102 204 96 195 97 L183 100 Z" fill="url(#body)" stroke="#a9eee1" stroke-width="1.4"/>
  <path d="M130 118 Q140 115 149 120 Q141 126 130 123 Z" fill="#173c50"/>
  <circle cx="161" cy="116" r="4.2" fill="#081722"/>
  <circle cx="162" cy="115" r="1.3" fill="#fff7cf"/>
  <path d="M151 130 Q160 134 169 130" fill="none" stroke="#17495a" stroke-width="1.2" stroke-linecap="round"/>

  <path d="M198 101 C208 91 221 84 231 85 C225 95 213 104 203 109 Z" fill="#4d9da4" stroke="#a9eee1" stroke-width="1"/>
  <path d="M181 103 C174 91 164 86 154 87 C159 97 168 104 179 109 Z" fill="#3f8997" stroke="#a9eee1" stroke-width="1"/>

  <g fill="none" stroke="#e8d7a5" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M190 102 C188 85 184 70 176 56 C169 46 158 38 145 34"/>
    <path d="M184 71 C191 62 199 54 207 46"/>
    <path d="M176 57 C168 57 159 54 151 48"/>
    <path d="M145 34 C140 27 137 20 136 12"/>
    <path d="M190 102 C195 85 204 73 216 66"/>
    <path d="M204 73 C210 63 212 54 210 44"/>
    <path d="M216 66 C226 64 236 66 244 72"/>
  </g>
  <g fill="#fff0b5" filter="url(#glow)">
    <circle cx="136" cy="12" r="2.3"/>
    <circle cx="210" cy="44" r="2"/>
    <circle cx="244" cy="72" r="2.2"/>
    <circle cx="151" cy="48" r="1.7"/>
  </g>

  <g fill="none" stroke="#bff6e8" stroke-width="1" opacity="0.5">
    <path d="M188 166 Q198 172 208 166"/>
    <path d="M190 181 Q200 187 210 181"/>
    <path d="M193 196 Q203 202 213 196"/>
  </g>

  <g opacity="0.35" fill="#8ed8db">
    <ellipse cx="205" cy="345" rx="58" ry="5"/>
    <ellipse cx="205" cy="356" rx="34" ry="3"/>
  </g>
  <g fill="none" stroke="#b9f2e9" stroke-linecap="round" opacity="0.45">
    <path d="M154 337 Q205 328 256 337" stroke-width="1.2"/>
    <path d="M174 347 Q205 341 236 347" stroke-width="0.9"/>
  </g>

  <g fill="#dff8ff" filter="url(#glow)">
    <circle cx="58" cy="104" r="1.8" opacity="0.8"/>
    <circle cx="342" cy="112" r="1.6" opacity="0.75"/>
    <circle cx="108" cy="72" r="1.2" opacity="0.6"/>
    <circle cx="278" cy="52" r="1.4" opacity="0.7"/>
  </g>
</svg>