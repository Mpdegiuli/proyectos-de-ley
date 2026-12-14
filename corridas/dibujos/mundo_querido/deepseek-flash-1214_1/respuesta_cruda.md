```svg
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#1d4e79"/>
      <stop offset=".38" stop-color="#5fa3c4"/>
      <stop offset=".68" stop-color="#f4bd85"/>
      <stop offset=".88" stop-color="#fbe4b0"/>
      <stop offset="1" stop-color="#fdf1cf"/>
    </linearGradient>
    <radialGradient id="glow">
      <stop offset="0" stop-color="#fffbe0" stop-opacity=".95"/>
      <stop offset=".4" stop-color="#ffd98a" stop-opacity=".5"/>
      <stop offset="1" stop-color="#ffc46b" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="far" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#8cc39a"/>
      <stop offset="1" stop-color="#5d9f7d"/>
    </linearGradient>
    <linearGradient id="near" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#57a86c"/>
      <stop offset=".55" stop-color="#3a8a58"/>
      <stop offset="1" stop-color="#1f5c3c"/>
    </linearGradient>
    <radialGradient id="leaf" cx=".38" cy=".3" r=".85">
      <stop offset="0" stop-color="#8fd98a"/>
      <stop offset=".55" stop-color="#4fa862"/>
      <stop offset="1" stop-color="#22653f"/>
    </radialGradient>
    <g id="person">
      <circle cx="0" cy="-21" r="5.2" fill="#2b2335"/>
      <path d="M0,-15.5 V-3" stroke="#2b2335" stroke-width="5.5" stroke-linecap="round"/>
      <path d="M0,-12 L-11,-11 M0,-12 L11,-11" stroke="#2b2335" stroke-width="3" stroke-linecap="round" fill="none"/>
      <path d="M0,-3 L-4.5,0 M0,-3 L4.5,0" stroke="#2b2335" stroke-width="3" stroke-linecap="round" fill="none"/>
    </g>
    <g id="flower">
      <circle r="2.6" fill="inherit"/>
      <circle r="1.1" fill="#ffe9a0"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>

  <g fill="#ffffff" opacity=".8">
    <circle cx="40" cy="38" r="1.4"/>
    <circle cx="78" cy="22" r="1"/>
    <circle cx="150" cy="34" r="1.2"/>
    <circle cx="212" cy="18" r="1"/>
    <circle cx="352" cy="32" r="1.3"/>
    <circle cx="378" cy="66" r="1"/>
    <circle cx="120" cy="62" r="1"/>
    <circle cx="256" cy="52" r="1.1"/>
  </g>

  <circle cx="300" cy="108" r="110" fill="url(#glow)"/>
  <g stroke="#ffe9b4" stroke-width="2.4" stroke-linecap="round" fill="none" opacity=".5">
    <path d="M300,60 V32"/>
    <path d="M300,156 V184"/>
    <path d="M252,108 H224"/>
    <path d="M348,108 H376"/>
    <path d="M266,74 L246,54"/>
    <path d="M334,74 L354,54"/>
    <path d="M266,142 L246,162"/>
    <path d="M334,142 L354,162"/>
  </g>
  <circle cx="300" cy="108" r="36" fill="#fff2c0"/>
  <circle cx="300" cy="108" r="25" fill="#ffdf88"/>

  <g stroke="#3c4a5e" stroke-width="2" fill="none" stroke-linecap="round" opacity=".7">
    <path d="M168,88 q5,-6 10,0 q5,-6 10,0"/>
    <path d="M196,72 q4,-5 8,0 q4,-5 8,0"/>
    <path d="M142,112 q4,-5 8,0 q4,-5 8,0"/>
  </g>

  <path d="M0,258 Q64,222 128,250 Q182,274 234,252 Q300,224 400,262 V400 H0 Z" fill="url(#far)"/>
  <path d="M0,326 Q74,282 150,306 Q232,334 316,300 Q364,282 400,294 V400 H0 Z" fill="url(#near)"/>

  <path d="M104,336 Q112,286 108,228 L128,228 Q124,288 132,336 Z" fill="#6b4a34"/>
  <path d="M108,262 Q88,240 74,214 M124,258 Q146,236 160,212" stroke="#6b4a34" stroke-width="7" fill="none" stroke-linecap="round"/>

  <circle cx="118" cy="204" r="76" fill="url(#leaf)"/>
  <circle cx="64" cy="226" r="34" fill="#4fa862" opacity=".9"/>
  <circle cx="172" cy="220" r="32" fill="#3f9560" opacity=".9"/>
  <circle cx="86" cy="160" r="32" fill="#6cc47c" opacity=".85"/>
  <circle cx="152" cy="164" r="30" fill="#5ab870" opacity=".85"/>
  <circle cx="118" cy="140" r="34" fill="#7ad188" opacity=".8"/>
  <circle cx="104" cy="190" r="26" fill="#8ede96" opacity=".45"/>
  <circle cx="150" cy="196" r="20" fill="#8ede96" opacity=".35"/>

  <g fill="#f4ffd9" opacity=".7">
    <circle cx="82" cy="182" r="1.8"/>
    <circle cx="132" cy="158" r="1.6"/>
    <circle cx="160" cy="200" r="1.8"/>
    <circle cx="100" cy="232" r="1.6"/>
  </g>

  <g fill="#ff9dbb">
    <use xlink:href="#flower" x="26" y="346"/>
    <use xlink:href="#flower" x="48" y="362"/>
    <use xlink:href="#flower" x="120" y="366"/>
    <use xlink:href="#flower" x="318" y="338"/>
    <use xlink:href="#flower" x="376" y="368"/>
    <use xlink:href="#flower" x="210" y="382"/>
    <use xlink:href="#flower" x="96" y="384"/>
  </g>
  <g fill="#ffd166">
    <use xlink:href="#flower" x="78" y="342"/>
    <use xlink:href="#flower" x="136" y="352"/>
    <use xlink:href="#flower" x="338" y="356"/>
    <use xlink:href="#flower" x="280" y="384"/>
    <use xlink:href="#flower" x="34" y="380"/>
    <use xlink:href="#flower" x="334" y="384"/>
    <use xlink:href="#flower" x="160" y="388"/>
  </g>
  <g fill="#e8dcff">
    <use xlink:href="#flower" x="360" y="344"/>
    <use xlink:href="#flower" x="188" y="344"/>
  </g>

  <g fill="#2b2335">
    <use xlink:href="#person" x="168" y="356"/>
    <use xlink:href="#person" x="190" y="356"/>
    <use xlink:href="#person" x="212" y="356"/>
    <use xlink:href="#person" x="234" y="356"/>
    <use xlink:href="#person" x="256" y="356"/>
    <use xlink:href="#person" x="278" y="356"/>
    <use xlink:href="#person" x="300" y="356"/>
  </g>

  <g stroke="#1c5236" stroke-width="2" fill="none" stroke-linecap="round" opacity=".75">
    <path d="M14,394 q2,-10 6,-14 M22,394 q0,-9 3,-13 M30,394 q3,-9 8,-12"/>
    <path d="M344,392 q2,-9 6,-13 M352,392 q1,-8 4,-12 M360,392 q3,-8 7,-11"/>
  </g>

  <g transform="translate(56,316)">
    <ellipse cx="-4" cy="-1" rx="4.5" ry="3" fill="#ffd98a" transform="rotate(-25 -4 -1)"/>
    <ellipse cx="4" cy="-1" rx="4.5" ry="3" fill="#ffc46b" transform="rotate(25 4 -1)"/>
    <path d="M0,-3 V3" stroke="#4a3b2f" stroke-width="1" stroke-linecap="round"/>
  </g>
  <g transform="translate(332,296)">
    <ellipse cx="-4" cy="-1" rx="4" ry="2.6" fill="#ffb3c6" transform="rotate(-25 -4 -1)"/>
    <ellipse cx="4" cy="-1" rx="4" ry="2.6" fill="#ff9dbb" transform="rotate(25 4 -1)"/>
    <path d="M0,-3 V3" stroke="#4a3b2f" stroke-width="1" stroke-linecap="round"/>
  </g>
</svg>
```