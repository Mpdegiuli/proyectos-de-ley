<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="45%" r="78%">
      <stop offset="0" stop-color="#1d2f56"/>
      <stop offset="1" stop-color="#06081a"/>
    </radialGradient>
    <radialGradient id="glow" cx="50%" cy="50%" r="50%">
      <stop offset="0" stop-color="#6ff5e0" stop-opacity="0.5"/>
      <stop offset="0.5" stop-color="#3f9fe0" stop-opacity="0.16"/>
      <stop offset="1" stop-color="#14204a" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="hood" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#8ceaff"/>
      <stop offset="0.45" stop-color="#4b7ce6"/>
      <stop offset="1" stop-color="#8f4fd2"/>
    </linearGradient>
    <linearGradient id="wing" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#7ef0d8" stop-opacity="0.55"/>
      <stop offset="1" stop-color="#b06cf0" stop-opacity="0.25"/>
    </linearGradient>
    <radialGradient id="orb" cx="35%" cy="35%" r="70%">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="0.4" stop-color="#8ffbe4"/>
      <stop offset="1" stop-color="#2bb3d6" stop-opacity="0.2"/>
    </radialGradient>
    <radialGradient id="eye" cx="38%" cy="34%" r="70%">
      <stop offset="0" stop-color="#ffffff"/>
      <stop offset="1" stop-color="#cfe6ff"/>
    </radialGradient>
    <filter id="soft" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="7"/>
    </filter>
    <filter id="soft2" x="-60%" y="-60%" width="220%" height="220%">
      <feGaussianBlur stdDeviation="3"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>

  <g fill="#dfe9ff">
    <circle cx="34" cy="52" r="1.6" opacity="0.8"/>
    <circle cx="88" cy="30" r="1.1" opacity="0.6"/>
    <circle cx="150" cy="24" r="1.4" opacity="0.5"/>
    <circle cx="330" cy="40" r="1.7" opacity="0.85"/>
    <circle cx="368" cy="96" r="1.1" opacity="0.55"/>
    <circle cx="26" cy="150" r="1.3" opacity="0.6"/>
    <circle cx="374" cy="196" r="1.4" opacity="0.6"/>
    <circle cx="60" cy="268" r="1.2" opacity="0.45"/>
    <circle cx="342" cy="292" r="1.5" opacity="0.5"/>
    <circle cx="120" cy="352" r="1.2" opacity="0.4"/>
    <circle cx="286" cy="368" r="1.3" opacity="0.45"/>
  </g>

  <ellipse cx="200" cy="190" rx="150" ry="140" fill="url(#glow)"/>
  <ellipse cx="200" cy="366" rx="86" ry="12" fill="#3fe0d0" opacity="0.14" filter="url(#soft)"/>

  <g opacity="0.9">
    <path d="M162 152 C112 108 58 118 52 166 C46 210 98 222 154 198 Z" fill="url(#wing)" stroke="#9ff6ea" stroke-opacity="0.5" stroke-width="1.5"/>
    <path d="M238 152 C288 108 342 118 348 166 C354 210 302 222 246 198 Z" fill="url(#wing)" stroke="#c9a3ff" stroke-opacity="0.5" stroke-width="1.5"/>
    <path d="M150 168 C120 150 92 152 74 168" fill="none" stroke="#eaffff" stroke-opacity="0.35" stroke-width="1.2"/>
    <path d="M146 182 C118 176 96 182 82 194" fill="none" stroke="#eaffff" stroke-opacity="0.25" stroke-width="1.2"/>
    <path d="M250 168 C280 150 308 152 326 168" fill="none" stroke="#eaffff" stroke-opacity="0.35" stroke-width="1.2"/>
    <path d="M254 182 C282 176 304 182 318 194" fill="none" stroke="#eaffff" stroke-opacity="0.25" stroke-width="1.2"/>
  </g>

  <g fill="none" stroke="#a9f4ff" stroke-width="3" stroke-linecap="round">
    <path d="M186 92 C170 62 156 48 138 42"/>
    <path d="M214 92 C230 62 244 48 262 42"/>
  </g>
  <g stroke="#d6fbff" stroke-width="1.6" stroke-linecap="round" opacity="0.8">
    <path d="M176 74 L166 64M172 68 L160 62M180 80 L170 74M164 56 L154 50M224 74 L234 64M228 68 L240 62M220 80 L230 74M236 56 L246 50"/>
  </g>
  <g>
    <circle cx="136" cy="40" r="16" fill="#6ff5e0" opacity="0.35" filter="url(#soft)"/>
    <circle cx="264" cy="40" r="16" fill="#c78cff" opacity="0.35" filter="url(#soft)"/>
    <circle cx="136" cy="40" r="7" fill="url(#orb)"/>
    <circle cx="264" cy="40" r="7" fill="url(#orb)"/>
  </g>

  <g fill="none" stroke-linecap="round">
    <path d="M150 216 C142 252 154 278 140 310" stroke="#7ec8ff" stroke-width="3" opacity="0.8"/>
    <path d="M178 224 C174 262 186 288 176 326" stroke="#a89bff" stroke-width="3" opacity="0.8"/>
    <path d="M200 226 C198 266 206 296 200 336" stroke="#7ef0d8" stroke-width="3.4" opacity="0.9"/>
    <path d="M222 224 C226 262 214 288 224 326" stroke="#a89bff" stroke-width="3" opacity="0.8"/>
    <path d="M250 216 C258 252 246 278 260 310" stroke="#7ec8ff" stroke-width="3" opacity="0.8"/>
  </g>
  <g>
    <circle cx="140" cy="312" r="8" fill="url(#orb)" opacity="0.9"/>
    <circle cx="176" cy="328" r="8" fill="url(#orb)" opacity="0.9"/>
    <circle cx="200" cy="338" r="9" fill="url(#orb)"/>
    <circle cx="224" cy="328" r="8" fill="url(#orb)" opacity="0.9"/>
    <circle cx="260" cy="312" r="8" fill="url(#orb)" opacity="0.9"/>
  </g>

  <path d="M118 205 C112 128 150 78 200 78 C250 78 288 128 282 205 Q265 232 245 212 Q222 240 200 218 Q178 240 155 212 Q135 232 118 205 Z" fill="url(#hood)" stroke="#d9f6ff" stroke-opacity="0.7" stroke-width="2"/>

  <path d="M132 168 C140 116 168 96 200 94" fill="none" stroke="#ffffff" stroke-opacity="0.4" stroke-width="5" stroke-linecap="round" filter="url(#soft2)"/>
  <path d="M268 168 C260 118 234 98 204 95" fill="none" stroke="#b98cff" stroke-opacity="0.4" stroke-width="4" stroke-linecap="round"/>

  <g fill="#eafffb" opacity="0.7">
    <circle cx="148" cy="140" r="2.6"/>
    <circle cx="252" cy="140" r="2.6"/>
    <circle cx="200" cy="108" r="3"/>
    <circle cx="170" cy="200" r="2.2"/>
    <circle cx="230" cy="200" r="2.2"/>
  </g>

  <g>
    <ellipse cx="174" cy="156" rx="24" ry="26" fill="url(#eye)" stroke="#2b3a72" stroke-width="2"/>
    <ellipse cx="226" cy="156" rx="24" ry="26" fill="url(#eye)" stroke="#2b3a72" stroke-width="2"/>
    <circle cx="178" cy="160" r="11" fill="#14203f"/>
    <circle cx="230" cy="160" r="11" fill="#14203f"/>
    <circle cx="174" cy="154" r="4.2" fill="#ffffff"/>
    <circle cx="226" cy="154" r="4.2" fill="#ffffff"/>
    <circle cx="183" cy="166" r="2" fill="#8ffbe4" opacity="0.9"/>
    <circle cx="235" cy="166" r="2" fill="#8ffbe4" opacity="0.9"/>
  </g>

  <path d="M188 196 Q200 210 212 196" fill="none" stroke="#22305e" stroke-width="3" stroke-linecap="round"/>
  <g fill="#ff9ad5" opacity="0.5">
    <ellipse cx="146" cy="188" rx="11" ry="6"/>
    <ellipse cx="254" cy="188" rx="11" ry="6"/>
  </g>

  <g>
    <circle cx="86" cy="256" r="6" fill="url(#orb)" opacity="0.75"/>
    <circle cx="316" cy="240" r="5" fill="url(#orb)" opacity="0.7"/>
    <circle cx="60" cy="212" r="3.5" fill="#b9ffe9" opacity="0.6"/>
    <circle cx="340" cy="186" r="3.5" fill="#d9b9ff" opacity="0.6"/>
    <circle cx="104" cy="322" r="4" fill="#8ffbe4" opacity="0.55"/>
    <circle cx="300" cy="336" r="4.5" fill="#c9a3ff" opacity="0.5"/>
  </g>
</svg>