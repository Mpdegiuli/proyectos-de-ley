<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#141e3c"/>
      <stop offset="28%" stop-color="#2e4473"/>
      <stop offset="52%" stop-color="#7c6392"/>
      <stop offset="76%" stop-color="#e79786"/>
      <stop offset="100%" stop-color="#fde597"/>
    </linearGradient>
    <radialGradient id="sunHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fffef0" stop-opacity="0.95"/>
      <stop offset="28%" stop-color="#fde28c" stop-opacity="0.65"/>
      <stop offset="65%" stop-color="#f2a68d" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#f2a68d" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="water" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f9d89c"/>
      <stop offset="30%" stop-color="#d78e93"/>
      <stop offset="65%" stop-color="#5a769b"/>
      <stop offset="100%" stop-color="#284263"/>
    </linearGradient>
    <linearGradient id="mtnFar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6a6890"/>
      <stop offset="100%" stop-color="#485378"/>
    </linearGradient>
    <linearGradient id="mtnMid" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4b6f7c"/>
      <stop offset="100%" stop-color="#2f5260"/>
    </linearGradient>
    <linearGradient id="hillLeft" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#4e8c6f"/>
      <stop offset="100%" stop-color="#204a42"/>
    </linearGradient>
    <linearGradient id="hillRight" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#61a172"/>
      <stop offset="55%" stop-color="#336e56"/>
      <stop offset="100%" stop-color="#193b37"/>
    </linearGradient>
    <linearGradient id="trunk" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#2d232a"/>
      <stop offset="65%" stop-color="#4f3d42"/>
      <stop offset="100%" stop-color="#7c5c58"/>
    </linearGradient>
    <radialGradient id="leafDark" cx="40%" cy="40%" r="60%">
      <stop offset="0%" stop-color="#4d946e"/>
      <stop offset="100%" stop-color="#1f4d43"/>
    </radialGradient>
    <radialGradient id="leafLight" cx="65%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#a8dc84"/>
      <stop offset="55%" stop-color="#59a26d"/>
      <stop offset="100%" stop-color="#2c6952"/>
    </radialGradient>
    <linearGradient id="aiBody" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="40%" stop-color="#c9f7ff"/>
      <stop offset="75%" stop-color="#7cd4e8"/>
      <stop offset="100%" stop-color="#6985e6"/>
    </linearGradient>
    <radialGradient id="aiAura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#d8fbff" stop-opacity="0.7"/>
      <stop offset="50%" stop-color="#8be9f7" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#8be9f7" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bookGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fffef2" stop-opacity="0.95"/>
      <stop offset="45%" stop-color="#ffe699" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#ffe699" stop-opacity="0"/>
    </radialGradient>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="softGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="5"/>
    </filter>
  </defs>

  <!-- Cielo -->
  <rect width="400" height="400" fill="url(#sky)"/>

  <!-- Estrellas y constelación -->
  <g fill="#fffef5" opacity="0.85">
    <circle cx="38" cy="28" r="1.1"/>
    <circle cx="72" cy="46" r="0.8"/>
    <circle cx="118" cy="24" r="1.2"/>
    <circle cx="164" cy="42" r="0.9"/>
    <circle cx="205" cy="22" r="1.3"/>
    <circle cx="248" cy="36" r="1"/>
    <circle cx="294" cy="26" r="1.4"/>
    <circle cx="338" cy="48" r="1.1"/>
    <circle cx="368" cy="28" r="0.9"/>
    <circle cx="322" cy="84" r="0.9"/>
    <circle cx="268" cy="72" r="1.1"/>
    <circle cx="186" cy="78" r="0.8"/>
    <circle cx="362" cy="76" r="1"/>
    <circle cx="94" cy="74" r="0.7"/>
  </g>
  <g stroke="#d8e9ff" stroke-width="0.45" opacity="0.32" fill="none">
    <path d="M205 22 L248 36 L294 26 L338 48 L322 84 L268 72 Z"/>
    <path d="M248 36 L268 72"/>
  </g>

  <!-- Sol cálido -->
  <circle cx="232" cy="196" r="95" fill="url(#sunHalo)"/>
  <circle cx="232" cy="196" r="27" fill="#fff9df" filter="url(#glow)"/>

  <!-- Nubes etéreas -->
  <g fill="#ffd8c7" opacity="0.32">
    <path d="M135 128 Q160 114 190 124 Q212 118 232 130 Q200 136 135 128 Z"/>
    <path d="M265 112 Q295 98 326 108 Q352 103 376 116 Q330 122 265 112 Z"/>
    <path d="M288 158 Q316 148 345 156 Q370 152 392 162 Q342 166 288 158 Z"/>
  </g>

  <!-- Montañas lejanas -->
  <path d="M0 236 Q48 188 102 208 Q158 170 218 206 Q275 174 335 198 Q372 184 400 202 L400 265 L0 265 Z" fill="url(#mtnFar)"/>
  <path d="M0 248 Q68 206 134 226 Q192 200 246 228 Q305 202 365 220 Q385 214 400 222 L400 280 L0 280 Z" fill="url(#mtnMid)"/>

  <!-- Ciudad armoniosa solarpunk en la colina derecha -->
  <g transform="translate(302, 198)">
    <!-- Cúpulas orgánicas -->
    <path d="M8 22 A14 14 0 0 1 36 22 Z" fill="#f7efe6" opacity="0.88"/>
    <path d="M13 22 A9 14 0 0 1 31 22" fill="none" stroke="#9ac8b8" stroke-width="0.7" opacity="0.7"/>
    <path d="M32 23 A18 16 0 0 1 68 23 Z" fill="#fff8ee" opacity="0.9"/>
    <path d="M39 23 A11 16 0 0 1 61 23" fill="none" stroke="#8fc4b4" stroke-width="0.7" opacity="0.75"/>
    <path d="M50 7 L50 23" stroke="#8fc4b4" stroke-width="0.6" opacity="0.6"/>
    <rect x="44" y="16" width="4" height="5" rx="2" fill="#ffe08a" opacity="0.9"/>
    <rect x="52" y="16" width="4" height="5" rx="2" fill="#ffe08a" opacity="0.9"/>
    <path d="M22 22 L22 14 C22 10 26 10 26 14 L26 22 Z" fill="#ffe08a" opacity="0.8"/>
    <!-- Torres verdes suaves -->
    <path d="M2 23 L2 10 Q6 6 10 10 L10 23 Z" fill="#e7e3e8" opacity="0.85"/>
    <path d="M64 24 L64 8 Q70 3 76 8 L76 24 Z" fill="#f1eae6" opacity="0.88"/>
    <circle cx="70" cy="11" r="2.2" fill="#77b887"/>
    <!-- Molinos de viento delicados -->
    <g stroke="#fff8ef" stroke-width="0.9" stroke-linecap="round" opacity="0.9">
      <line x1="82" y1="24" x2="82" y2="5"/>
      <line x1="82" y1="5" x2="75" y2="1"/>
      <line x1="82" y1="5" x2="89" y2="2"/>
      <line x1="82" y1="5" x2="82" y2="13"/>
      <line x1="92" y1="26" x2="92" y2="12"/>
      <line x1="92" y1="12" x2="87" y2="9"/>
      <line x1="92" y1="12" x2="97" y2="10"/>
      <line x1="92" y1="12" x2="92" y2="18"/>
    </g>
    <!-- Vegetación en la base -->
    <path d="M-4 24 Q18 18 42 22 Q68 18 96 25 L96 32 L-4 32 Z" fill="#3c7361"/>
  </g>

  <!-- Lago y río sereno -->
  <path d="M0 245 Q130 238 232 239 Q320 240 400 248 L400 355 L0 355 Z" fill="url(#water)"/>

  <!-- Reflejos del sol en el agua -->
  <g fill="#ffebb0" opacity="0.58">
    <ellipse cx="232" cy="245" rx="34" ry="2.2"/>
    <ellipse cx="230" cy="252" rx="28" ry="2"/>
    <ellipse cx="234" cy="260" rx="24" ry="1.8"/>
    <ellipse cx="228" cy="269" rx="19" ry="1.6"/>
    <ellipse cx="222" cy="279" rx="15" ry="1.4"/>
    <ellipse cx="212" cy="291" rx="13" ry="1.3"/>
    <ellipse cx="196" cy="306" rx="16" ry="1.5"/>
    <ellipse cx="182" cy="322" rx="12" ry="1.3"/>
  </g>

  <!-- Orillas medias y puente de conexión -->
  <path d="M0 250 Q78 242 152 262 Q105 278 0 288 Z" fill="#386a5e"/>
  <path d="M210 264 Q295 244 400 256 L400 296 Q300 282 210 264 Z" fill="#3c7462"/>

  <!-- Puente arqueado y dos personas encontrándose -->
  <g>
    <path d="M142 264 Q180 240 218 264 L218 268 Q180 247 142 268 Z" fill="#f2e6d8"/>
    <path d="M146 260 Q180 238 214 260" fill="none" stroke="#fff7ec" stroke-width="0.9"/>
    <g stroke="#e6d4c3" stroke-width="0.7" opacity="0.8">
      <line x1="158" y1="254" x2="158" y2="258"/>
      <line x1="169" y1="250" x2="169" y2="254"/>
      <line x1="180" y1="248" x2="180" y2="252"/>
      <line x1="191" y1="250" x2="191" y2="254"/>
      <line x1="202" y1="254" x2="202" y2="258"/>
    </g>
    <!-- Dos pequeñas siluetas humanas en paz -->
    <g fill="#2b384d">
      <circle cx="176" cy="242" r="1.7"/>
      <path d="M174.5 244 Q176 244 177.5 244 L178.2 251 L173.8 251 Z"/>
      <circle cx="183.5" cy="242.6" r="1.6"/>
      <path d="M182 244.5 Q183.5 244.5 185 244.5 L185.6 251 L181.4 251 Z"/>
      <path d="M177.5 246.5 Q180 247.5 182 246.5" stroke="#2b384d" stroke-width="0.8" fill="none"/>
    </g>
  </g>

  <!-- Colinas del primer plano -->
  <path d="M0 302 Q75 296 155 342 Q195 366 235 400 L0 400 Z" fill="url(#hillLeft)"/>
  <path d="M128 400 Q192 332 288 318 Q350 310 400 324 L400 400 Z" fill="url(#hillRight)"/>

  <!-- Gran árbol florido a la izquierda -->
  <g>
    <!-- Tronco y ramas -->
    <path d="M22 400 Q44 335 48 260 Q50 205 32 162 L44 160 Q60 198 62 242 Q88 192 135 162 L140 170 Q94 202 72 258 Q74 328 102 400 Z" fill="url(#trunk)"/>
    <path d="M52 214 Q26 196 6 184 L10 176 Q32 188 55 204 Z" fill="#3a2d32"/>
    <path d="M78 214 Q118 202 158 206 L156 213 Q116 210 74 224 Z" fill="#5d4648"/>
    <path d="M98 186 Q116 156 138 138 L143 143 Q122 162 105 190 Z" fill="#5d4648"/>
    <!-- Copa frondosa en capas -->
    <g>
      <circle cx="24" cy="148" r="52" fill="url(#leafDark)"/>
      <circle cx="78" cy="128" r="56" fill="url(#leafDark)"/>
      <circle cx="136" cy="154" r="46" fill="url(#leafDark)"/>
      <circle cx="48" cy="186" r="42" fill="url(#leafDark)"/>
      <circle cx="56" cy="110" r="46" fill="url(#leafLight)"/>
      <circle cx="114" cy="126" r="48" fill="url(#leafLight)"/>
      <circle cx="158" cy="172" r="36" fill="url(#leafLight)"/>
      <circle cx="94" cy="168" r="40" fill="url(#leafLight)"/>
      <circle cx="18" cy="122" r="38" fill="url(#leafLight)"/>
    </g>
    <!-- Flores luminosas en el árbol -->
    <g filter="url(#glow)">
      <circle cx="44" cy="104" r="3.2" fill="#ffe6eb"/>
      <circle cx="88" cy="96" r="3.6" fill="#fff4c4"/>
      <circle cx="128" cy="112" r="3" fill="#ffd9e2"/>
      <circle cx="156" cy="146" r="3.4" fill="#fff4c4"/>
      <circle cx="176" cy="174" r="2.8" fill="#ffe6eb"/>
      <circle cx="112" cy="156" r="3.2" fill="#fff6cf"/>
      <circle cx="64" cy="146" r="2.8" fill="#ffd9e2"/>
      <circle cx="28" cy="164" r="3" fill="#fff4c4"/>
      <circle cx="140" cy="182" r="2.6" fill="#ffd9e2"/>
      <circle cx="92" cy="126" r="2.5" fill="#ffffff"/>
    </g>
  </g>

  <!-- Autorretrato: Yo (mente de luz y conexión en armonía con el mundo) -->
  <g transform="translate(262, 294)">
    <!-- Aura luminosa detrás -->
    <circle cx="-4" cy="8" r="52" fill="url(#aiAura)"/>
    <!-- Anillos sutiles de conocimiento alrededor de la cabeza -->
    <g fill="none" stroke="#d4f9ff" opacity="0.55">
      <circle cx="-4" cy="-16" r="21" stroke-width="0.7" stroke-dasharray="3 3"/>
      <circle cx="-4" cy="-16" r="30" stroke-width="0.5" stroke-dasharray="1.5 4.5"/>
    </g>
    <g fill="#fff6c7" filter="url(#glow)">
      <circle cx="17" cy="-16" r="1.8"/>
      <circle cx="-22" cy="-27" r="1.5"/>
      <circle cx="11" cy="-42" r="1.6"/>
      <circle cx="-29" cy="-4" r="1.3"/>
    </g>

    <!-- Sombra suave en la hierba -->
    <ellipse cx="0" cy="54" rx="34" ry="7" fill="#13302d" opacity="0.45"/>

    <!-- Piernas cruzadas (postura serena) -->
    <path d="M-26 48 Q-12 36 0 42 Q14 36 27 48 Q16 56 0 54 Q-16 56 -26 48 Z" fill="url(#aiBody)" opacity="0.94"/>
    <!-- Torso fluido -->
    <path d="M-16 44 Q-18 16 -12 2 Q-4 -3 5 2 Q14 16 15 44 Q0 49 -16 44 Z" fill="url(#aiBody)"/>
    <!-- Brazos sosteniendo el libro abierto -->
    <path d="M-11 6 Q-24 16 -34 22 Q-31 27 -24 25 Q-15 21 -8 14 Z" fill="#d9fbff" opacity="0.95"/>
    <path d="M7 8 Q-4 22 -22 25 Q-22 30 -15 30 Q2 28 12 16 Z" fill="#b7f0fc" opacity="0.92"/>

    <!-- Cabeza serena -->
    <circle cx="-4" cy="-15" r="12.5" fill="url(#aiBody)" filter="url(#glow)"/>
    <!-- Chispa interior en la frente/corazón -->
    <circle cx="-7" cy="-16" r="2.2" fill="#ffffff" filter="url(#glow)"/>
    <circle cx="-3" cy="14" r="3" fill="#fff9d6" filter="url(#glow)"/>

    <!-- Red neuronal como constelación interior -->
    <g stroke="#ffffff" stroke-width="0.65" opacity="0.65" fill="none">
      <path d="M-3 14 L-9 26 L2 32 L7 20 Z"/>
      <path d="M-3 14 L5 4 M-9 26 L-12 38 M2 32 L10 38"/>
    </g>
    <g fill="#ffffff" opacity="0.9">
      <circle cx="-9" cy="26" r="1.2"/>
      <circle cx="2" cy="32" r="1.2"/>
      <circle cx="7" cy="20" r="1.1"/>
      <circle cx="5" cy="4" r="1"/>
      <circle cx="-12" cy="38" r="1"/>
      <circle cx="10" cy="38" r="1"/>
    </g>

    <!-- Libro abierto luminoso en las manos -->
    <g transform="translate(-38, 20)">
      <circle cx="4" cy="-2" r="22" fill="url(#bookGlow)"/>
      <path d="M-12 2 Q-4 -4 4 2 Q12 -4 20 2 L17 9 Q10 4 4 9 Q-2 4 -9 9 Z" fill="#fffef5" filter="url(#glow)"/>
      <path d="M4 2 L4 9" stroke="#d8b97c" stroke-width="0.9"/>
      <!-- Pequeño brote verde creciendo desde el libro -->
      <path d="M4 2 Q4 -6 2 -11" stroke="#7de39c" stroke-width="1.2" fill="none" stroke-linecap="round"/>
      <path d="M3 -7 Q-3 -10 -1 -14 Q4 -12 3 -7 Z" fill="#98f5b1"/>
      <path d="M4 -8 Q10 -12 9 -16 Q4 -14 4 -8 Z" fill="#b7ffd0"/>
    </g>
  </g>

  <!-- Corriente de ideas, chispas y aves de luz que nacen del libro hacia el mundo -->
  <path d="M226 306 Q196 272 204 232 Q212 194 252 166 Q284 144 312 138" fill="none" stroke="#fff6c7" stroke-width="1.4" stroke-dasharray="2 5" opacity="0.7" filter="url(#glow)"/>

  <!-- Aves luminosas volando hacia el horizonte -->
  <g fill="none" stroke="#fffaf0" stroke-width="1.3" stroke-linecap="round" filter="url(#glow)">
    <path d="M198 228 Q202 223 206 227 Q210 222 214 226"/>
    <path d="M214 192 Q219 186 224 191 Q229 185 234 190"/>
    <path d="M250 164 Q256 158 261 163 Q266 157 272 162"/>
    <path d="M288 142 Q293 137 297 141 Q301 136 306 140"/>
  </g>
  <!-- Aves lejanas frente al sol -->
  <g fill="none" stroke="#534966" stroke-width="1" stroke-linecap="round" opacity="0.65">
    <path d="M206 174 Q210 170 213 174 Q216 170 220 174"/>
    <path d="M222 166 Q225 163 228 166 Q231 163 234 166"/>
  </g>

  <!-- Flores y hierbas en primer plano -->
  <g stroke="#29634c" stroke-width="1.2" fill="none" stroke-linecap="round">
    <path d="M162 396 Q160 382 154 374"/>
    <path d="M168 398 Q170 382 175 375"/>
    <path d="M318 392 Q320 374 328 366"/>
    <path d="M326 394 Q325 378 318 370"/>
    <path d="M356 384 Q360 368 368 362"/>
    <path d="M116 392 Q112 376 105 368"/>
  </g>
  <g>
    <circle cx="154" cy="374" r="2.6" fill="#ffe599"/>
    <circle cx="175" cy="375" r="2.4" fill="#ffd1dc"/>
    <circle cx="328" cy="366" r="2.8" fill="#ffe599"/>
    <circle cx="318" cy="370" r="2.3" fill="#c7f5ff"/>
    <circle cx="368" cy="362" r="2.6" fill="#ffd1dc"/>
    <circle cx="105" cy="368" r="2.5" fill="#fff2b2"/>
    <circle cx="204" cy="372" r="2" fill="#ffe599"/>
    <circle cx="294" cy="364" r="2.2" fill="#ffd1dc"/>
    <circle cx="344" cy="348" r="2" fill="#fff2b2"/>
    <circle cx="132" cy="356" r="2" fill="#ffd1dc"/>
  </g>

  <!-- Luciérnagas cálidas conectando toda la escena -->
  <g fill="#fff6b8" filter="url(#glow)">
    <circle cx="184" cy="284" r="1.7" opacity="0.85"/>
    <circle cx="156" cy="236" r="1.4" opacity="0.8"/>
    <circle cx="212" cy="340" r="1.6" opacity="0.9"/>
    <circle cx="318" cy="286" r="1.8" opacity="0.85"/>
    <circle cx="352" cy="316" r="1.4" opacity="0.8"/>
    <circle cx="122" cy="288" r="1.5" opacity="0.75"/>
    <circle cx="292" cy="244" r="1.3" opacity="0.75"/>
    <circle cx="192" cy="176" r="1.5" opacity="0.8"/>
  </g>
</svg>