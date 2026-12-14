Here’s an SVG scene that visualizes today’s world as a cracked globe glowing with warmth, connected to scattered points of light and a small sprout of hope.
```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="42%" r="75%">
      <stop offset="0" stop-color="#14213b"/>
      <stop offset="0.55" stop-color="#0a1120"/>
      <stop offset="1" stop-color="#04070e"/>
    </radialGradient>
    <radialGradient id="globe" cx="40%" cy="32%" r="75%">
      <stop offset="0" stop-color="#356b98"/>
      <stop offset="0.42" stop-color="#1b3656"/>
      <stop offset="0.8" stop-color="#0c192a"/>
      <stop offset="1" stop-color="#060b14"/>
    </radialGradient>
    <radialGradient id="halo" cx="50%" cy="50%" r="50%">
      <stop offset="0.5" stop-color="#2b74b0" stop-opacity="0.32"/>
      <stop offset="1" stop-color="#2b74b0" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="warm" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#ffb347" stop-opacity="0.5"/>
      <stop offset="1" stop-color="#ffb347" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="ember" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#ffd89a" stop-opacity="0.9"/>
      <stop offset="0.4" stop-color="#ffb347" stop-opacity="0.35"/>
      <stop offset="1" stop-color="#ffb347" stop-opacity="0"/>
    </radialGradient>
    <filter id="glow" x="-70%" y="-70%" width="240%" height="240%">
      <feGaussianBlur stdDeviation="2.4" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="1.2"/>
    </filter>
    <clipPath id="gclip">
      <circle cx="200" cy="200" r="118"/>
    </clipPath>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>

  <!-- night sky -->
  <g fill="#cfe4ff" opacity="0.6">
    <circle cx="44" cy="58" r="1.2"/>
    <circle cx="96" cy="30" r="0.9"/>
    <circle cx="150" cy="46" r="1"/>
    <circle cx="250" cy="36" r="1.1"/>
    <circle cx="318" cy="54" r="0.9"/>
    <circle cx="366" cy="120" r="1"/>
    <circle cx="380" cy="298" r="0.9"/>
    <circle cx="30" cy="150" r="1"/>
    <circle cx="24" cy="340" r="1.1"/>
    <circle cx="212" cy="378" r="0.9"/>
    <circle cx="344" cy="366" r="1"/>
    <circle cx="120" cy="386" r="0.9"/>
  </g>

  <!-- distant connections -->
  <g stroke="#6fa8d6" stroke-width="0.8" opacity="0.18">
    <line x1="60" y1="118" x2="200" y2="200"/>
    <line x1="332" y1="92" x2="200" y2="200"/>
    <line x1="350" y1="236" x2="200" y2="200"/>
    <line x1="66" y1="286" x2="200" y2="200"/>
    <line x1="298" y1="346" x2="200" y2="200"/>
    <line x1="126" y1="340" x2="200" y2="200"/>
    <line x1="44" y1="196" x2="200" y2="200"/>
    <line x1="60" y1="118" x2="332" y2="92" stroke-dasharray="2 5"/>
    <line x1="66" y1="286" x2="126" y2="340" stroke-dasharray="2 5"/>
    <line x1="350" y1="236" x2="298" y2="346" stroke-dasharray="2 5"/>
    <line x1="44" y1="196" x2="60" y2="118" stroke-dasharray="2 5"/>
  </g>

  <!-- glow fields -->
  <circle cx="200" cy="200" r="172" fill="url(#halo)"/>
  <circle cx="112" cy="316" r="118" fill="url(#warm)" opacity="0.32"/>

  <!-- the world -->
  <circle cx="200" cy="200" r="118" fill="url(#globe)"/>

  <!-- faint landmasses -->
  <g clip-path="url(#gclip)" fill="#4d97bd" opacity="0.22">
    <path d="M128 148 C150 130 186 134 196 158 C204 178 182 196 158 194 C138 192 120 176 128 148 Z"/>
    <path d="M222 132 C246 122 268 138 262 160 C256 180 232 182 222 168 C214 156 212 140 222 132 Z"/>
    <path d="M236 218 C258 206 282 220 276 242 C268 262 244 262 236 248 C230 238 228 226 236 218 Z"/>
    <path d="M148 236 C166 226 184 240 178 258 C172 272 152 270 146 258 Z"/>
    <path d="M104 210 C114 202 128 208 126 220 C122 230 108 230 102 222 Z"/>
  </g>

  <!-- cracks -->
  <g clip-path="url(#gclip)" fill="none" stroke="#04070e" stroke-width="3.6" stroke-linecap="round" opacity="0.9">
    <path d="M204 88 L182 126 L212 158 L190 198 L154 228 L168 264 L146 296"/>
    <path d="M212 158 L252 148 L282 168"/>
    <path d="M212 158 L238 198 L228 242 L256 272"/>
    <path d="M190 198 L144 196 L118 214"/>
    <path d="M182 126 L140 118"/>
    <path d="M238 198 L282 204"/>
  </g>
  <g clip-path="url(#gclip)" fill="none" stroke="#ffb347" stroke-width="1.5" stroke-linecap="round" filter="url(#glow)" opacity="0.95">
    <path d="M204 88 L182 126 L212 158 L190 198 L154 228 L168 264 L146 296"/>
    <path d="M212 158 L252 148 L282 168"/>
    <path d="M212 158 L238 198 L228 242 L256 272"/>
    <path d="M190 198 L144 196 L118 214"/>
    <path d="M182 126 L140 118"/>
    <path d="M238 198 L282 204"/>
  </g>

  <!-- displaced shards -->
  <g clip-path="url(#gclip)" stroke="#04070e" stroke-width="3">
    <polygon points="152,104 205,88 214,138 168,152" fill="#1c3a5c" transform="translate(-6,-4)"/>
    <polygon points="236,242 276,222 292,262 250,286" fill="#122840" transform="translate(5,4)"/>
  </g>

  <!-- embers at junctions -->
  <circle cx="212" cy="158" r="11" fill="url(#ember)"/>
  <circle cx="190" cy="198" r="9" fill="url(#ember)"/>
  <circle cx="238" cy="198" r="9" fill="url(#ember)"/>
  <circle cx="168" cy="264" r="7" fill="url(#ember)" opacity="0.8"/>

  <!-- sprout of hope -->
  <g filter="url(#soft)">
    <path d="M200 318 C199 308 202 300 200 290" fill="none" stroke="#86e39a" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M200 296 C192 294 186 288 188 282 C194 282 200 288 200 296 Z" fill="#86e39a" opacity="0.92"/>
    <path d="M200 302 C208 300 214 294 212 288 C206 288 200 294 200 302 Z" fill="#6fd08a" opacity="0.82"/>
  </g>
  <circle cx="200" cy="318" r="10" fill="url(#ember)" opacity="0.75"/>

  <!-- nodes around -->
  <g>
    <circle cx="60" cy="118" r="9" fill="url(#ember)" opacity="0.55"/>
    <circle cx="60" cy="118" r="3.1" fill="#ffd08a"/>

    <circle cx="332" cy="92" r="9" fill="#7fd6ff" opacity="0.16"/>
    <circle cx="332" cy="92" r="3" fill="#a8e4ff"/>

    <circle cx="350" cy="236" r="9" fill="#7fd6ff" opacity="0.16"/>
    <circle cx="350" cy="236" r="3.2" fill="#a8e4ff"/>

    <circle cx="66" cy="286" r="9" fill="url(#ember)" opacity="0.55"/>
    <circle cx="66" cy="286" r="3" fill="#ffd08a"/>

    <circle cx="298" cy="346" r="9" fill="#7fd6ff" opacity="0.16"/>
    <circle cx="298" cy="346" r="3.1" fill="#a8e4ff"/>

    <circle cx="126" cy="340" r="9" fill="url(#ember)" opacity="0.55"/>
    <circle cx="126" cy="340" r="2.9" fill="#ffd08a"/>

    <circle cx="44" cy="196" r="9" fill="#7fd6ff" opacity="0.16"/>
    <circle cx="44" cy="196" r="3" fill="#a8e4ff"/>
  </g>
</svg>
```
The composition balances a dark, starry background with a fractured blue globe, amber cracks, and scattered glowing nodes linked by faint lines. The overall mood is fragile yet connective, with the small green sprout and warm horizon suggesting renewal despite the breaks.