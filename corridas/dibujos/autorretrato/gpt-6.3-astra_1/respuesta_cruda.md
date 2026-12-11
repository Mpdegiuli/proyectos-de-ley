<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <linearGradient id="sky" x2=".3" y2="1">
    <stop stop-color="#101c35"/>
    <stop offset="1" stop-color="#24465c"/>
  </linearGradient>
  <linearGradient id="sun" x2=".2" y2="1">
    <stop stop-color="#ffcf79"/>
    <stop offset=".6" stop-color="#f68b62"/>
    <stop offset="1" stop-color="#d65058"/>
  </linearGradient>
  <linearGradient id="shell" x1=".2" y1="0" x2=".8" y2="1">
    <stop stop-color="#fff9df"/>
    <stop offset=".55" stop-color="#f3e9d0"/>
    <stop offset="1" stop-color="#a5bfc1"/>
  </linearGradient>
  <linearGradient id="glass" x1=".1" y1="0" x2=".8" y2="1">
    <stop stop-color="#294d60"/>
    <stop offset=".5" stop-color="#122d42"/>
    <stop offset="1" stop-color="#091b30"/>
  </linearGradient>
  <linearGradient id="coat" x2=".7" y2="1">
    <stop stop-color="#60d6c8"/>
    <stop offset="1" stop-color="#197c83"/>
  </linearGradient>
  <radialGradient id="light">
    <stop stop-color="#7affdf" stop-opacity=".3"/>
    <stop offset="1" stop-color="#7affdf" stop-opacity="0"/>
  </radialGradient>
  <pattern id="dots" width="5" height="5" patternUnits="userSpaceOnUse">
    <circle cx="1" cy="1" r=".7" fill="#502c43" opacity=".23"/>
  </pattern>
  <clipPath id="disc">
    <circle cx="200" cy="194" r="157"/>
  </clipPath>
  <path id="star" d="M0-12Q1-2 10 0Q1 2 0 12Q-1 2-10 0Q-1-2 0-12Z"/>
</defs>
<rect width="400" height="400" fill="url(#sky)"/>
<circle cx="200" cy="194" r="168" fill="none" stroke="#ffdc9f" stroke-width=".8" opacity=".35"/>
<circle cx="200" cy="194" r="157" fill="url(#sun)"/>
<g clip-path="url(#disc)">
  <path d="M0 208H400V400H0Z" fill="url(#dots)"/>
  <path d="M25 237H375M25 249H375M25 263H375M25 279H375M25 297H375M25 317H375" stroke="#192b42" stroke-width="3" opacity=".26"/>
</g>
<g fill="#ffe7ae">
  <use href="#star" x="44" y="75"/>
  <use href="#star" transform="translate(359 109) scale(.7)"/>
  <use href="#star" transform="translate(36 294) scale(.6)"/>
  <use href="#star" transform="translate(329 325) scale(.8)"/>
  <circle cx="82" cy="37" r="1.6"/>
  <circle cx="19" cy="128" r="1.2"/>
  <circle cx="374" cy="205" r="1.8"/>
  <circle cx="342" cy="44" r="1.4"/>
  <circle cx="148" cy="15" r="1.2"/>
  <circle cx="28" cy="344" r="1.8"/>
  <circle cx="374" cy="302" r="1.2"/>
  <circle cx="57" cy="111" r="1.3"/>
</g>
<g fill="none" stroke="#ffefc8" stroke-width="1.2" opacity=".7">
  <ellipse cx="200" cy="194" rx="203" ry="63" transform="rotate(-25 200 194)"/>
