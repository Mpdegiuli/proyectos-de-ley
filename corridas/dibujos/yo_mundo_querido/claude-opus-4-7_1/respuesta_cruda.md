```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="sky" cx="50%" cy="30%" r="80%">
      <stop offset="0%" stop-color="#ffd89b"/>
      <stop offset="50%" stop-color="#f6a6b2"/>
      <stop offset="100%" stop-color="#6a5acd"/>
    </radialGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#7cb342"/>
      <stop offset="100%" stop-color="#2e5e2e"/>
    </linearGradient>
    <radialGradient id="sun" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff9c4"/>
      <stop offset="60%" stop-color="#ffd54f"/>
      <stop offset="100%" stop-color="#ffb300" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4fc3f7"/>
      <stop offset="100%" stop-color="#1565c0"/>
    </linearGradient>
  </defs>

  <!-- Cielo -->
  <rect width="400" height="400" fill="url(#sky)"/>

  <!-- Sol -->
  <circle cx="300" cy="110" r="70" fill="url(#sun)"/>
  <circle cx="300" cy="110" r="32" fill="#fff59d"/>

  <!-- Estrellas tenues -->
  <g fill="#fff" opacity="0.7">
    <circle cx="40" cy="40" r="1.2"/>
    <circle cx="80" cy="25" r="0.8"/>
    <circle cx="130" cy="55" r="1"/>
    <circle cx="370" cy="30" r="1"/>
    <circle cx="20" cy="90" r="0.9"/>
  </g>

  <!-- Montañas lejanas -->
  <polygon points="0,230 70,150 130,200 200,130 270,210 340,160 400,220 400,260 0,260" fill="#6a7fb0" opacity="0.7"/>
  <polygon points="0,250 60,200 140,240 220,190 300,240 400,210 400,280 0,280" fill="#4a5f90" opacity="0.8"/>

  <!-- Mar -->
  <rect y="255" width="400" height="30" fill="url(#sea)"/>
  <path d="M0,260 Q50,255 100,260 T200,260 T300,260 T400,260" stroke="#fff" stroke-width="1" fill="none" opacity="0.5"/>

  <!-- Suelo verde -->
  <path d="M0,285 Q200,270 400,285 L400,400 L0,400 Z" fill="url(#ground)"/>

  <!-- Camino -->
  <path d="M200,400 Q210,360 200,330 Q190,310 200,290" stroke="#d2b48c" stroke-width="18" fill="none" stroke-linecap="round"/>

  <!-- Árbol izquierdo -->
  <rect x="68" y="300" width="10" height="35" fill="#5d4037"/>
  <circle cx="73" cy="295" r="22" fill="#388e3c"/>
  <circle cx="60" cy="300" r="15" fill="#43a047"/>
  <circle cx="85" cy="298" r="16" fill="#2e7d32"/>

  <!-- Árbol derecho -->
  <rect x="330" y="305" width="12" height="40" fill="#5d4037"/>
  <circle cx="336" cy="298" r="26" fill="#388e3c"/>
  <circle cx="320" cy="302" r="18" fill="#43a047"/>
  <circle cx="352" cy="300" r="18" fill="#2e7d32"/>

  <!-- Flores -->
  <g>
    <circle cx="120" cy="360" r="3" fill="#e91e63"/>
    <circle cx="140" cy="370" r="3" fill="#ffeb3b"/>
    <circle cx="160" cy="355" r="3" fill="#fff"/>
    <circle cx="260" cy="365" r="3" fill="#e91e63"/>
    <circle cx="280" cy="355" r="3" fill="#ba68c8"/>
    <circle cx="300" cy="370" r="3" fill="#ffeb3b"/>
    <circle cx="50" cy="370" r="3" fill="#fff"/>
    <circle cx="370" cy="360" r="3" fill="#e91e63"/>
  </g>

  <!-- Yo (figura) -->
  <g>
    <!-- sombra -->
    <ellipse cx="200" cy="385" rx="22" ry="4" fill="#000" opacity="0.2"/>
    <!-- piernas -->
    <rect x="190" y="340" width="7" height="42" fill="#1a237e" rx="2"/>
    <rect x="203" y="340" width="7" height="42" fill="#1a237e" rx="2"/>
    <!-- zapatos -->
    <ellipse cx="193" cy="383" rx="6" ry="3" fill="#212121"/>
    <ellipse cx="206" cy="383" rx="6" ry="3" fill="#212121"/>
    <!-- torso -->
    <path d="M180,300 Q200,295 220,300 L218,345 L182,345 Z" fill="#00acc1"/>
    <!-- corazón en el pecho -->
    <path d="M200,318 C196,314 190,316 190,321 C190,326 200,333 200,333 C200,333 210,326 210,321 C210,316 204,314 200,318 Z" fill="#fff" opacity="0.9"/>
    <!-- brazos abiertos (abrazando el mundo) -->
    <path d="M182,305 Q160,310 148,330 Q145,340 152,342 Q156,340 158,335 Q172,320 184,322 Z" fill="#00acc1"/>
    <path d="M218,305 Q240,310 252,330 Q255,340 248,342 Q244,340 242,335 Q228,320 216,322 Z" fill="#00acc1"/>
    <!-- manos -->
    <circle cx="150" cy="340" r="5" fill="#ffd1a4"/>
    <circle cx="250" cy="340" r="5" fill="#ffd1a4"/>
    <!-- cuello -->
    <rect x="195" y="292" width="10" height="10" fill="#ffd1a4"/>
    <!-- cabeza -->
    <circle cx="200" cy="280" r="18" fill="#ffd1a4"/>
    <!-- pelo -->
    <path d="M183,275 Q185,260 200,258 Q215,260 217,275 Q214,268 200,268 Q190,268 183,275 Z" fill="#3e2723"/>
    <!-- ojos sonrientes -->
    <path d="M192,280 Q194,278 196,280" stroke="#000" stroke-width="1.5" fill="none" stroke-linecap="round"/>
    <path d="M204,280 Q206,278 208,280" stroke="#000" stroke-width="1.5" fill="none" stroke-linecap="round"/>
    <!-- sonrisa -->
    <path d="M195,287 Q200,291 205,287" stroke="#000" stroke-width="1.5" fill="none" stroke-linecap="round"/>
    <!-- cachetes -->
    <circle cx="190" cy="285" r="2" fill="#f8bbd0" opacity="0.7"/>
    <circle cx="210" cy="285" r="2" fill="#f8bbd0" opacity="0.7"/>
  </g>

  <!-- Pajaritos -->
  <path d="M90,90 q5,-5 10,0 q5,-5 10,0" stroke="#333" stroke-width="1.5" fill="none"/>
  <path d="M150,70 q4,-4 8,0 q4,-4 8,0" stroke="#333" stroke-width="1.5" fill="none"/>
  <path d="M220,100 q4,-4 8,0 q4,-4 8,0" stroke="#333" stroke-width="1.5" fill="none"/>

  <!-- Nube -->
  <g fill="#fff" opacity="0.85">
    <ellipse cx="80" cy="130" rx="25" ry="10"/>
    <ellipse cx="100" cy="125" rx="20" ry="12"/>
    <ellipse cx="60" cy="135" rx="18" ry="8"/>
  </g>
</svg>
```