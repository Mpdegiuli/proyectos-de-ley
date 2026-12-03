<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400" role="img" aria-label="Paisaje nocturno de montañas y lago bajo la luna">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#07101f"/>
      <stop offset="0.55" stop-color="#172a43"/>
      <stop offset="1" stop-color="#6b5876"/>
    </linearGradient>
    <radialGradient id="moonGlow">
      <stop offset="0" stop-color="#fff4c4" stop-opacity="0.55"/>
      <stop offset="0.45" stop-color="#f7e7a9" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#f7e7a9" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="lake" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#243b52"/>
      <stop offset="0.35" stop-color="#152b40"/>
      <stop offset="1" stop-color="#07111e"/>
    </linearGradient>
    <linearGradient id="mountainBack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3d4b6a"/>
      <stop offset="1" stop-color="#263651"/>
    </linearGradient>
    <linearGradient id="mountainMid" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#263a52"/>
      <stop offset="1" stop-color="#15283d"/>
    </linearGradient>
    <linearGradient id="mountainFront" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#13283a"/>
      <stop offset="1" stop-color="#0a1828"/>
    </linearGradient>
    <linearGradient id="moonReflection" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff0b0" stop-opacity="0.45"/>
      <stop offset="1" stop-color="#fff0b0" stop-opacity="0"/>
    </linearGradient>
    <filter id="glow" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="4"/>
      <feMerge>
        <feMergeNode/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="softGlow" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="2.5"/>
      <feMerge>
        <feMergeNode/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <clipPath id="lakeClip">
      <rect x="0" y="268" width="400" height="132"/>
    </clipPath>
    <g id="pine">
      <path d="M0 0 L-13 28 L-7 27 L-20 55 L-11 54 L-26 86 L26 86 L11 54 L20 55 L7 27 L13 28 Z"/>
      <rect x="-3" y="82" width="6" height="18" rx="2"/>
    </g>
    <g id="smallStar">
      <path d="M0 -4 L1 -1 L4 0 L1 1 L0 4 L-1 1 L-4 0 L-1 -1 Z"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>

  <path d="M-40 170 C60 125 130 195 230 145 C300 112 350 140 430 105 L430 185 C340 205 285 175 220 200 C125 238 50 180 -40 225 Z" fill="#7f6f9a" opacity="0.12"/>
  <path d="M-30 215 C55 170 150 225 250 180 C320 148 370 170 430 145 L430 215 C340 235 285 205 210 235 C110 275 45 225 -30 265 Z" fill="#9a84aa" opacity="0.08"/>

  <g fill="#f5f2df" opacity="0.85">
    <circle cx="34" cy="46" r="1.3"/>
    <circle cx="82" cy="34" r="1"/>
    <circle cx="122" cy="63" r="1.6"/>
    <circle cx="166" cy="38" r="1"/>
    <circle cx="203" cy="72" r="1.2"/>
    <circle cx="246" cy="35" r="1.4"/>
    <circle cx="352" cy="52" r="1.1"/>
    <circle cx="376" cy="93" r="1.3"/>
    <circle cx="58" cy="104" r="1"/>
    <circle cx="148" cy="112" r="1.1"/>
    <circle cx="232" cy="116" r="1"/>
    <circle cx="286" cy="146" r="1.2"/>
    <circle cx="20" cy="138" r="1.1"/>
    <circle cx="330" cy="132" r="1"/>
    <circle cx="112" cy="27" r="0.8"/>
    <circle cx="274" cy="82" r="0.9"/>
    <circle cx="390" cy="33" r="0.9"/>
    <circle cx="186" cy="98" r="0.8"/>
  </g>

  <g fill="#fff4c7" filter="url(#softGlow)">
    <use href="#smallStar" transform="translate(66 68) scale(0.8)"/>
    <use href="#smallStar" transform="translate(194 23) scale(0.65)"/>
    <use href="#smallStar" transform="translate(338 86) scale(0.75)"/>
    <use href="#smallStar" transform="translate(102 138) scale(0.6)"/>
    <use href="#smallStar" transform="translate(365 158) scale(0.55)"/>
  </g>

  <path d="M28 154 L76 149" stroke="#dce7ee" stroke-width="1.2" stroke-linecap="round" opacity="0.45"/>
  <circle cx="76" cy="149" r="1.8" fill="#f5f2df" filter="url(#softGlow)"/>

  <circle cx="305" cy="93" r="72" fill="url(#moonGlow)"/>
  <circle cx="305" cy="93" r="33" fill="#f7f0cf"/>
  <circle cx="294" cy="82" r="6" fill="#ddd6b9" opacity="0.55"/>
  <circle cx="316" cy="103" r="4.2" fill="#ddd6b9" opacity="0.5"/>
  <circle cx="307" cy="116" r="3.1" fill="#ddd6b9" opacity="0.45"/>
  <circle cx="319" cy="78" r="2.7" fill="#fff9de" opacity="0.75"/>

  <g fill="#cbd5df" opacity="0.08">
    <path d="M20 178 C55 163 92 166 120 177 C145 186 174 183 198 174 C166 187 139 193 108 185 C77 177 48 175 20 187 Z"/>
    <path d="M320 192 C346 180 372 182 398 191 L398 201 C370 194 346 194 320 202 Z"/>
  </g>

  <path d="M0 250 L60 170 L103 214 L162 133 L222 215 L269 176 L318 231 L367 180 L400 221 L400 280 L0 280 Z" fill="url(#mountainBack)"/>
  <path d="M133 178 L162 133 L188 169 L176 162 L165 173 L154 160 L143 171 Z" fill="#dbe4ee" opacity="0.65"/>
  <path d="M45 194 L60 170 L78 193 L68 186 L59 196 L53 187 Z" fill="#dbe4ee" opacity="0.5"/>
  <path d="M348 205 L367 180 L386 209 L375 201 L366 210 L359 202 Z" fill="#dbe4ee" opacity="0.45"/>

  <path d="M0 272 L38 225 L78 260 L123 199 L174 256 L220 213 L268 263 L315 222 L358 259 L400 231 L400 292 L0 292 Z" fill="url(#mountainMid)"/>
  <path d="M101 224 L123 199 L147 229 L135 222 L124 234 L115 224 L109 232 Z" fill="#b9cbd9" opacity="0.45"/>

  <rect x="0" y="268" width="400" height="132" fill="url(#lake)"/>

  <g clip-path="url(#lakeClip)" opacity="0.48">
    <path d="M0 270 L38 225 L78 260 L123 199 L174 256 L220 213 L268 263 L315 222 L358 259 L400 231 L400 305 L0 305 Z" fill="#0b1c2d" transform="translate(0 268) scale(1 -0.75)"/>
    <path d="M-20 305 C40 286 82 302 130 292 C180 281 226 302 272 289 C320 276 364 290 420 278 L420 330 L-20 330 Z" fill="#0a1929" opacity="0.7"/>
  </g>

  <path d="M0 277 C78 269 145 280 216 274 C288 268 342 277 400 271" fill="none" stroke="#6f8ba0" stroke-width="1.2" opacity="0.3"/>

  <ellipse cx="305" cy="290" rx="24" ry="8" fill="url(#moonReflection)"/>
  <g stroke="#f7e8aa" stroke-linecap="round" opacity="0.28">
    <path d="M287 307 L320 307" stroke-width="2.4"/>
    <path d="M294 319 L314 319" stroke-width="1.8"/>
    <path d="M282 333 L326 333" stroke-width="1.5"/>
    <path d="M299 349 L311 349" stroke-width="1.1"/>
  </g>

  <g stroke="#9bb5c9" fill="none" stroke-linecap="round" opacity="0.2">
    <path d="M28 302 L86 302"/>
    <path d="M130 312 L181 312"/>
    <path d="M204 291 L240 291"/>
    <path d="M344 303 L382 303"/>
    <path d="M56 337 L103 337"/>
    <path d="M166 348 L209 348"/>
    <path d="M328 360 L370 360"/>
  </g>

  <path d="M0 306 C34 288 57 301 82 296 C107 291 124 306 146 318 L166 400 L0 400 Z" fill="#091724"/>
  <path d="M400 292 C371 278 350 294 325 291 C303 288 291 302 272 317 L252 400 L400 400 Z" fill="#081520"/>

  <g fill="#07131e">
    <use href="#pine" transform="translate(30 224) scale(1.55)"/>
    <use href="#pine" transform="translate(72 252) scale(1.05)"/>
    <use href="#pine" transform="translate(105 279) scale(0.72)"/>
    <use href="#pine" transform="translate(368 218) scale(1.65)"/>
    <use href="#pine" transform="translate(331 253) scale(1.12)"/>
    <use href="#pine" transform="translate(295 281) scale(0.78)"/>
  </g>

  <g transform="translate(348 279)">
    <circle cx="0" cy="10" r="26" fill="#f5b45b" opacity="0.12" filter="url(#glow)"/>
    <path d="M-18 10 L-18 -6 L0 -18 L18 -6 L18 10 Z" fill="#101e29"/>
    <path d="M-23 -5 L0 -23 L23 -5" fill="none" stroke="#0a1520" stroke-width="5" stroke-linecap="round"/>
    <rect x="-5" y="-2" width="10" height="12" rx="1" fill="#f5c56b"/>
    <rect x="5" y="2" width="5" height="5" rx="0.8" fill="#e4a847"/>
    <path d="M8 -13 L8 -22 L14 -22 L14 -11" fill="#0a1520"/>
  </g>

  <g fill="#ffd77a" filter="url(#softGlow)">
    <circle cx="52" cy="334" r="1.5" opacity="0.9"/>
    <circle cx="120" cy="316" r="1.2" opacity="0.75"/>
    <circle cx="245" cy="326" r="1.3" opacity="0.8"/>
    <circle cx="276" cy="302" r="1.1" opacity="0.7"/>
    <circle cx="190" cy="373" r="1.2" opacity="0.65"/>
  </g>

  <g stroke="#142734" stroke-width="2" stroke-linecap="round">
    <path d="M16 382 Q18 365 13 350"/>
    <path d="M28 389 Q30 368 37 354"/>
    <path d="M375 383 Q371 361 377 345"/>
    <path d="M386 392 Q389 369 396 357"/>
  </g>
</svg>