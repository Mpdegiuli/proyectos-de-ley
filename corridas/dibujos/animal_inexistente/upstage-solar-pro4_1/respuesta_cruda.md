```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <defs>
    <linearGradient id="sky" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffe9c7"/>
      <stop offset="100%" stop-color="#ffd29b"/>
    </linearGradient>
    <linearGradient id="body" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffb347"/>
      <stop offset="60%" stop-color="#ff7b00"/>
      <stop offset="100%" stop-color="#c2410c"/>
    </linearGradient>
    <linearGradient id="belly" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fff4e6"/>
      <stop offset="100%" stop-color="#f3c27a"/>
    </linearGradient>
    <radialGradient id="eyeG" cx="50%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#d6e0f5"/>
    </radialGradient>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>
  
  <path d="M0 330 Q 100 305 200 320 T 400 320 L 400 400 0 400 Z" fill="#f6dda0" opacity="0.7"/>
  
  <g fill="#a8c5f5" opacity="0.45">
    <circle cx="90" cy="55" r="9"/>
    <circle cx="150" cy="40" r="6"/>
    <circle cx="220" cy="65" r="5"/>
    <circle cx="310" cy="50" r="8"/>
    <circle cx="360" cy="75" r="4"/>
  </g>

  <g fill="#1b4d6a" opacity="0.35">
    <circle cx="60" cy="380" r="3"/>
    <circle cx="160" cy="390" r="3"/>
    <circle cx="270" cy="380" r="3"/>
    <circle cx="340" cy="390" r="3"/>
  </g>

  <g style="transform-box: fill-box; transform-origin: center;">
    <path d="M150 330 Q 125 295 110 260 Q 108 238 120 222 Q 155 208 190 265 L 175 330 Z"
          fill="#5fb3b3" opacity="0.9">
      <animateTransform attributeName="transform" type="rotate" 
                        values="-4 170 295; 4 170 295; -4 170 295" 
                        dur="6s" repeatCount="indefinite" calcMode="spline" 
                        keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1; 0.45 0 0.55 1"/>
    </path>
    <path d="M215 330 Q 220 295 235 255 Q 252 224 265 212 Q 300 202 320 260 L 300 330 Z"
          fill="#5fb3b3" opacity="0.9">
      <animateTransform attributeName="transform" type="rotate" 
                        values="4 260 292; -4 260 292; 4 260 292" 
                        dur="6.5s" repeatCount="indefinite" calcMode="spline" 
                        keyTimes="0;0.5;1" keySplines="0.45 0 0.55 1; 0.45 0 0.55 1"/>
    </path>
  </g>

  <g style="transform-box: fill-box; transform-origin: center;">
    <circle cx="135" cy="330" r="4" fill="#5fb3b3"/>
    <animateTransform attributeName="transform" type="rotate" 
                      values="-8 170 295; 6 170 295; -8 170 295" 
                      dur="3.2s" repeatCount="indefinite" calcMode="spline" 
                      keyTimes="0;0.4;1" keySplines="0.4 0 0.6 1; 0.3 0 0.7 1"/>
  </g>
  <g style="transform-box: fill-box; transform-origin: center;">
    <circle cx="330" cy="330" r="4" fill="#5fb3b3"/>
    <animateTransform attributeName="transform" type="rotate" 
                      values="6 265 292; -8 265 292; 6 265 292" 
                      dur="3.4s" repeatCount="indefinite" calcMode="spline" 
                      keyTimes="0;0.4;1" keySplines="0.4 0 0.6 1; 0.3 0 0.7 1"/>
  </g>

  <ellipse cx="200" cy="270" rx="80" ry="62" fill="url(#body)"/>
  <path d="M150 255 Q 160 305 200 320 Q 240 305 250 255 Q 235 265 200 265 Q 165 265 150 255 Z"
        fill="url(#belly)"/>
  <path d="M150 248 Q 178 241 200 243 Q 222 241 250 248" fill="none" stroke="#e0b185" stroke-width="1.5" opacity="0.6"/>
  <path d="M150 285 Q 178 295 200 297 Q 222 295 250 285" fill="none" stroke="#e0b185" stroke-width="1.5" opacity="0.6"/>
  <path d="M150 320 C 160 310 180 310 200 312 C 220 310 240 310 250 320 L 250 326 C 240 315 220 315 200 317 C 180 315 160 315 150 326 Z"
        fill="#e0b185" opacity="0.5"/>

  <path d="M125 220 Q 132 192 165 186 Q 200 184 232 191 Q 265 186 270 220 L 238 225 Q 215 208 200 206 Q 185 208 162 225 Z"
        fill="url(#body)"/>
  <path d="M125 218 Q 160 195 200 192 Q 240 195 275 218" fill="none" stroke="#fff4e6" stroke-width="1.5" opacity="0.4"/>
  <path d="M200 182 L 200 202" stroke="#c2410c" stroke-width="2" opacity="0.5"/>
  
  <g opacity="0.55">
    <path d="M135 188 Q 160 172 200 176 Q 240 172 265 188" fill="none" stroke="#c97f3b" stroke-width="3" stroke-linecap="round"/>
    <path d="M150 178 q 6 -4 10 0" fill="none" stroke="#c97f3b" stroke-width="2" stroke-linecap="round"/>
    <path d="M200 176 q 6 -4 10 0" fill="none" stroke="#c97f3b" stroke-width="2" stroke-linecap="round"/>
    <path d="M250 178 q 6 -4 10 0" fill="none" stroke="#c97f3b" stroke-width="2" stroke-linecap="round"/>
  </g>

  <circle cx="165" cy="238" r="12" fill="url(#eyeG)"/>
  <circle cx="235" cy="238" r="12" fill="url(#eyeG)"/>
  <path d="M150 230 Q 165 222 180 230 Q 167 228 150 230 Z" fill="#1b1b22" opacity="0.5"/>
  <path d="M220 230 Q 235 222 250 230 Q 233 228 220 230 Z" fill="#1b1b22" opacity="0.5"/>
  <circle cx="165" cy="238" r="6" fill="#0d0d12"/>
  <circle cx="235" cy="238" r="6" fill="#0d0d12"/>
  <circle cx="162" cy="235" r="2" fill="#fff4e6" opacity="0.85"/>
  <circle cx="232" cy="235" r="2" fill="#fff4e6" opacity="0.85"/>

  <path d="M152 268 Q 165 278 200 275 Q 235 278 248 268 Q 235 285 200 285 Q 165 285 152 268 Z" fill="#0d0d12"/>
  <path d="M172 267 Q 188 289 200 283" fill="none" stroke="#f4f1f2" stroke-width="3" stroke-linecap="round"/>
  <path d="M228 267 Q 212 289 200 283" fill="none" stroke="#f4f1f2" stroke-width="3" stroke-linecap="round"/>

  <path d="M180 244 Q 196 268 200 290 Q 204 268 220 244 Q 204 252 200 254 Q 196 252 180 244 Z" fill="#0d0d12"/>
  <path d="M173 244 l 4 -2 l 4 2 z" fill="#f4f1f2"/>
  <path d="M200 228 Q 200 215 197 206" stroke="#4a2d1b" stroke-width="4.5" stroke-linecap="round" fill="none"/>
  <path d="M200 206 q -4 6 -2 12" stroke="#4a2d1b" stroke-width="4.5" stroke-linecap="round" fill="none"/>
  <path d="M212 228 Q 212 215 212 206" stroke="#4a2d1b" stroke-width="4.5" stroke-linecap="round" fill="none"/>

  <g>
    <circle cx="200" cy="292" r="9" fill="none" stroke="#2f2f35" stroke-width="2.5"/>
    <path d="M192 292 l -4 3" stroke="#2f2f35" stroke-width="2" stroke-linecap="round"/>
    <path d="M200 292 l 0 -5" stroke="#2f2f35" stroke-width="2" stroke-linecap="round"/>
    <path d="M208 292 l 4 3" stroke="#2f2f35" stroke-width="2" stroke-linecap="round"/>
  </g>
  <ellipse cx="200" cy="206" rx="14" ry="10" fill="#c94a3a" opacity="0.85"/>
  <path d="M194 204 l 12 -3" stroke="#f4f1f2" stroke-width="2.5" stroke-linecap="round"/>
  <g fill="#f4f1f2">
    <circle cx="202" cy="188" r="2.5"/>
    <circle cx="210" cy="188" r="2.5"/>
    <line x1="200" y1="178" x2="200" y2="185" stroke="#f4f1f2" stroke-width="2.5" stroke-linecap="round"/>
    <line x1="204" y1="178" x2="204" y2="185" stroke="#f4f1f2" stroke-width="2.5" stroke-linecap="round"/>
    <line x1="208" y1="178" x2="208" y2="185" stroke="#f4f1f2" stroke-width="2.5" stroke-linecap="round"/>
  </g>

  <path d="M162 246 q 4 -6 9 -4 t 9 4" stroke="#0d0d12" stroke-width="1.5" fill="none" stroke-linecap="round" opacity="0.7"/>
  <path d="M238 246 q -4 -6 -9 -4 t -9 4" stroke="#0d0d12" stroke-width="1.5" fill="none" stroke-linecap="round" opacity="0.7"/>

  <circle cx="200" cy="306" r="22" fill="#fcc9a0" opacity="0.5"/>
  <circle cx="200" cy="306" r="14" fill="#fcb085" opacity="0.5"/>
  <g stroke="#fcc9a0" stroke-width="1.5" opacity="0.5" stroke-linecap="round">
    <path d="M200 304 l -16 -16"/>
    <path d="M200 304 l 16 -16"/>
    <path d="M200 304 l -22 4"/>
    <path d="M200 304 l 22 4"/>
    <path d="M200 304 l 0 -20"/>
  </g>
  <g stroke="#fcb085" stroke-width="2" opacity="0.6" stroke-linecap="round">
    <path d="M200 296 l -10 -10"/>
    <path d="M200 296 l 10 -10"/>
    <path d="M200 296 l 0 -14"/>
  </g>
</svg>
```