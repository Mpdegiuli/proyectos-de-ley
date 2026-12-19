<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="lg" cx="50%" cy="50%" r="90%" fx="60%" fy="60%">
      <stop offset="0%" stop-color="#ffb347"/>
      <stop offset="90%" stop-color="#ffcc80"/>
      <stop offset="100%" stop-color="#ffa500"/>
    </radialGradient>
    <linearGradient id="lg2" x1="0" y1="0" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1a237e"/>
      <stop offset="100%" stop-color="#3949ab"/>
    </linearGradient>
    <filter id="softShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="10" stdDeviation="8" flood-color="#222" flood-opacity="0.35"/>
    </filter>
  </defs>
  <rect width="400" height="400" fill="#fcfbe3"/>
  <g filter="url(#softShadow)">
    <!-- Círculo principal con abertura -->
    <path d="M200 70
      A130 130 0 1 1 201 70
      M200 110
      A90 90 0 1 0 200 290
      Z"
      fill="url(#lg)"
      stroke="#a15f20"
      stroke-width="5"
    />
    <!-- Trazo vertical central ligeramente curvo, abierto abajo-->
    <path
      d="M200 100 C215 170 185 270 200 320"
      fill="none"
      stroke="url(#lg2)"
      stroke-width="14"
      stroke-linecap="round"/>
    <!-- Línea curva transversal (de derecha a izquierda, "cortando" la letra) -->
    <path
      d="M270 215 Q220 195 130 205"
      fill="none"
      stroke="#283593"
      stroke-width="12"
      stroke-linecap="round"/>
    <!-- Puntos decorativos internos -->
    <circle cx="235" cy="185" r="9" fill="#4fc3f7" opacity="0.7"/>
    <circle cx="163" cy="242" r="7" fill="#ffc107" opacity="0.7"/>
    <!-- "Antena" arriba-->
    <path d="M200 70 Q210 35 230 52"
      fill="none"
      stroke="#1a237e"
      stroke-width="7"
      stroke-linecap="round"/>
    <circle cx="233" cy="51" r="6" fill="#f50057"/>
  </g>
</svg>