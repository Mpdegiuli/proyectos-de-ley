<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="38%" r="75%">
      <stop offset="0%" stop-color="#20525a"/>
      <stop offset="55%" stop-color="#102d39"/>
      <stop offset="100%" stop-color="#07151f"/>
    </radialGradient>
    <linearGradient id="body" x1="15%" y1="10%" x2="85%" y2="100%">
      <stop offset="0%" stop-color="#d5fff0"/>
      <stop offset="35%" stop-color="#8fe8d4"/>
      <stop offset="70%" stop-color="#43b8aa"/>
      <stop offset="100%" stop-color="#247887"/>
    </linearGradient>
    <linearGradient id="ear" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e6fff8"/>
      <stop offset="48%" stop-color="#8cebdd"/>
      <stop offset="100%" stop-color="#3e9fa8"/>
    </linearGradient>
    <linearGradient id="tail" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2e8b93"/>
      <stop offset="55%" stop-color="#68dcca"/>
      <stop offset="100%" stop-color="#c6fff0"/>
    </linearGradient>
    <radialGradient id="orb" cx="35%" cy="30%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="45%" stop-color="#b9fff1"/>
      <stop offset="100%" stop-color="#43aeb3"/>
    </radialGradient>
    <filter id="glow" x="-80%" y="-80%" width="260%" height="260%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="soft" x="-30%" y="-80%" width="160%" height="260%">
      <feGaussianBlur stdDeviation="8"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="165" r="145" fill="#4bc7c0" opacity="0.06"/>
  <circle cx="200" cy="165" r="108" fill="none" stroke="#a8fff0" stroke-width="1" opacity="0.12"/>
  <circle cx="200" cy="165" r="176" fill="none" stroke="#a8fff0" stroke-width="1" opacity="0.07"/>

  <g fill="#c8fff4" opacity="0.7">
    <circle cx="58" cy="82" r="1.8"/>
    <circle cx="92" cy="151" r="1.2"/>
    <circle cx="42" cy="235" r="1.6"/>
    <circle cx="78" cy="315" r="1.3"/>
    <circle cx="337" cy="72" r="1.7"/>
    <circle cx="361" cy="125" r="1.1"/>
    <circle cx="350" cy="278" r="1.5"/>
    <circle cx="310" cy="337" r="1.2"/>
    <circle cx="129" cy="42" r="1.1"/>
    <circle cx="271" cy="37" r="1.4"/>
  </g>
  <g fill="#eafffa" opacity="0.85">
    <path d="M88 62l2.5 7 7 2.5-7 2.5-2.5 7-2.5-7-7-2.5 7-2.5z"/>
    <path d="M323 221l2 5.5 5.5 2-5.5 2-2 5.5-2-5.5-5.5-2 5.5-2z"/>
    <path d="M58 185l1.8 5 5 1.8-5 1.8-1.8 5-1.8-5-5-1.8 5-1.8z"/>
  </g>

  <ellipse cx="200" cy="351" rx="112" ry="17" fill="#020a0f" opacity="0.55" filter="url(#soft)"/>

  <path d="M258 247C326 271 365 222 345 176C332 146 299 144 300 168C301 190 327 185 331 161"
        fill="none" stroke="#143f4c" stroke-width="25" stroke-linecap="round" opacity="0.55"/>
  <path d="M258 244C326 268 365 219 345 173C332 143 299 141 300 165C301 187 327 182 331 158"
        fill="none" stroke="url(#tail)" stroke-width="19" stroke-linecap="round"/>
  <path d="M268 241C328 262 355 215 339 178C329 156 307 153 306 168"
        fill="none" stroke="#e3fff8" stroke-width="4" stroke-linecap="round" opacity="0.45"/>
  <path d="M331 138C335 150 343 154 356 158C343 162 335 170 331 182C327 170 319 162 306 158C319 154 327 150 331 138Z"
        fill="#ffe39a" filter="url(#glow)"/>
  <circle cx="331" cy="158" r="6" fill="#fff8d8" filter="url(#glow)"/>

  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M157 270C137 292 126 316 132 330" stroke="#256f7c" stroke-width="21"/>
    <path d="M243 270C263 292 274 316 268 330" stroke="#256f7c" stroke-width="21"/>
  </g>
  <ellipse cx="132" cy="332" rx="14" ry="8" fill="#327f88"/>
  <ellipse cx="268" cy="332" rx="14" ry="8" fill="#327f88"/>

  <ellipse cx="200" cy="245" rx="78" ry="62" fill="url(#body)"/>
  <ellipse cx="200" cy="261" rx="47" ry="37" fill="#effff9" opacity="0.33"/>
  <path d="M145 224C157 209 173 202 190 201" fill="none" stroke="#effff9" stroke-width="5" stroke-linecap="round" opacity="0.32"/>

  <g fill="#247b87" opacity="0.42">
    <circle cx="145" cy="243" r="5"/>
    <circle cx="160" cy="214" r="3.5"/>
    <circle cx="251" cy="226" r="4.5"/>
    <circle cx="265" cy="253" r="3"/>
    <circle cx="233" cy="285" r="4"/>
  </g>
  <g fill="#eafff8" opacity="0.6">
    <circle cx="143" cy="240" r="1.5"/>
    <circle cx="158" cy="211" r="1.2"/>
    <circle cx="249" cy="223" r="1.4"/>
    <circle cx="263" cy="250" r="1"/>
    <circle cx="231" cy="282" r="1.3"/>
  </g>

  <g fill="none" stroke="url(#body)" stroke-width="22" stroke-linecap="round" stroke-linejoin="round">
    <path d="M164 276C146 298 143 324 155 337C162 345 177 342 180 335"/>
    <path d="M236 276C254 298 257 324 245 337C238 345 223 342 220 335"/>
  </g>
  <ellipse cx="164" cy="339" rx="17" ry="9" fill="#8fe8d4"/>
  <ellipse cx="236" cy="339" rx="17" ry="9" fill="#8fe8d4"/>
  <path d="M154 340l3-4m5 5l3-5m55 4l3-4m5 5l3-5" stroke="#3c9f9f" stroke-width="1.5" stroke-linecap="round" opacity="0.7"/>

  <path d="M161 139C121 126 98 88 112 55C126 23 169 41 180 76C187 97 182 121 176 134Z"
        fill="url(#ear)" stroke="#a8f5e4" stroke-width="2"/>
  <path d="M239 139C279 126 302 88 288 55C274 23 231 41 220 76C213 97 218 121 224 134Z"
        fill="url(#ear)" stroke="#a8f5e4" stroke-width="2"/>
  <path d="M150 121C128 108 117 84 124 63C132 45 153 49 165 70C173 85 170 106 165 119"
        fill="none" stroke="#effff9" stroke-width="2.5" stroke-linecap="round" opacity="0.5"/>
  <path d="M250 121C272 108 283 84 276 63C268 45 247 49 235 70C227 85 230 106 235 119"
        fill="none" stroke="#effff9" stroke-width="2.5" stroke-linecap="round" opacity="0.5"/>
  <path d="M137 93l15 13m111-13l-15 13" stroke="#effff9" stroke-width="1.5" stroke-linecap="round" opacity="0.35"/>

  <path d="M200 124C197 98 204 75 221 63C239 50 260 62 259 78C258 91 245 96 238 87C232 79 238 69 245 72"
        fill="none" stroke="#8a5f34" stroke-width="10" stroke-linecap="round" opacity="0.25"/>
  <path d="M200 121C197 95 204 72 221 60C239 47 260 59 259 75C258 88 245 93 238 84C232 76 238 66 245 69"
        fill="none" stroke="#ffd77a" stroke-width="7" stroke-linecap="round"/>
  <path d="M200 113C200 91 208 72 222 63" fill="none" stroke="#fff4c4" stroke-width="2" stroke-linecap="round" opacity="0.8"/>

  <ellipse cx="200" cy="160" rx="53" ry="47" fill="url(#body)"/>
  <path d="M157 143C168 126 184 119 200 119" fill="none" stroke="#effff9" stroke-width="5" stroke-linecap="round" opacity="0.3"/>

  <path d="M200 125l5 8-5 8-5-8z" fill="#ffe39a" opacity="0.95" filter="url(#glow)"/>
  <circle cx="179" cy="155" r="10" fill="#082932"/>
  <circle cx="221" cy="155" r="10" fill="#082932"/>
  <circle cx="176" cy="151" r="3.4" fill="#ffffff"/>
  <circle cx="218" cy="151" r="3.4" fill="#ffffff"/>
  <circle cx="182" cy="159" r="1.4" fill="#8ee7dc"/>
  <circle cx="224" cy="159" r="1.4" fill="#8ee7dc"/>

  <ellipse cx="164" cy="176" rx="9" ry="6" fill="#ff9ecb" opacity="0.55"/>
  <ellipse cx="236" cy="176" rx="9" ry="6" fill="#ff9ecb" opacity="0.55"/>
  <ellipse cx="200" cy="182" rx="23" ry="16" fill="#effff9" opacity="0.72"/>
  <path d="M194 174Q200 169 206 174Q200 183 194 174Z" fill="#16515e"/>
  <path d="M200 181Q195 188 189 184M200 181Q205 188 211 184" fill="none" stroke="#16515e" stroke-width="1.8" stroke-linecap="round"/>

  <g opacity="0.8">
    <circle cx="75" cy="260" r="7" fill="url(#orb)" filter="url(#glow)"/>
    <circle cx="321" cy="102" r="4.5" fill="url(#orb)" filter="url(#glow)"/>
    <circle cx="104" cy="350" r="3.5" fill="#a8fff0" opacity="0.6"/>
    <circle cx="289" cy="365" r="2.5" fill="#a8fff0" opacity="0.5"/>
  </g>
  <path d="M74 246l1.5 4 4 1.5-4 1.5-1.5 4-1.5-4-4-1.5 4-1.5z" fill="#d9fff7" opacity="0.75"/>
</svg>