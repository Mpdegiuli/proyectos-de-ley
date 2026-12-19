<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="sky" cx="50%" cy="30%" r="80%">
      <stop offset="0%" stop-color="#9ee7ff"/>
      <stop offset="100%" stop-color="#1c8dde"/>
    </radialGradient>
    <radialGradient id="earthGrad" cx="55%" cy="50%" r="65%">
      <stop offset="0%" stop-color="#a0e58a"/>
      <stop offset="100%" stop-color="#31985c"/>
    </radialGradient>
    <linearGradient id="seaGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#66cfff"/>
      <stop offset="100%" stop-color="#2c7abb"/>
    </linearGradient>
    <radialGradient id="heartGrad" cx="50%" cy="50%" r="85%">
      <stop offset="10%" stop-color="#fff6f6"/>
      <stop offset="100%" stop-color="#e03553"/>
    </radialGradient>
    <radialGradient id="treeGrad" cx="50%" cy="40%" r="70%">
      <stop offset="0%" stop-color="#c8f596"/>
      <stop offset="100%" stop-color="#3a7d28"/>
    </radialGradient>
    <radialGradient id="mountain" cx="50%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#f6faff"/>
      <stop offset="33%" stop-color="#b5cde2"/>
      <stop offset="100%" stop-color="#4a688a"/>
    </radialGradient>
  </defs>
  <rect width="400" height="400" fill="url(#sky)"/>
  <circle cx="200" cy="200" r="120" fill="url(#seaGrad)" stroke="#6addf7" stroke-width="5"/>
  <!-- Continents/lands -->
  <path d="M165,122 Q145,141 160,165 Q143,185 160,200 Q155,220 180,215 Q180,235 195,237 Q215,232 210,210 Q238,205 228,178 Q240,155 210,142 Q200,112 165,122 Z"
    fill="url(#earthGrad)"/>
  <path d="M258,135 Q283,160 273,180 Q288,195 280,208 Q269,213 253,202 Q248,192 248,183 Q242,170 250,150 Q256,137 258,135 Z"
    fill="url(#earthGrad)"/>
  <ellipse cx="230" cy="170" rx="9" ry="16" fill="#fff7b1" opacity="0.4"/>
  <ellipse cx="155" cy="165" rx="8" ry="14" fill="#ffecc2" opacity="0.35"/>
  <!-- Little islands -->
  <ellipse cx="121" cy="215" rx="7" ry="5" fill="url(#earthGrad)" transform="rotate(-15 121 215)"/>
  <ellipse cx="251" cy="246" rx="5" ry="3" fill="url(#earthGrad)" transform="rotate(8 251 246)"/>
  <!-- Sun -->
  <circle cx="70" cy="70" r="34" fill="#ffe99a"/>
  <circle cx="70" cy="70" r="22" fill="#fff7d7"/>
  <!-- Rays -->
  <g opacity="0.22">
    <rect x="67" y="20" width="6" height="28" fill="#ffe265" transform="rotate(15 70 70)"/>
    <rect x="67" y="20" width="6" height="28" fill="#ffe265" transform="rotate(45 70 70)"/>
    <rect x="67" y="20" width="6" height="28" fill="#ffe265" transform="rotate(85 70 70)"/>
    <rect x="67" y="20" width="6" height="28" fill="#ffe265" transform="rotate(120 70 70)"/>
    <rect x="67" y="20" width="6" height="28" fill="#ffe265" transform="rotate(160 70 70)"/>
    <rect x="67" y="20" width="6" height="28" fill="#ffe265" transform="rotate(200 70 70)"/>
  </g>
  <!-- Clouds -->
  <ellipse cx="110" cy="73" rx="38" ry="18" fill="#fff" opacity="0.77"/>
  <ellipse cx="128" cy="65" rx="21" ry="10" fill="#e2f6ff" opacity="0.8"/>
  <ellipse cx="270" cy="110" rx="28" ry="14" fill="#fff" opacity="0.65"/>
  <ellipse cx="310" cy="88" rx="22" ry="9" fill="#e2f6ff" opacity="0.7"/>
  <ellipse cx="175" cy="78" rx="21" ry="7" fill="#fff" opacity="0.67"/>
  <!-- Mountains -->
  <polygon points="114,265 149,205 185,265" fill="url(#mountain)" stroke="#7ea1b5" stroke-width="1"/>
  <polygon points="157,255 164,231 188,262" fill="#fafeff" opacity="0.7"/>
  <polygon points="214,272 238,235 274,270" fill="url(#mountain)" stroke="#7ea1b5" stroke-width="1"/>
  <polygon points="241,263 247,247 273,268" fill="#fafbfc" opacity="0.8"/>
  <!-- Trees -->
  <g>
    <rect x="136" y="243" width="7" height="20" rx="2" fill="#77563c"/>
    <ellipse cx="139.5" cy="242" rx="11" ry="13" fill="url(#treeGrad)"/>
  </g>
  <g>
    <rect x="168" y="245" width="6" height="15" rx="2" fill="#77563c"/>
    <ellipse cx="170.5" cy="244" rx="8" ry="10" fill="url(#treeGrad)"/>
  </g>
  <g>
    <rect x="223" y="242" width="6" height="16" rx="2" fill="#77563c"/>
    <ellipse cx="226" cy="240" rx="9" ry="11" fill="url(#treeGrad)"/>
  </g>
  <!-- People hand in hand, left -->
  <g>
    <circle cx="103" cy="232" r="10" fill="#ffe0b0"/>
    <rect x="98" y="242" width="10" height="21" rx="3" fill="#7ec9ff"/>
    <ellipse cx="100" cy="262" rx="3" ry="6" fill="#6f9de7"/>
    <ellipse cx="108" cy="262" rx="3" ry="6" fill="#6f9de7"/>
    <!-- Arms left -->
    <rect x="86" y="246" width="14" height="4" rx="2" fill="#ffe0b0" transform="rotate(-20 100 248)"/>
    <!-- Arms right -->
    <rect x="104" y="246" width="14" height="4" rx="2" fill="#ffe0b0" transform="rotate(22 111 248)"/>
  </g>
  <!-- People hand in hand, center -->
  <g>
    <circle cx="128" cy="222" r="10" fill="#ffddc9"/>
    <rect x="123.5" y="232" width="9" height="21" rx="3" fill="#a6ea87"/>
    <ellipse cx="126" cy="253" rx="3" ry="6" fill="#62996c"/>
    <ellipse cx="132" cy="253" rx="3" ry="6" fill="#62996c"/>
    <!-- Arms left -->
    <rect x="117" y="226" width="14" height="4" rx="2" fill="#ffddc9" transform="rotate(-25 128 228)"/>
    <!-- Arms right -->
    <rect x="135" y="226" width="14" height="4" rx="2" fill="#ffddc9" transform="rotate(25 142 228)"/>
  </g>
  <!-- People hand in hand, right -->
  <g>
    <circle cx="156" cy="230" r="10" fill="#dba881"/>
    <rect x="151.5" y="240" width="9" height="21" rx="3" fill="#fff674"/>
    <ellipse cx="154" cy="261" rx="3" ry="6" fill="#a8a06a"/>
    <ellipse cx="160" cy="261" rx="3" ry="6" fill="#a8a06a"/>
    <!-- Arms left -->
    <rect x="146" y="234" width="14" height="4" rx="2" fill="#dba881" transform="rotate(-25 155 236)"/>
    <!-- Arms right -->
    <rect x="163" y="234" width="14" height="4" rx="2" fill="#dba881" transform="rotate(28 170 236)"/>
  </g>
  <!-- More people, right of mountains -->
  <g>
    <circle cx="223" cy="230" r="9" fill="#f2e0ca"/>
    <rect x="218.8" y="238" width="8" height="18" rx="3" fill="#ffadd9"/>
    <ellipse cx="221" cy="254" rx="2.5" ry="5" fill="#b49397"/>
    <ellipse cx="226" cy="254" rx="2.5" ry="5" fill="#b49397"/>
    <rect x="213" y="237" width="12" height="3.5" rx="1.5" fill="#f2e0ca" transform="rotate(-23 223 237)"/>
    <rect x="227" y="237" width="12" height="3.5" rx="1.5" fill="#f2e0ca" transform="rotate(25 236 237)"/>
  </g>
  <g>
    <circle cx="248" cy="222" r="8" fill="#eec17c"/>
    <rect x="244" y="229.5" width="7" height="15" rx="3" fill="#a5eafe"/>
    <ellipse cx="246" cy="244" rx="2" ry="4" fill="#6aacaf"/>
    <ellipse cx="251" cy="244" rx="2" ry="4" fill="#6aacaf"/>
    <rect x="239" y="225" width="9" height="3" rx="1" fill="#eec17c" transform="rotate(-28 248 226)"/>
    <rect x="251" y="225" width="8" height="3" rx="1" fill="#eec17c" transform="rotate(28 259 226)"/>
  </g>
  <g>
    <circle cx="273" cy="233" r="8" fill="#b09fff"/>
    <rect x="269" y="241" width="7" height="15" rx="3" fill="#689fe2"/>
    <ellipse cx="271" cy="254" rx="2" ry="3.5" fill="#442d59"/>
    <ellipse cx="275" cy="254" rx="2" ry="3.5" fill="#442d59"/>
    <rect x="265" y="237.5" width="8" height="3" rx="1" fill="#b09fff" transform="rotate(-15 273 239)"/>
    <rect x="275" y="237.5" width="8" height="3" rx="1" fill="#b09fff" transform="rotate(15 283 239)"/>
  </g>
  <!-- Peace/heart at center -->
  <path d="M200 184
    Q204 176, 215 177
    Q228 191, 200 220
    Q172 191, 185 177
    Q196 176, 200 184
    Z"
    fill="url(#heartGrad)" stroke="#df3750" stroke-width="3"/>
  <path d="M200 202 L200 214 M200 208 L208 208" stroke="#fff" stroke-width="2.5" stroke-linecap="round"/>
  <!-- Birds -->
  <path d="M241 84 Q246 77, 251 84" stroke="#406" stroke-width="1.5" fill="none"/>
  <path d="M262 64 Q270 55, 276 64" stroke="#406" stroke-width="1.3" fill="none"/>
  <path d="M282 94 Q285 86, 291 93" stroke="#406" stroke-width="1.3" fill="none"/>
  <!-- Rainbow arcs -->
  <path d="M80 150 A120 120 0 0 1 320 150" stroke="#f26667" stroke-width="7" fill="none" opacity="0.7"/>
  <path d="M85 156 A115 115 0 0 1 315 156" stroke="#fae563" stroke-width="6" fill="none" opacity="0.7"/>
  <path d="M90 162 A110 110 0 0 1 310 162" stroke="#58e778" stroke-width="7" fill="none" opacity="0.7"/>
  <path d="M95 167 A105 105 0 0 1 305 167" stroke="#58bded" stroke-width="6" fill="none" opacity="0.7"/>
  <path d="M100 172 A100 100 0 0 1 300 172" stroke="#d793ea" stroke-width="6" fill="none" opacity="0.7"/>
</svg>
