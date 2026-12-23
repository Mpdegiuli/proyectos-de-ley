<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0f1736"/>
      <stop offset="1" stop-color="#46558a"/>
    </linearGradient>
    <radialGradient id="halo">
      <stop offset="0.3" stop-color="#fff3c4" stop-opacity="0.45"/>
      <stop offset="1" stop-color="#fff3c4" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="pelo" cx="0.45" cy="0.3" r="0.8">
      <stop offset="0" stop-color="#f79a45"/>
      <stop offset="1" stop-color="#c9551c"/>
    </radialGradient>
  </defs>

  <rect width="400" height="400" fill="url(#cielo)"/>
  <circle cx="318" cy="76" r="70" fill="url(#halo)"/>
  <circle cx="318" cy="76" r="30" fill="#fdf1c7"/>
  <circle cx="308" cy="68" r="6" fill="#eddfae"/>
  <circle cx="327" cy="87" r="4" fill="#eddfae"/>

  <g fill="#fff">
    <circle cx="40" cy="50" r="2"/><circle cx="92" cy="98" r="1.3"/><circle cx="140" cy="36" r="1.8"/>
    <circle cx="205" cy="80" r="1.2"/><circle cx="245" cy="30" r="2"/><circle cx="370" cy="150" r="1.6"/>
    <circle cx="30" cy="150" r="1.4"/><circle cx="180" cy="135" r="1.5"/><circle cx="270" cy="140" r="1"/>
    <circle cx="375" cy="30" r="1.2"/>
  </g>

  <path d="M0 250 Q90 205 190 245 T400 232 V400 H0Z" fill="#aebbe0"/>
  <path d="M0 290 Q110 260 220 285 T400 275 V400 H0Z" fill="#e4eafa"/>
  <ellipse cx="205" cy="325" rx="155" ry="24" fill="#bcc8e8"/>

  <!-- cuerpo -->
  <path d="M75 290 C65 200 140 160 220 165 C305 170 355 230 340 290 C330 330 270 335 200 330 C130 332 80 325 75 290Z" fill="url(#pelo)"/>
  <path d="M250 205 C300 215 320 260 295 305" fill="none" stroke="#b34a18" stroke-width="4" stroke-linecap="round"/>

  <!-- orejas -->
  <path d="M100 232 L92 155 Q95 148 102 153 L160 207Z" fill="#d9641f"/>
  <path d="M108 218 L102 170 L141 207Z" fill="#4a2319"/>
  <path d="M170 207 L225 160 Q233 156 233 165 L222 240Z" fill="#d9641f"/>
  <path d="M184 209 L221 176 L213 225Z" fill="#4a2319"/>

  <!-- cabeza -->
  <path d="M82 265 C90 215 125 195 165 197 C210 198 238 230 244 268 C225 275 215 295 185 303 L150 325 Q140 331 130 324 L108 300 C98 292 88 282 82 265Z" fill="#ee8434"/>
  <path d="M82 265 C105 262 125 270 140 292 C150 270 190 258 244 268 C225 275 215 295 185 303 L150 325 Q140 331 130 324 L108 300 C98 292 88 282 82 265Z" fill="#fff5e8"/>

  <!-- ojos cerrados y nariz -->
  <g fill="none" stroke="#3a1c12" stroke-width="4" stroke-linecap="round">
    <path d="M108 252 Q119 263 132 256"/>
    <path d="M167 256 Q181 264 193 250"/>
  </g>
  <ellipse cx="140" cy="317" rx="12" ry="8" fill="#2b1610"/>
  <circle cx="136" cy="314" r="2.5" fill="#fff" opacity="0.6"/>

  <!-- cola -->
  <path d="M325 248 C375 290 345 350 270 350 C220 355 170 345 140 335 C170 320 190 300 240 297 C290 295 325 290 325 248Z" fill="#e2711f"/>
  <path d="M140 335 C170 320 190 300 232 298 L222 313 L238 320 L222 330 L232 348 C195 348 165 343 140 335Z" fill="#fff5e8"/>

  <g fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round">
    <path d="M250 135 h16 l-16 16 h16"/>
    <path d="M275 112 h11 l-11 11 h11" opacity="0.7"/>
  </g>

  <g fill="#fff" opacity="0.85">
    <circle cx="60" cy="210" r="3"/><circle cx="352" cy="205" r="2.5"/><circle cx="130" cy="120" r="2.5"/>
    <circle cx="300" cy="180" r="3"/><circle cx="45" cy="350" r="3"/><circle cx="360" cy="365" r="3.5"/>
  </g>
</svg>