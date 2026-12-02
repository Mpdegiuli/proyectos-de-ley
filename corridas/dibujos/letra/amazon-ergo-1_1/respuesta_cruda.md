<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <title>Letra A dorada</title>
  <defs>
    <radialGradient id="fondo" cx="50%" cy="32%" r="80%">
      <stop offset="0" stop-color="#293760"/>
      <stop offset=".55" stop-color="#141b35"/>
      <stop offset="1" stop-color="#080b18"/>
    </radialGradient>
    <linearGradient id="oro" x1="0" y1="0" x2="100%" y2="100%">
      <stop offset="0" stop-color="#fff0ae"/>
      <stop offset=".25" stop-color="#e8bd5c"/>
      <stop offset=".52" stop-color="#fff0a6"/>
      <stop offset=".78" stop-color="#c88932"/>
      <stop offset="1" stop-color="#f4cf70"/>
    </linearGradient>
    <linearGradient id="base" x1="0" y1="0" x2="100%" y2="0">
      <stop offset="0" stop-color="#e7bd5c" stop-opacity="0"/>
      <stop offset=".5" stop-color="#ffe8a3"/>
      <stop offset="1" stop-color="#e7bd5c" stop-opacity="0"/>
    </linearGradient>
    <filter id="sombra" x="-30%" y="-30%" width="160%" height="180%">
      <feDropShadow dx="0" dy="12" stdDeviation="10" flood-color="#000000" flood-opacity=".6"/>
    </filter>
    <filter id="brillo" x="-200%" y="-200%" width="500%" height="500%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <rect width="400" height="400" rx="34" fill="url(#fondo)"/>
  <circle cx="200" cy="194" r="145" fill="none" stroke="#f5d788" stroke-opacity=".1"/>
  <circle cx="200" cy="194" r="128" fill="none" stroke="#f5d788" stroke-opacity=".08" stroke-dasharray="2 12" stroke-linecap="round"/>

  <path d="M44 104V44h60M296 44h60v60M44 296v60h60M296 356h60v-60"
        fill="none" stroke="#e9c775" stroke-width="2" stroke-opacity=".35" stroke-linecap="round"/>

  <g fill="#ffe9a6">
    <circle cx="85" cy="142" r="1.7" opacity=".65"/>
    <circle cx="316" cy="164" r="1.4" opacity=".55"/>
    <circle cx="111" cy="87" r="1.2" opacity=".45"/>
    <circle cx="290" cy="267" r="1.6" opacity=".5"/>
    <circle cx="66" cy="246" r="1" opacity=".4"/>
  </g>

  <ellipse cx="200" cy="342" rx="112" ry="13" fill="#000000" opacity=".28"/>

  <g filter="url(#sombra)">
    <path d="M200 62 329 330h-69l-28-62h-64l-28 62H71L200 62Z
             M200 145l-22 49h44l-22-49Z"
          fill="url(#oro)" fill-rule="evenodd"
          stroke="#ffeaa4" stroke-width="2" stroke-linejoin="round"/>
    <path d="M193 94 105 306" fill="none" stroke="#fff8d5" stroke-width="5"
          stroke-linecap="round" opacity=".42"/>
    <path d="M213 103 293 303" fill="none" stroke="#8f571d" stroke-width="3"
          stroke-linecap="round" opacity=".25"/>
  </g>

  <path d="M91 350h218" stroke="url(#base)" stroke-width="2" stroke-linecap="round"/>
  <circle cx="200" cy="350" r="3" fill="#ffe7a0"/>

  <g transform="translate(302 86)" filter="url(#brillo)">
    <path d="M0-15 3-3 15 0 3 3 0 15-3 3-15 0-3-3Z" fill="#fff2bd"/>
    <circle r="3" fill="#ffffff"/>
  </g>
  <path d="M92 278v12M86 284h12" stroke="#f8dda0" stroke-width="1.5"
        stroke-linecap="round" opacity=".6"/>
</svg>