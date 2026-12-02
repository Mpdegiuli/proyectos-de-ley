<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <title>Un mundo frágil, conectado y todavía fértil</title>
  <desc>Un planeta dividido entre vida y sequía, atravesado por redes y grietas, con un brote verde como señal de esperanza.</desc>
  <defs>
    <radialGradient id="bg" cx="50%" cy="38%" r="78%">
      <stop stop-color="#1e293b"/>
      <stop offset=".55" stop-color="#0f172a"/>
      <stop offset="1" stop-color="#030712"/>
    </radialGradient>
    <radialGradient id="ocean" cx="30%" cy="24%" r="82%">
      <stop stop-color="#22d3ee"/>
      <stop offset=".38" stop-color="#087ea4"/>
      <stop offset="1" stop-color="#082f49"/>
    </radialGradient>
    <linearGradient id="life" x1="0" y1="0" x2="100%" y2="100%">
      <stop stop-color="#a3e635"/>
      <stop offset=".48" stop-color="#22c55e"/>
      <stop offset="1" stop-color="#14532d"/>
    </linearGradient>
    <linearGradient id="dry" x1="0" y1="0" x2="100%" y2="100%">
      <stop stop-color="#fbbf24"/>
      <stop offset=".5" stop-color="#c26124"/>
      <stop offset="1" stop-color="#7c2d12"/>
    </linearGradient>
    <filter id="shadow" x="-40%" y="-40%" width="180%" height="190%">
      <feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000" flood-opacity=".65"/>
    </filter>
    <filter id="glow" x="-100%" y="-100%" width="300%" height="300%">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <clipPath id="clip"><circle cx="200" cy="200" r="112"/></clipPath>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>
  <circle cx="200" cy="190" r="163" fill="#0ea5e9" opacity=".035"/>

  <g fill="#cbd5e1">
    <circle cx="48" cy="54" r="1" opacity=".45"/>
    <circle cx="111" cy="31" r=".8" opacity=".5"/>
    <circle cx="323" cy="43" r="1.1" opacity=".4"/>
    <circle cx="363" cy="112" r=".7" opacity=".55"/>
    <circle cx="35" cy="213" r=".8" opacity=".35"/>
    <circle cx="346" cy="324" r="1" opacity=".4"/>
    <circle cx="92" cy="350" r=".7" opacity=".45"/>
    <circle cx="281" cy="365" r=".9" opacity=".35"/>
  </g>

  <g fill="none" stroke="#38bdf8" stroke-width=".7" opacity=".22">
    <path d="M42 93L83 122 65 171M337 75l-34 30 9 39M35 275l48-17 30 31M361 267l-45-9-25 32M123 38l17 36 38-15M284 34l-14 37 35 18"/>
    <path d="M42 93l24-39 44 12M337 75l26 37M35 275l-8 53 55-19M361 267l5 49-44-12" stroke-dasharray="3 5"/>
  </g>
  <g fill="#67e8f9" filter="url(#glow)">
    <circle cx="42" cy="93" r="2.2"/><circle cx="337" cy="75" r="2"/>
    <circle cx="35" cy="275" r="1.8"/><circle cx="361" cy="267" r="2.2"/>
    <circle cx="123" cy="38" r="1.6"/><circle cx="284" cy="34" r="1.7"/>
  </g>

  <ellipse cx="200" cy="204" rx="166" ry="64" transform="rotate(-24 200 204)" fill="none" stroke="#7dd3fc" stroke-width="1" stroke-opacity=".25"/>
  <ellipse cx="200" cy="204" rx="157" ry="73" transform="rotate(-24 200 204)" fill="none" stroke="#a5f3fc" stroke-width=".7" stroke-dasharray="2 9" stroke-opacity=".28"/>
  <circle cx="344" cy="131" r="4" fill="#e0f2fe" filter="url(#glow)"/>
  <circle cx="344" cy="131" r="8" fill="none" stroke="#67e8f9" opacity=".3"/>

  <g filter="url(#shadow)">
    <circle cx="200" cy="200" r="112" fill="url(#ocean)"/>
    <g clip-path="url(#clip)">
      <g fill="none" stroke="#cffafe" stroke-width=".7" opacity=".14">
        <ellipse cx="200" cy="200" rx="55" ry="112"/>
        <ellipse cx="200" cy="200" rx="96" ry="112"/>
        <path d="M89 157H311M88 200H312M95 245H305"/>
      </g>

      <path d="M101 141c17-22 45-29 64-19 13 7 12 21 1 29l-11 14 4 16c-12-3-21 4-26 18l-12 26-13-15c-8-14-3-29-10-41-7-11-7-20 3-28Z" fill="url(#life)"/>
      <path d="m119 224 13 25-8 27-14-13-5-24Z" fill="url(#life)" opacity=".85"/>
      <path d="M104 137c20-17 45-18 60-7" fill="none" stroke="#ecfccb" stroke-width="3" stroke-linecap="round" opacity=".3"/>

      <path d="M219 116c22-12 55-3 72 20l15 23-18 15-12 22 7 24-22 20-19-18-18-23-20-20-13-29 28-34Z" fill="url(#dry)"/>
      <path d="m278 216 22 20-4 31-22-9-14-22Z" fill="url(#dry)" opacity=".8"/>
      <path d="M220 117c25-8 50 0 67 15" fill="none" stroke="#fef3c7" stroke-width="3" stroke-linecap="round" opacity=".25"/>

      <path d="M91 117c36-25 76-31 112-29H88v29Zm218 0c-8-19-22-30-40-34 25 5 40 16 40 34Z" fill="#e0f2fe" opacity=".5"/>
      <path d="M92 286c34 24 71 30 109 26-38 9-77 3-109-26Zm216 0c-31 22-63 29-96 28 37 8 72 4 96-28Z" fill="#dbeafe" opacity=".28"/>

      <g fill="none" stroke="#67e8f9" stroke-width="1.2" opacity=".8">
        <path d="m117 153 27-16 15 29-25 25-13 21m29-40 20 4-5 24"/>
        <path d="m117 153 4 37 38-12m-23-41-3-18"/>
      </g>
      <g fill="#cffafe" filter="url(#glow)">
        <circle cx="117" cy="153" r="2.5"/><circle cx="144" cy="137" r="2.5"/>
        <circle cx="159" cy="166" r="2.5"/><circle cx="134" cy="191" r="2.5"/>
        <circle cx="121" cy="212" r="2"/><circle cx="172" cy="174" r="2"/>
      </g>

      <g fill="none" stroke="#713f12" stroke-width="1.5" stroke-linecap="round" opacity=".7">
        <path d="m231 157 13 12-11 11 15 14-9 15 13 11"/>
        <path d="m244 169-2 18 13 8m20-47-11 15 14 10-8 19m17-30-12 7"/>
      </g>
      <path d="M260 166c-8-8 1-15 3-23 7 8 12 14 8 22-2 5-6 7-11 1Z" fill="#fb923c"/>
      <path d="M262 163c-3-4 1-7 2-11 4 5 5 8 2 11Z" fill="#fef08a"/>
      <path d="M280 202c-6-6 1-12 3-18 6 6 9 11 6 17-2 4-5 5-9 1Z" fill="#f97316"/>
      <path d="M265 137c-8-9 7-13 1-23m20 52c-7-8 6-12 2-20" fill="none" stroke="#cbd5e1" stroke-width="3" stroke-linecap="round" opacity=".22"/>

      <path d="M96 181c24-13 45-10 62 1 19 13 42 12 62-1m-26 87c25-13 54-10 76 4" fill="none" stroke="#f0f9ff" stroke-width="7" stroke-linecap="round" opacity=".12"/>
      <path d="M205 88h107v224H225Z" fill="#020617" opacity=".1"/>
    </g>

    <circle cx="200" cy="200" r="112" fill="none" stroke="#bae6fd" stroke-width="1.5" stroke-opacity=".55"/>
    <path d="M116 123a112 112 0 0 1 143-32" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".2"/>
    <path d="m273 96-13 23 12 13-17 23 9 17-15 20m17-73 16 4-8 13m-24 20-15-2m30 38 14 5" fill="none" stroke="#e2e8f0" stroke-width="1.3" stroke-linejoin="round" opacity=".78"/>
  </g>

  <path d="M57 259c25 35 65 56 107 60m179-60c-20 29-48 49-80 60" fill="none" stroke="#67e8f9" stroke-width="1.2" stroke-linecap="round" opacity=".38"/>
  <g fill="#a5f3fc">
    <circle cx="57" cy="259" r="2.5"/><circle cx="343" cy="259" r="2.5"/>
    <circle cx="164" cy="319" r="2"/><circle cx="236" cy="319" r="2"/>
  </g>

  <g filter="url(#glow)">
    <path d="M200 91c0-13 3-23 9-32" fill="none" stroke="#86efac" stroke-width="3" stroke-linecap="round"/>
    <path d="M204 73c-12-1-18-7-17-17 11 0 18 6 17 17Z" fill="#4ade80"/>
    <path d="M205 65c0-11 6-18 17-19 2 11-4 19-17 19Z" fill="#a3e635"/>
    <path d="M201 83c-9 1-15-3-17-11 8-2 15 2 17 11Z" fill="#22c55e"/>
  </g>
  <circle cx="200" cy="91" r="5" fill="#bbf7d0" opacity=".35"/>
  <circle cx="200" cy="91" r="2" fill="#dcfce7"/>
</svg>