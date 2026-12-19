<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6EC6F0"/>
      <stop offset="55%" stop-color="#AEE3F8"/>
      <stop offset="100%" stop-color="#E8F8FF"/>
    </linearGradient>
    <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF9A3D"/>
      <stop offset="100%" stop-color="#E96E1F"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8ED06A"/>
      <stop offset="100%" stop-color="#4FAE3A"/>
    </linearGradient>
  </defs>

  <!-- Sky -->
  <rect width="400" height="400" fill="url(#sky)"/>

  <!-- Sun -->
  <circle cx="52" cy="54" r="30" fill="#FFD93D"/>
  <circle cx="52" cy="54" r="38" fill="#FFD93D" opacity="0.25"/>
  <g stroke="#FFD93D" stroke-width="4" stroke-linecap="round">
    <line x1="52" y1="4" x2="52" y2="14"/>
    <line x1="52" y1="94" x2="52" y2="104"/>
    <line x1="2" y1="54" x2="12" y2="54"/>
    <line x1="92" y1="54" x2="102" y2="54"/>
    <line x1="16" y1="18" x2="23" y2="25"/>
    <line x1="81" y1="83" x2="88" y2="90"/>
    <line x1="81" y1="25" x2="88" y2="18"/>
    <line x1="16" y1="90" x2="23" y2="83"/>
  </g>

  <!-- Clouds -->
  <g fill="#FFFFFF">
    <ellipse cx="300" cy="52" rx="42" ry="18"/>
    <ellipse cx="330" cy="44" rx="30" ry="16"/>
    <ellipse cx="276" cy="46" rx="26" ry="13"/>
    <ellipse cx="118" cy="96" rx="34" ry="14"/>
    <ellipse cx="142" cy="90" rx="24" ry="12"/>
    <ellipse cx="97" cy="92" rx="20" ry="10"/>
  </g>

  <!-- Ground -->
  <path d="M 0 295 Q 100 265 200 285 T 400 290 L 400 400 L 0 400 Z" fill="url(#ground)"/>
  <path d="M 0 335 Q 120 315 250 330 T 400 335 L 400 400 L 0 400 Z" fill="#3F9E2F" opacity="0.55"/>

  <!-- Flowers and grass -->
  <g>
    <circle cx="38" cy="352" r="5" fill="#FF6B9D"/><circle cx="38" cy="352" r="2" fill="#FFF176"/>
    <circle cx="68" cy="375" r="4" fill="#FFFFFF"/><circle cx="68" cy="375" r="1.5" fill="#FFD93D"/>
    <circle cx="350" cy="360" r="5" fill="#FF6B9D"/><circle cx="350" cy="360" r="2" fill="#FFF176"/>
    <circle cx="322" cy="382" r="4" fill="#FFFFFF"/><circle cx="322" cy="382" r="1.5" fill="#FFD93D"/>
    <circle cx="368" cy="330" r="4" fill="#FFD93D"/>
    <g stroke="#2E7D1F" stroke-width="3" stroke-linecap="round">
      <path d="M 30 380 q 3 -14 8 -18 M 38 380 q -2 -12 -6 -16"/>
      <path d="M 365 385 q 3 -14 8 -18 M 357 385 q -2 -12 -6 -16"/>
      <path d="M 92 345 q 3 -12 7 -15 M 100 345 q -2 -10 -5 -14"/>
    </g>
  </g>

  <!-- Shadow -->
  <ellipse cx="200" cy="365" rx="112" ry="18" fill="#1A5A10" opacity="0.28"/>

  <!-- Tail (behind body) -->
  <g>
    <path d="M 258 318 C 335 310 372 255 360 195 C 350 142 310 105 262 118 C 230 126 222 160 232 198 C 242 235 258 268 258 318 Z" fill="url(#fur)"/>
    <path d="M 360 195 C 350 142 310 105 262 118 C 246 122 236 136 233 155 C 270 148 310 158 335 185 C 350 202 358 220 360 195 Z" fill="#FFFFFF"/>
    <path d="M 232 198 C 242 235 258 268 258 318 C 285 320 315 315 335 300 C 318 268 262 235 232 198 Z" fill="#D95D12"/>
    <path d="M 340 225 C 355 235 360 252 354 268 C 340 258 330 242 340 225 Z" fill="#FFB46A"/>
  </g>

  <!-- Body -->
  <path d="M 200 208 C 138 208 112 265 118 318 C 122 352 148 362 200 362 C 252 362 278 352 282 318 C 288 265 262 208 200 208 Z" fill="url(#fur)"/>
  <path d="M 200 228 C 168 228 152 268 154 312 C 156 342 172 355 200 355 C 228 355 244 342 246 312 C 248 268 232 228 200 228 Z" fill="#FFF7EC"/>
  <ellipse cx="138" cy="298" rx="28" ry="42" fill="#D95D12" opacity="0.9"/>
  <ellipse cx="262" cy="298" rx="28" ry="42" fill="#D95D12" opacity="0.9"/>

  <!-- Paws -->
  <ellipse cx="160" cy="358" rx="32" ry="14" fill="#F2842B"/>
  <ellipse cx="240" cy="358" rx="32" ry="14" fill="#F2842B"/>
  <ellipse cx="160" cy="360" rx="20" ry="8" fill="#FFF7EC"/>
  <ellipse cx="240" cy="360" rx="20" ry="8" fill="#FFF7EC"/>
  <g stroke="#D95D12" stroke-width="2.5" stroke-linecap="round">
    <line x1="152" y1="355" x2="152" y2="362"/><line x1="168" y1="355" x2="168" y2="362"/>
    <line x1="232" y1="355" x2="232" y2="362"/><line x1="248" y1="355" x2="248" y2="362"/>
  </g>

  <!-- Ears -->
  <path d="M 138 118 L 154 28 L 198 82 C 175 102 155 112 138 118 Z" fill="url(#fur)"/>
  <path d="M 262 118 L 246 28 L 202 82 C 225 102 245 112 262 118 Z" fill="url(#fur)"/>
  <path d="M 148 102 L 158 48 L 182 82 C 170 94 158 100 148 102 Z" fill="#FF7A5C"/>
  <path d="M 252 102 L 242 48 L 218 82 C 230 94 242 100 252 102 Z" fill="#FF7A5C"/>

  <!-- Head -->
  <path d="M 200 92 C 262 92 282 132 276 172 C 270 212 238 236 200 236 C 162 236 130 212 124 172 C 118 132 138 92 200 92 Z" fill="url(#fur)"/>
  <!-- Cheek fluff -->
  <path d="M 124 172 C 110 190 122 214 146 220 C 130 210 124 190 124 172 Z" fill="#FF9A3D"/>
  <path d="M 276 172 C 290 190 278 214 254 220 C 270 210 276 190 276 172 Z" fill="#FF9A3D"/>
  <!-- Muzzle -->
  <path d="M 200 168 C 235 168 252 188 246 210 C 240 230 220 236 200 236 C 180 236 160 230 154 210 C 148 188 165 168 200 168 Z" fill="#FFF7EC"/>
  <path d="M 165 192 C 178 204 222 204 235 192 C 232 178 218 170 200 170 C 182 170 168 178 165 192 Z" fill="#FFF7EC"/>

  <!-- Eyes -->
  <ellipse cx="162" cy="150" rx="10" ry="14" fill="#222222"/>
  <ellipse cx="238" cy="150" rx="10" ry="14" fill="#222222"/>
  <circle cx="166" cy="144" r="3.5" fill="#FFFFFF"/>
  <circle cx="242" cy="144" r="3.5" fill="#FFFFFF"/>
  <circle cx="159" cy="155" r="1.6" fill="#FFFFFF" opacity="0.9"/>
  <circle cx="235" cy="155" r="1.6" fill="#FFFFFF" opacity="0.9"/>

  <!-- Brows -->
  <path d="M 148 128 Q 162 120 176 126" fill="none" stroke="#C44D0F" stroke-width="4" stroke-linecap="round"/>
  <path d="M 224 126 Q 238 120 252 128" fill="none" stroke="#C44D0F" stroke-width="4" stroke-linecap="round"/>

  <!-- Nose and mouth -->
  <path d="M 188 192 C 188 186 192 183 200 183 C 208 183 212 186 212 192 C 212 200 207 204 200 204 C 193 204 188 200 188 192 Z" fill="#222222"/>
  <ellipse cx="196" cy="188" rx="3" ry="1.8" fill="#FFFFFF" opacity="0.85"/>
  <path d="M 200 204 L 200 212 M 200 212 Q 190 220 180 216 M 200 212 Q 210 220 220 216" fill="none" stroke="#8A3B0E" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- Blush -->
  <ellipse cx="140" cy="182" rx="11" ry="6" fill="#FF7A7A" opacity="0.55"/>
  <ellipse cx="260" cy="182" rx="11" ry="6" fill="#FF7A7A" opacity="0.55"/>

  <!-- Whiskers -->
  <g stroke="#FFFFFF" stroke-width="2.5" stroke-linecap="round" opacity="0.9">
    <line x1="148" y1="200" x2="116" y2="196"/><line x1="149" y1="210" x2="118" y2="214"/>
    <line x1="252" y1="200" x2="284" y2="196"/><line x1="251" y1="210" x2="282" y2="214"/>
  </g>

  <!-- Little flower on head -->
  <g transform="translate(252 98)">
    <circle cx="0" cy="-8" r="6" fill="#FF6B9D"/><circle cx="8" cy="0" r="6" fill="#FF6B9D"/>
    <circle cx="0" cy="8" r="6" fill="#FF6B9D"/><circle cx="-8" cy="0" r="6" fill="#FF6B9D"/>
    <circle r="4" fill="#FFD93D"/>
  </g>
</svg>