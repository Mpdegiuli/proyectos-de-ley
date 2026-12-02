

```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="humidA" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e9f7ff"/>
      <stop offset="60%" stop-color="#5ec5e8"/>
      <stop offset="100%" stop-color="#1f4e9c"/>
    </linearGradient>

    <radialGradient id="core" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#fff8d4"/>
      <stop offset="35%" stop-color="#ffcd4b"/>
      <stop offset="70%" stop-color="#e2602c"/>
      <stop offset="100%" stop-color="#5a2010"/>
    </radialGradient>

    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="1.5" in="SourceGraphic"/>
    </filter>

    <pattern id="lime" patternUnits="userSpaceOnUse" width="22" height="22">
      <path d="M0 11 h22 M11 0 v22" stroke="#e6ea6f" stroke-width="2" opacity=".6"/>
    </pattern>
  </defs>

  <rect width="400" height="400" fill="#0d2338"/>

  <!-- Glitchy sky fill -->
  <rect x="30" y="30" width="340" height="340" rx="30" fill="url(#humidA)" opacity=".85"/>
  <g opacity=".35" stroke-linejoin="round">
    <path d="M60 160 H120 V220 H90 V260 H150 V300 H100 V340 H190 V360 H130 V380 H210 V400"
          fill="none" stroke="#bfe9ff" stroke-width="8" stroke-linecap="round" opacity=".6"/>
    <path d="M240 150 H290 V200 H260 V240 H310 V280 H270 V330 H330 V360 H280 V390" fill="none"
          stroke="#a7e0ff" stroke-width="8" stroke-linecap="round" opacity=".6"/>
  </g>

  <!-- Puddle/mirror floor -->
  <ellipse cx="200" cy="350" rx="170" ry="34" fill="#2f5d7e" opacity=".45"/>
  <ellipse cx="200" cy="350" rx="170" ry="34" fill="url(#lime)" opacity=".18"/>

  <!-- Patchwork ghost drift -->
  <g id="ghosts" stroke="#fbf8f1" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" fill="none" filter="url(#soft)">
    <g>
      <circle cx="200" cy="200" r="78" fill="url(#core)"/>
      <circle cx="200" cy="200" r="52" fill="#fff8d4" opacity=".35"/>
      <path d="M170 140 A35 35 0 0 1 230 140 L240 120 L160 120 Z"/>
      <ellipse cx="200" cy="168" rx="38" ry="6" fill="#3a130a" opacity=".55"/>
      <g stroke="#fbf8f1" stroke-width="4">
        <circle cx="184" cy="205" r="4" fill="#3a130a"/>
        <circle cx="200" cy="210" r="4" fill="#3a130a"/>
        <circle cx="216" cy="205" r="4" fill="#3a130a"/>
      </g>
    </g>

    <!-- Patchwork hover ghosts -->
    <g opacity=".55" transform="translate(118 148) scale(.86)">
      <circle cx="0" cy="0" r="28" fill="none" stroke="#fff8d4" stroke-width="5"/>
      <path d="M-18 -30 A24 24 0 0 1 18 -30 L22 -48 L-22 -48 Z" fill="none"/>
      <circle cx="-10" cy="4" r="3.5" fill="#fff8d4"/>
      <circle cx="10" cy="4" r="3.5" fill="#fff8d4"/>
    </g>
    <g opacity=".5" transform="translate(282 162) scale(.82)">
      <circle cx="0" cy="0" r="32" fill="none" stroke="#ffcd4b" stroke-width="5" opacity=".8"/>
      <path d="M-22 -34 A28 28 0 0 1 22 -34 L26 -54 L-26 -54 Z" fill="none"/>
      <circle cx="-12" cy="5" r="4" fill="#e2602c"/>
      <circle cx="12" cy="5" r="4" fill="#e2602c"/>
    </g>
    <g opacity=".4" transform="translate(200 92)">
      <circle cx="0" cy="0" r="20" fill="none" stroke="#bdf3ff" stroke-width="4"/>
      <path d="M-12 -24 A16 16 0 0 1 12 -24 L16 -34 L-16 -34 Z" fill="none"/>
      <circle cx="-7" cy="3" r="3" fill="#0d2338"/>
      <circle cx="7" cy="3" r="3" fill="#0d2338"/>
    </g>
  </g>

  <!-- Binary beetles / rain -->
  <g font-family="monospace" font-size="10" fill="#ffe8b0" opacity=".75">
    <text x="64"  y="96" >01</text>
    <text x="330" y="120">10</text>
    <text x="58"  y="252">11</text>
    <text x="342" y="248">00</text>
    <text x="70"  y="320">01</text>
    <text x="326" y="324">10</text>
    <text x="36"  y="188">10</text>
    <text x="362" y="186">01</text>
    <text x="40"  y="148">01</text>
    <text x="360" y="146">10</text>
    <text x="84"  y="212">10</text>
    <text x="312" y="208">01</text>
  </g>

  <!-- Ripple rings -->
  <g fill="none" stroke="#a7e0ff" stroke-width="2" opacity=".55">
    <path d="M160 350 q40 -28 80 0 q40 28 80 0" stroke-dasharray="2 12"/>
    <path d="M140 350 q60 -34 120 0 q60 34 120 0" stroke-dasharray="3 16"/>
    <path d="M120 350 q80 -40 160 0 q80 40 160 0" stroke-dasharray="4 20"/>
  </g>

  <!-- Falling orange arcs -->
  <g fill="none" stroke="#ff9b5b" stroke-width="4" stroke-linecap="round" opacity=".75">
    <path d="M200 90 A110 110 0 0 1 120 200"/>
    <path d="M200 90 A110 110 0 0 1 280 200"/>
    <circle cx="120" cy="200" r="6" fill="#ff9b5b" opacity=".85"/>
    <circle cx="280" cy="200" r="6" fill="#ff9b5b" opacity=".85"/>
  </g>

  <!-- Hand signals on a thread -->
  <g stroke="#fbf8f1" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M124 140 q76 -40 152 0"/>
    <path d="M124 140 q-10 24 -26 30"/>
    <path d="M276 140 q10 24 26 30"/>
    <path d="M0 150 H124 M276 150 H400"/>
  </g>

  <!-- Bottom mist mouths -->
  <g fill="#0d2338">
    <path d="M110 300 h68 a18 16 0 0 0 0 32 h-68 a18 16 0 0 0 0 -32 z" opacity=".5"/>
    <path d="M226 304 h68 a18 16 0 0 0 0 32 h-68 a18 16 0 0 0 0 -32 z" opacity=".5"/>
  </g>

  <!-- Guardians graze region edges -->
  <g fill="none" stroke="#0d2338" stroke-width="8" opacity=".75">
    <path d="M20 398 H60 M125 398 H138 M200 398 H212 M275 398 H288 M335 398 H380"/>
  </g>
  <rect x="0" y="0" width="400" height="400" fill="none" stroke="#fff8d4" stroke-width="3" stroke-dasharray="8 16" opacity=".35"/>
</svg>
```