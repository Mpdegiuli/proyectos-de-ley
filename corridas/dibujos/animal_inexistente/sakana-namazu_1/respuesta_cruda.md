```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="g1" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#E8F9FF" />
      <stop offset="100%" stop-color="#A7E6F8" />
    </radialGradient>
    <linearGradient id="g2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#FF7EB3" />
      <stop offset="100%" stop-color="#FF758C" />
    </linearGradient>
    <linearGradient id="g3" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00DBDE" />
      <stop offset="100%" stop-color="#FC00FF" />
    </linearGradient>
    <linearGradient id="g4" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#FF9A9E" />
      <stop offset="100%" stop-color="#A18CD1" />
    </linearGradient>
    <filter id="f1" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="8" stdDeviation="8" flood-color="#000000" flood-opacity="0.15" />
    </filter>
    <filter id="f2" x="-30%" y="-30%" width="160%" height="160%">
      <feDropShadow dx="0" dy="3" stdDeviation="2" flood-color="#A339FF" flood-opacity="0.4" />
    </filter>
  </defs>

  <circle cx="200" cy="200" r="160" fill="url(#g1)" />

  <path d="M 200 325 L 140 360 M 200 325 L 260 360 M 200 330 L 80 345 M 200 330 L 320 345" stroke="#A7E6F8" stroke-width="2" stroke-linecap="round" opacity="0.5" />

  <g transform="translate(0, 10)">
    <path d="M 100 330 Q 130 345 150 330 Q 170 345 200 330 Q 230 345 250 330 Q 270 345 300 330" fill="none" stroke="#5CE1E6" stroke-width="12" stroke-linecap="round" />

    <path d="M 275 150 C 340 140, 370 210, 340 260 C 320 220, 290 200, 265 205 Z" fill="url(#g3)" filter="url(#f1)" />
    <path d="M 280 180 L 340 200" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.6" />
    <path d="M 275 200 L 330 220" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.6" />
    <path d="M 285 160 L 330 170" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.6" />

    <path d="M 125 150 C 60 140, 30 210, 60 260 C 80 220, 110 200, 135 205 Z" fill="url(#g3)" filter="url(#f1)" />
    <path d="M 120 180 L 60 200" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.6" />
    <path d="M 125 200 L 70 220" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.6" />
    <path d="M 115 160 L 70 170" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round" opacity="0.6" />

    <path d="M 185 75 C 160 50, 170 15, 185 35 C 195 55, 190 65, 190 65 Z" fill="url(#g2)" />
    <path d="M 215 75 C 240 50, 230 15, 215 35 C 205 55, 210 65, 210 65 Z" fill="url(#g2)" />

    <path d="M 150 130 Q 130 90 155 105" fill="none" stroke="#F7931E" stroke-width="3" stroke-linecap="round" />
    <path d="M 160 180 Q 110 160 140 195" fill="none" stroke="#F7931E" stroke-width="3" stroke-linecap="round" />
    <path d="M 250 130 Q 270 90 245 105" fill="none" stroke="#F7931E" stroke-width="3" stroke-linecap="round" />
    <path d="M 240 180 Q 290 160 260 195" fill="none" stroke="#F7931E" stroke-width="3" stroke-linecap="round" />

    <path d="M 150 130 Q 140 180 160 220 Q 160 270 145 310" fill="none" stroke="#5CE1E6" stroke-width="9" stroke-linecap="round" />
    <path d="M 160 220 L 145 310" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.6" />
    <polygon points="145,310 135,330 160,320" fill="#00C2CB" />
    <circle cx="135" cy="330" r="3.5" fill="#FFF700" />
    <circle cx="160" cy="320" r="3.5" fill="#FFF700" />
    <path d="M 140 295 A 5 5 0 0 1 150 295" fill="none" stroke="#FFF700" stroke-width="2" />

    <path d="M 250 130 Q 260 180 240 220 Q 240 270 255 310" fill="none" stroke="#5CE1E6" stroke-width="9" stroke-linecap="round" />
    <path d="M 240 220 L 255 310" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round" opacity="0.6" />
    <polygon points="255,310 240,320 265,330" fill="#00C2CB" />
    <circle cx="240" cy="320" r="3.5" fill="#FFF700" />
    <circle cx="265" cy="330" r="3.5" fill="#FFF700" />
    <path d="M 250 295 A 5 5 0 0 1 260 295" fill="none" stroke="#FFF700" stroke-width="2" />

    <path d="M 160 100 L 155 130 L 160 110 Z" fill="#FFD700" />
    <path d="M 240 100 L 245 130 L 240 110 Z" fill="#FFD700" />

    <ellipse cx="200" cy="180" rx="55" ry="70" fill="url(#g4)" filter="url(#f1)" />

    <g filter="url(#f2)">
      <circle cx="200" cy="150" r="28" fill="#111111" />
      <ellipse cx="190" cy="140" cx="210" cy="140" rx="8" ry="12" fill="#FFFFFF" />
      <ellipse cx="190" cx="210" cy="148" rx="14" ry="14" fill="#00FFFF" />
      <ellipse cx="188" cx="212" cy="148" rx="6" ry="6" fill="#000000" />
      <circle cx="186" cy="140" r="3" fill="#FFFFFF" />
      <circle cx="208" cy="140" r="3" fill="#FFFFFF" />
    </g>

    <path d="M 200.5 178 Q 200.5 195 210 208" fill="none" stroke="#F7931E" stroke-width="3.5" stroke-linecap="round" />
    <path d="M 199.5 178 Q 199.5 195 190 208" fill="none" stroke="#F7931E" stroke-width="3.5" stroke-linecap="round" />

    <ellipse cx="180" cy="240" rx="18" ry="14" fill="#FFD700" opacity="0.6" />
    <ellipse cx="200" cy="250" rx="18" ry="14" fill="#FFD700" opacity="0.6" />
    <ellipse cx="220" cy="240" rx="18" ry="14" fill="#FFD700" opacity="0.6" />

    <path d="M 190 235 A 10 10 0 0 1 200 245 A 10 10 0 0 1 210 235 A 10 10 0 0 1 220 245 A 10 10 0 0 1 230 235" fill="none" stroke="#FFF700" stroke-width="2.5" stroke-linecap="round" />

    <polygon points="200,205 196,218 205,212 195,212 204,218" fill="#FF00FF" transform="translate(0, 15)" />
    <polygon points="200,205 196,218 205,212 195,212 204,218" fill="#FF00FF" transform="translate(-12, 7) scale(0.9)" />
    <polygon points="200,205 196,218 205,212 195,212 204,218" fill="#FF00FF" transform="translate(12, 7) scale(0.9)" />
  </g>
</svg>
```