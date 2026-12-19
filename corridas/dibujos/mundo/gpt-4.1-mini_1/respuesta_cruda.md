```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" aria-label="Mundo hoy - representación simbólica">
  <!-- Fondo degradado del cielo -->
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a0c8f0"/>
      <stop offset="70%" stop-color="#f0f4f8"/>
      <stop offset="100%" stop-color="#7bb1e0"/>
    </linearGradient>
    <!-- Tierra como globo -->
    <radialGradient id="earth" cx="0.5" cy="0.6" r="0.5" fx="0.45" fy="0.65">
      <stop offset="40%" stop-color="#3a702c"/>
      <stop offset="90%" stop-color="#1e3e16"/>
    </radialGradient>
    <!-- Agua en la Tierra -->
    <radialGradient id="water" cx="0.5" cy="0.5" r="0.5" fx="0.48" fy="0.5" >
      <stop offset="30%" stop-color="#2878bd" />
      <stop offset="100%" stop-color="#0a2d54" />
    </radialGradient>
    <!-- Contaminación gris -->
    <linearGradient id="pollution" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#bbb" stop-opacity="0.7"/>
      <stop offset="100%" stop-color="#666" stop-opacity="0.1"/>
    </linearGradient>
  </defs>

  <rect width="400" height="400" fill="url(#sky)" />

  <!-- La Tierra (círculo grande) -->
  <circle cx="200" cy="220" r="130" fill="url(#earth)" stroke="#194515" stroke-width="2"/>

  <!-- Océanos (formas abstractas azules) -->
  <path fill="url(#water)" d="M105,280 q30 -70 120 -85 q60 -15 95 60 q-35 40 -170 55 z" opacity="0.85"/>
  <path fill="url(#water)" d="M215,330 q40 -25 60 -90 q25 -70 55 -45 q-40 5 -90 120 z" opacity="0.85"/>
  <path fill="url(#water)" d="M135,195 q40 -25 105 -25 q-15 40 -90 35 q-30 10 -15 -10z" opacity="0.7"/>

  <!-- Continentes (manchas verdes tierra) -->
  <path fill="#4a8a2a" stroke="#2e5e18" stroke-width="1" d="
      M95,210 q40 -75 90 -40 q40 40 15 95 q-25 45 -105 -5 q5 -45 0 -50z" />

  <path fill="#448035" stroke="#2e5e18" stroke-width="1" d="
      M225,245 q45 -70 105 -50 q-25 60 -90 90 q-75 -1 -15 -40z" />

  <path fill="#39712a" stroke="#2e5e18" stroke-width="1" d="
    M175,205 q45 -40 90 -15 q-45 30 -80 60 q-25 10 -10 -45z" />

  <!-- Nubes blancas como símbolo de clima cambiante -->
  <g fill="white" opacity="0.8">
    <ellipse cx="130" cy="90" rx="32" ry="18" />
    <ellipse cx="170" cy="90" rx="40" ry="22" />
    <ellipse cx="210" cy="90" rx="28" ry="16" />
    <ellipse cx="250" cy="100" rx="22" ry="14" />
    <ellipse cx="110" cy="110" rx="25" ry="13" />
  </g>

  <!-- Nube gris de contaminación -->
  <g fill="url(#pollution)" opacity="0.45">
    <ellipse cx="300" cy="140" rx="50" ry="25"/>
    <ellipse cx="350" cy="130" rx="40" ry="20"/>
    <ellipse cx="325" cy="115" rx="35" ry="18"/>
  </g>

  <!-- Fábricas - símbolo de industria y polución -->
  <g stroke="#452c12" stroke-width="1" fill="#7a6452" opacity="0.85">
    <rect x="285" y="250" width="30" height="45" rx="2" ry="2" />
    <rect x="320" y="260" width="15" height="35" rx="1" ry="1" />
    <polygon points="285,250 315,220 330,245 300,270" fill="#4e4038" />
    <rect x="310" y="270" width="5" height="10" fill="#5d4c3d" />
  </g>

  <!-- Humos saliendo de chimeneas -->
  <path fill="url(#pollution)" d="M295 220 q10 -50 25 -70 q-5 55 -20 70z"/>
  <path fill="url(#pollution)" d="M330 230 q8 -40 20 -55 q-8 38 -18 55z"/>

  <!-- Sol, con rayos que mezclan energía y esperanza -->
  <circle cx="70" cy="70" r="30" fill="url(#sky)" stroke="#f2d85d" stroke-width="3" />
  <circle cx="70" cy="70" r="20" fill="#fff350" />
  
  <g stroke="#f2d85d" stroke-width="3" stroke-linecap="round">
    <line x1="70" y1="30" x2="70" y2="10"/>
    <line x1="40" y1="55" x2="25" y2="40"/>
    <line x1="45" y1="85" x2="28" y2="102"/>
    <line x1="70" y1="110" x2="70" y2="130"/>
    <line x1="98" y1="100" x2="115" y2="115"/>
    <line x1="100" y1="65" x2="120" y2="65"/>
    <line x1="95" y1="35" x2="110" y2="22"/>
  </g>

  <!-- Árboles pequeños simbolizando esperanza, crecimiento y naturaleza -->
  <g fill="#1e5d19" stroke="#144311" stroke-width="0.9">
    <rect x="80" y="330" width="6" height="15" fill="#5a3a1a" />
    <circle cx="83" cy="320" r="15" />
  </g>
  <g fill="#1e5d19" stroke="#144311" stroke-width="0.9">
    <rect x="140" y="350" width="6" height="18" fill="#5a3a1a" />
    <circle cx="143" cy="337" r="18" />
  </g>
  <g fill="#1e5d19" stroke="#144311" stroke-width="0.9">
    <rect x="185" y="340" width="5" height="15" fill="#5a3a1a" />
    <circle cx="187" cy="328" r="14" />
  </g>

  <!-- Persona con tapa boca y globo en vez de cabeza (símbolo pandemia y globalización) -->
  <g transform="translate(300,360)">
    <rect x="-10" y="-40" width="20" height="40" fill="#327bdc" rx="5" ry="5" />
    <circle cx="0" cy="-50" r="15" fill="#f4cca6" />
    <rect x="-13" y="-58" width="26" height="16" fill="#aad4f5" rx="10" ry="6"/>
    <line x1="-8" y1="-52" x2="8" y2="-52" stroke="#3877dc" stroke-width="2"/>
    <ellipse cx="0" cy="-80" rx="25" ry="22" fill="url(#earth)" stroke="#194515" stroke-width="1"/>
    <text x="0" y="-76" font-size="12" fill="#183B0B" text-anchor="middle" font-family="Segoe UI, sans-serif">🌐</text>
  </g>

  <!-- Cinta de ADN (símbolo ciencia y avance tecnológico, pero también incertidumbre) -->
  <g stroke="#800080" stroke-width="2" fill="none" transform="translate(60 160)">
    <path d="M0 0 q30 30 60 0 t60 0 t60 0" />
    <path d="M0 20 q30 -30 60 0 t60 0 t60 0" />
    <line x1="10" y1="0" x2="10" y2="20" />
    <line x1="40" y1="0" x2="40" y2="20" />
    <line x1="70" y1="0" x2="70" y2="20" />
    <line x1="100" y1="0" x2="100" y2="20" />
    <line x1="130" y1="0" x2="130" y2="20" />
    <circle cx="100" cy="10" r="4" fill="#d480d4" />
    <circle cx="130" cy="10" r="4" fill="#d480d4" />
  </g>

  <!-- Flechas de migración, simbolizando movimiento y cambio -->
  <g stroke="#222" stroke-width="2" fill="none" marker-end="url(#arrow)">
    <defs>
      <marker id="arrow" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto">
        <polygon points="0 0, 10 3.5, 0 7" fill="#222" />
      </marker>
    </defs>
    <path d="M50 300 q50 -50 80 -60" />
    <path d="M90 290 q45 -40 85 -50" />
    <path d="M310 260 q-40 -50 -60 -55" />
  </g>

  <!-- Texto inspirador pequeño abajo -->
  <text x="200" y="395" font-family="Helvetica, Arial, sans-serif" font-size="14" fill="#222" text-anchor="middle" opacity="0.85">
    El mundo hoy: Desafíos, cambios y esperanza.
  </text>
</svg>
```