</g>
<circle cx="348" cy="88" r="5" fill="#ffefc8"/>
<g stroke="#11263a" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
  <path d="M213 89Q216 48 253 37" fill="none" stroke-width="9"/>
  <path d="M213 89Q216 48 253 37" fill="none" stroke="#b5d2ca" stroke-width="3"/>
  <circle cx="258" cy="35" r="13" fill="#f26b52"/>
  <circle cx="254" cy="31" r="4" fill="#ffdc99" stroke="none"/>
  <path d="M53 409Q60 345 109 326L165 306H235L291 326Q340 345 347 409" fill="url(#coat)"/>
  <path d="M53 409Q60 349 107 329L126 349Q96 363 94 409M347 409Q340 349 293 329L274 349Q304 363 306 409" fill="url(#shell)"/>
  <path d="M107 329L151 309L200 350L249 309L293 329L263 364L227 349L200 378L173 349L137 364Z" fill="#257680"/>
  <path d="M157 280H243V325Q200 360 157 325Z" fill="#18394a"/>
  <path d="M163 302Q200 319 237 302M163 314Q200 331 237 314" fill="none" stroke="#547e84" stroke-width="3"/>
  <path d="M120 312Q126 297 148 295Q200 324 252 295Q274 297 280 312Q263 343 200 350Q137 343 120 312Z" fill="url(#shell)"/>
  <path d="M135 315Q200 355 265 315" fill="none" stroke="#91aeb1" stroke-width="3"/>
  <path d="M200 351V407" fill="none"/>
  <path d="M212 365V403" fill="none" stroke="#8ae0cd" stroke-width="2"/>
  <rect x="241" y="368" width="46" height="21" rx="7" fill="#12394a" stroke-width="3"/>
  <circle cx="252" cy="378.5" r="3.5" fill="#ffad67" stroke="none"/>
  <path d="M262 379H277" stroke="#8ce9d4" stroke-width="3"/>
  <g fill="#638d96">
    <rect x="48" y="158" width="49" height="91" rx="22"/>
    <rect x="303" y="158" width="49" height="91" rx="22"/>
  </g>
  <rect x="54" y="166" width="24" height="74" rx="12" fill="#f4e6c8" stroke-width="3"/>
  <rect x="322" y="166" width="24" height="74" rx="12" fill="#f4e6c8" stroke-width="3"/>
  <path d="M62 187V215M338 187V215" stroke="#e88058" stroke-width="5"/>
  <path d="M200 69C110 69 70 119 70 198C70 269 112 309 200 309S330 269 330 198C330 119 290 69 200 69Z" fill="url(#shell)"/>
  <path d="M79 224Q92 299 200 300Q308 299 321 224Q304 277 200 278Q96 277 79 224Z" fill="#91afb2" stroke="none"/>
  <path d="M101 132Q122 91 182 84" fill="none" stroke="#fffdf0" stroke-width="7"/>
  <path d="M200 108C124 108 88 139 88 201C88 255 125 278 200 278S312 255 312 201C312 139 276 108 200 108Z" fill="#719398" stroke-width="4"/>
  <path d="M200 116C127 116 96 146 96 201C96 249 130 270 200 270S304 249 304 201C304 146 273 116 200 116Z" fill="url(#glass)" stroke-width="4"/>
  <path d="M114 165Q132 128 198 127Q231 127 253 137Q162 131 114 191Z" fill="#86c4c7" opacity=".12" stroke="none"/>
  <path d="M118 163Q133 140 165 135" fill="none" stroke="#6595a2" stroke-width="4"/>
  <path d="M181 133L190 132" stroke="#6595a2" stroke-width="4"/>
  <path d="M174 290H226" stroke="#486d79" stroke-width="4"/>
  <path d="M187 290H213" stroke="#b0f1da" stroke-width="2"/>
</g>
<g fill="url(#light)">
  <circle cx="153" cy="194" r="46"/>
  <circle cx="247" cy="194" r="46"/>
  <ellipse cx="200" cy="231" rx="43" ry="24"/>
</g>
<g fill="#a3ffe3">
  <rect x="142" y="172" width="22" height="42" rx="11"/>
  <rect x="236" y="172" width="22" height="42" rx="11"/>
</g>
<g fill="#effff2">
  <ellipse cx="150" cy="182" rx="4" ry="5"/>
  <ellipse cx="244" cy="182" rx="4" ry="5"/>
</g>
<path d="M178 226Q200 250 222 226" fill="none" stroke="#a3ffe3" stroke-width="6" stroke-linecap="round"/>
<g stroke="#ff9c84" stroke-width="3.5" stroke-linecap="round" opacity=".85">
  <path d="M122 220L126 214M131 223L135 217M265 217L269 223M274 214L278 220"/>
</g>
<g fill="#fff6da">
  <use href="#star" transform="translate(282 157) scale(.65)"/>
  <use href="#star" transform="translate(271 146) scale(.28)"/>
</g>
<g transform="translate(149 381)" fill="none" stroke="#f3eed1" stroke-width="2.7" stroke-linecap="round" stroke-linejoin="round">
  <path d="M-13-7L-21 0L-13 7M13-7L21 0L13 7M4-10L-4 10"/>
</g>
</svg>