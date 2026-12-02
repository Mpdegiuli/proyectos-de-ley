```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0f172a"/>
      <stop offset="1" stop-color="#1e293b"/>
    </linearGradient>
    <linearGradient id="lab" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#fde047"/>
      <stop offset="1" stop-color="#6366f1"/>
    </linearGradient>
    <linearGradient id="glow" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#fff" stop-opacity="0.95"/>
      <stop offset="0.5" stop-color="#a78bfa" stop-opacity="0.7"/>
      <stop offset="1" stop-color="#6366f1" stop-opacity="0.4"/>
    </linearGradient>
    <filter id="soft" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="1.6" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>

  <style>
    .cls{fill:url(#lab)}
    .cls2{fill:url(#glow)}
    .orn{animation:rot 20s linear infinite}
    @keyframes rot{to{transform:rotate(48deg)}}
    text{font-family:ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,Helvetica,Arial,sans-serif}
  </style>

  <rect width="400" height="400" fill="url(#bg)"/>

  <!-- Matriz misteriosa -->
  <g opacity="0.5" stroke="#475569" stroke-width="0.5" fill="none">
    <path d="M40 40h320M40 100h320M40 160h320M40 220h320M40 280h320M40 340h320"/>
    <path d="M40 40v320M100 40v320M160 40v320M220 40v320M280 40v320M340 40v320"/>
  </g>

  <!-- Símbolo: letra "Q'hal" inventada -->
  <g transform="translate(8,8)" filter="url(#soft)">
    <!-- Cuadrado alquímico base -->
    <path class="cls" d="
      M120 120
      L280 120
      L280 280
      L120 280
      Z"/>
    <!-- Débil corte interior -->
    <path class="cls2" opacity="0.6" d="
      M150 150
      L250 150
      L250 250
      L150 250
      Z"/>

    <!-- Serpiente pronunciada: gancho vertical exagerado -->
    <path class="cls" stroke="#fef08a" stroke-width="9" stroke-linecap="round" fill="none" d="
      M130 260
      C140 190, 170 140, 185 140
      C200 140, 225 160, 215 180
      C205 200, 175 200, 165 180
      C155 160, 130 150, 135 135
      C140 120, 165 115, 175 135"/>
    <circle class="cls2" r="5" cx="215" cy="180"/>
    <circle class="cls2" r="5" cx="135" cy="135"/>

    <!-- Espiral de tres giros (flecha invertida) -->
    <path class="cls" stroke="#c4fb7a" stroke-width="7" stroke-linecap="round" fill="none" d="
      M152 160
      C152 170, 162 172, 162 162
      C162 152, 172 152, 172 162
      C172 162, 172 172, 172 172
      C172 152, 162 152, 162 152"/>
    <circle class="cls2" r="6" cx="162" cy="172"/>

    <!-- Lunares pretéritos que anudan la forma -->
    <g transform="rotate(-18 200 145)">
      <path class="cls" stroke="#fde047" stroke-width="5" stroke-linecap="round" fill="none" d="
        M185 125
        C185 150, 210 170, 230 170
        C250 170, 250 140, 230 130
        C210 120, 190 120, 185 125"/>
    </g>

    <!-- Punto apical que separa -->
    <circle class="cls2" r="9" cx="150" cy="260"/>

    <!-- Cubierta ornamentada con triple abertura -->
    <path class="cls" stroke="#a78bfa" stroke-width="4" stroke-linecap="round" fill="none" d="
      M110 290
      C110 310, 130 325, 150 325
      C170 325, 170 300, 150 295
      C130 290, 110 290, 110 290"/>
    <path class="cls" stroke="#fde047" stroke-width="3" stroke-linecap="round" fill="none" d="
      M150 325
      C150 335, 165 335, 165 325"/>

    <!-- Líneas de respiro: ancla la letra al lienzo -->
    <g class="cls" stroke="#6366f1" stroke-width="2" stroke-linecap="round" fill="none" opacity="0.7">
      <path d="M120 355q0 -8 10 -8h30"/>
      <path d="M180 355q0 -8 10 -8h30"/>
      <path d="M240 355q0 -8 10 -8h30"/>
    </g>

    <!-- Rosquilla de guarda -->
    <g class="orn" stroke="#fde047" stroke-width="3" stroke-linecap="round" fill="none" opacity="0.85" transform="translate(200 375)">
      <circle r="30" stroke="#6366f1"/>
      <circle r="22" fill="none" opacity="0.5"/>
      <circle r="4" fill="#fbbf24"/>
    </g>
  </g>

  <!-- Etiqueta: nombre de la letra Iñológica -->
  <g>
    <text x="20" y="380" fill="#fde047" font-size="13" opacity="0.75">‘Q’hal’  —  letra no existente</text>
    <text x="360" y="380" fill="#a78bfa" font-size="11" text-anchor="end" opacity="0.7" text-decoration="line-through">grapheme fantasma</text>
  </g>
</svg>
```