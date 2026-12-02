```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0a0c1f"/>
      <stop offset="0.5" stop-color="#16173a"/>
      <stop offset="1" stop-color="#2a142f"/>
    </linearGradient>
    <radialGradient id="glow" cx="0.5" cy="0.3" r="0.7">
      <stop offset="0" stop-color="#341f56" stop-opacity="0.9"/>
      <stop offset="0.4" stop-color="#1a1240" stop-opacity="0.4"/>
      <stop offset="1" stop-color="#080a1c" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="neonCyan" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#5af7ff"/>
      <stop offset="1" stop-color="#1eb8d8" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="neonMagenta" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#ff4fcf"/>
      <stop offset="1" stop-color="#af20ff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="furA" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#84e0fb"/>
      <stop offset="0.5" stop-color="#6ab3c2"/>
      <stop offset="1" stop-color="#3f5a82"/>
    </linearGradient>
    <linearGradient id="furB" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#ff7ec8"/>
      <stop offset="0.5" stop-color="#c25070"/>
      <stop offset="1" stop-color="#4a1f3a"/>
    </linearGradient>
    <linearGradient id="furC" x1="0.2" y1="0.2" x2="0.8" y2="0.8">
      <stop offset="0" stop-color="#d9f0ff"/>
      <stop offset="0.5" stop-color="#6d94b6"/>
      <stop offset="1" stop-color="#2c3a55"/>
    </linearGradient>
    <linearGradient id="bone" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#c8d6ff"/>
      <stop offset="0.5" stop-color="#9bb3d4"/>
      <stop offset="1" stop-color="#5a6f94"/>
    </linearGradient>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <path d="M0,0 L400,0 L400,400 L0,400 Z" fill="url(#glow)"/>

  <g opacity="0.45">
    <circle cx="120" cy="70" r="60" fill="#2a1a3a" opacity="0.6"/>
    <circle cx="280" cy="90" r="50" fill="#1e1a3a" opacity="0.5"/>
    <circle cx="80" cy="300" r="70" fill="#1a1638" opacity="0.4"/>
    <circle cx="320" cy="290" r="60" fill="#231736" opacity="0.45"/>
  </g>

  <g stroke="#2c3b63" stroke-opacity="0.25" stroke-width="1.5" fill="none">
    <path d="M120,120 Q200,40 280,120"/>
    <path d="M80,200 Q200,120 320,200"/>
    <path d="M60,280 Q200,220 340,280"/>
  </g>

  <g fill="url(#neonCyan)" opacity="0.5">
    <circle cx="115" cy="93" r="32"/>
    <circle cx="286" cy="96" r="28"/>
    <circle cx="104" cy="203" r="14"/>
    <circle cx="295" cy="205" r="12"/>
  </g>
  <g fill="url(#neonMagenta)" opacity="0.55">
    <circle cx="200" cy="60" r="24"/>
    <circle cx="132" cy="140" r="10"/>
    <circle cx="268" cy="142" r="10"/>
  </g>

  <g opacity="0.2">
    <circle cx="115" cy="93" r="48" fill="#5af7ff" opacity="0.25"/>
    <circle cx="286" cy="96" r="44" fill="#ff7ad3" opacity="0.25"/>
    <circle cx="200" cy="60" r="34" fill="#5af7ff" opacity="0.22"/>
  </g>

  <g>
    <path d="M140 100 C 140 60, 260 60, 260 100 L232 200 C 232 250, 168 250, 168 200 Z" fill="url(#furC)" opacity="0.78" stroke="#9ec0e4" stroke-width="2" stroke-linejoin="round"/>
    <path d="M158 100 C 170 130, 230 130, 242 100 L242 100 C 242 120, 158 120, 158 100 Z" fill="#dce8ff" opacity="0.55"/>
  </g>

  <g>
    <path d="M106 160 C 110 100, 165 95, 177 160 C 165 185, 115 185, 106 160 Z" fill="url(#furA)" opacity="0.95"/>
    <path d="M106 160 C 106 130, 177 130, 177 160 L177 160 C 177 170, 106 170, 106 160 Z" fill="#c2e6f7" opacity="0.5"/>
    <path d="M106 160 C 110 100, 130 80, 140 170 Z" fill="#3f5a73" opacity="0.6"/>
    <path d="M177 160 C 173 100, 153 80, 163 170 Z" fill="#3f5a73" opacity="0.6"/>
  </g>

  <g>
    <path d="M223 160 C 227 100, 292 95, 294 160 C 282 185, 235 185, 223 160 Z" fill="url(#furB)" opacity="0.95"/>
    <path d="M223 160 C 223 130, 294 130, 294 160 L294 160 C 294 170, 223 170, 223 160 Z" fill="#ffd3e6" opacity="0.5"/>
    <path d="M223 160 C 227 100, 247 80, 257 170 Z" fill="#4a1f3a" opacity="0.6"/>
    <path d="M294 160 C 290 100, 270 80, 279 170 Z" fill="#4a1f3a" opacity="0.6"/>
  </g>

  <g>
    <path d="M130 260 Q 185 250 250 250 Q 285 300 260 360 Q 200 375 160 360 Q 125 300 130 260 Z" fill="#3c2f4c" opacity="0.95" stroke="#6b5a82" stroke-width="2"/>
    <path d="M155 280 Q 200 260 240 280 Q 255 320 240 350 Q 190 360 160 350 Q 140 320 155 280 Z" fill="#2a2036"/>
    <circle cx="168" cy="290" r="6" fill="#3a4b6a"/>
    <circle cx="212" cy="288" r="6" fill="#3a4b6a"/>
    <circle cx="245" cy="325" r="5" fill="#3a4b6a"/>
    <circle cx="142" cy="325" r="5" fill="#3a4b6a"/>
  </g>

  <g>
    <path d="M128 150 Q 112 150 108 125 Q 100 118 112 115 Q 120 120 116 130 Z" fill="url(#furB)" stroke="#7a2f4a" stroke-width="1.5" opacity="0.95"/>
    <path d="M272 150 Q 288 150 292 125 Q 300 118 288 115 Q 280 120 284 130 Z" fill="url(#furA)" stroke="#2c5a73" stroke-width="1.5" opacity="0.95"/>
    <path d="M120 128 Q 98 138 88 128 Q 100 132 116 130 Z" fill="#d7e8ff" opacity="0.6"/>
    <path d="M280 128 Q 302 138 312 128 Q 300 132 284 130 Z" fill="#ffcee2" opacity="0.6"/>
  </g>

  <g>
    <path d="M165 120 Q 155 80 160 45 Q 175 40 185 80 Q 178 120 188 95 Q 205 52 213 95 Q 190 120 165 120 Z" fill="url(#furC)" stroke="#5a6f94" stroke-width="2" opacity="0.95"/>
    <path d="M170 80 Q 168 55 175 38 Q 172 48 174 58 Z" fill="#7fc2ec" opacity="0.5"/>
    <path d="M210 80 Q 212 55 205 38 Q 208 48 206 58 Z" fill="#7fc2ec" opacity="0.5"/>
  </g>

  <g>
    <path d="M152 145 Q 142 145 138 130 Q 133 127 141 124 Q 147 127 144 137 Z" fill="#3f5a73" stroke="#2c3a50" stroke-width="1.2" opacity="0.95"/>
    <path d="M248 145 Q 258 145 262 130 Q 267 127 259 124 Q 253 127 256 137 Z" fill="#4a1f3a" stroke="#2c1b2f" stroke-width="1.2" opacity="0.95"/>
    <circle cx="143" cy="128" r="1.2" fill="#9bd0ff"/>
    <circle cx="257" cy="128" r="1.2" fill="#ffb9d3"/>
  </g>

  <g>
    <ellipse cx="200" cy="100" rx="22" ry="13" fill="#2a1a3a" opacity="0.35"/>
    <path d="M178 100 Q 178 90 190 90 Q 200 88 210 90 Q 212 100 200 100 Q 188 100 178 100 Z" fill="#ff6fb0" opacity="0.8"/>
    <circle cx="171" cy="89" r="2.2" fill="#9bd0ff" opacity="0.9"/>
    <circle cx="229" cy="89" r="2.2" fill="#ff8fc4" opacity="0.9"/>
  </g>

  <g>
    <line x1="112" y1="135" x2="104" y2="150" stroke="#dde8ff" stroke-width="2.5" stroke-linecap="round" opacity="0.85"/>
    <line x1="104" y1="150" x2="80" y2="168" stroke="#dde8ff" stroke-width="2.5" stroke-linecap="round" opacity="0.85"/>
    <line x1="104" y1="150" x2="85" y2="150" stroke="#dde8ff" stroke-width="2.5" stroke-linecap="round" opacity="0.85"/>
    <line x1="288" y1="135" x2="296" y2="150" stroke="#ffd3e6" stroke-width="2.5" stroke-linecap="round" opacity="0.85"/>
    <line x1="296" y1="150" x2="320" y2="168" stroke="#ffd3e6" stroke-width="2.5" stroke-linecap="round" opacity="0.85"/>
    <line x1="296" y1="150" x2="315" y2="150" stroke="#ffd3e6" stroke-width="2.5" stroke-linecap="round" opacity="0.85"/>
  </g>

  <g>
    <path d="M198 132 C 182 152 174 184 170 214 C 186 216 200 200 200 170 C 204 145 210 138 222 152 C 230 138 232 128 222 122 C 220 140 212 160 202 170 C 200 180 198 182 198 132 Z" fill="url(#furB)" opacity="0.92" stroke="#7a2f4a" stroke-width="2" stroke-linejoin="round"/>
    <path d="M198 132 C 182 152 174 184 170 214 C 186 216 200 200 200 170 C 204 145 210 138 222 152 C 230 138 232 128 222 122 C 220 140 212 160 202 170 C 200 180 198 182 198 132 Z" fill="#ffcae8" opacity="0.35" clip-path="inset(0 round 4px)"/>
  </g>

  <g>
    <g stroke="url(#bone)" stroke-width="5" stroke-linecap="round" fill="none" opacity="0.95">
      <path d="M165 250 Q 140 265 145 300"/>
      <path d="M145 300 Q 150 330 175 347"/>
      <path d="M145 300 Q 120 320 110 340"/>
      <path d="M235 250 Q 260 265 255 300"/>
      <path d="M255 300 Q 250 330 225 347"/>
      <path d="M255 300 Q 280 320 290 340"/>
    </g>
    <g stroke="#c8d6ff" stroke-width="2.5" stroke-linecap="round" stroke-dasharray="6 10" opacity="0.7" fill="none">
      <path d="M165 250 Q 140 265 145 300"/>
      <path d="M235 250 Q 260 265 255 300"/>
    </g>
    <ellipse cx="165" cy="250" rx="4" ry="11" fill="#9bb3d4" opacity="0.9"/>
    <ellipse cx="235" cy="250" rx="4" ry="11" fill="#9bb3d4" opacity="0.9"/>
  </g>

  <g opacity="0.55">
    <circle cx="180" cy="100" r="30" fill="none" stroke="#5af7ff" stroke-width="1.2"/>
    <circle cx="180" cy="100" r="46" fill="none" stroke="#5af7ff" stroke-width="0.8" stroke-opacity="0.6"/>
    <circle cx="180" cy="100" r="62" fill="none" stroke="#5af7ff" stroke-width="0.6" stroke-opacity="0.4"/>
  </g>

  <g>
    <path d="M200 100 L200 40" stroke="#5af7ff" stroke-width="1" stroke-opacity="0.5" stroke-dasharray="3 6"/>
    <circle cx="200" cy="30" r="2" fill="#5af7ff" opacity="0.6"/>
    <line x1="175" y1="60" x2="225" y2="60" stroke="#ff4fcf" stroke-width="0.8" stroke-opacity="0.5" stroke-dasharray="2 4"/>
  </g>

  <g font-family="ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, sans-serif" text-anchor="middle">
    <text x="200" y="388" font-size="12" fill="#7f8fc4" opacity="0.85" letter-spacing="2">CERBERO-PULPO ESPINOSO · spinus cerberus</text>
  </g>
</svg>
```