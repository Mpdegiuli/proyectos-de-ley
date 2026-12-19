```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" >
  <defs>
    <!-- Definir un patrón de triángulos entrelazados -->
    <pattern id="interlace" x="0" y="0" width="40" height="35" patternUnits="userSpaceOnUse" patternTransform="rotate(30)">
      <polygon points="20,0 40,35 0,35" fill="#a3c4dc" />
      <polygon points="20,35 40,0 0,0" fill="#d9f0fc" />
    </pattern>
    <!-- Definir un filtro de sombra multi-capa para profundidad -->
    <filter id="multiShadow" x="-50%" y="-50%" width="200%" height="200%" >
      <feDropShadow dx="2" dy="2" stdDeviation="1" flood-color="#333" flood-opacity="0.3"/>
      <feDropShadow dx="-2" dy="2" stdDeviation="1" flood-color="#555" flood-opacity="0.2"/>
      <feDropShadow dx="0" dy="4" stdDeviation="3" flood-color="#222" flood-opacity="0.15"/>
      <feBlend in="SourceGraphic" in2="blurOut" mode="normal"/>
    </filter>
    <!-- Degradado para efecto de luz -->
    <radialGradient id="lightGlow" cx="0.5" cy="0.5" r="0.6" fx="0.5" fy="0.5">
      <stop offset="0%" stop-color="#fff" stop-opacity="0.75" />
      <stop offset="100%" stop-color="#0d3a5e" stop-opacity="0" />
    </radialGradient>
  </defs>

  <!-- Fondo de patrón entrelazado -->
  <rect width="400" height="400" fill="url(#interlace)" />

  <!-- Estructura base: un hiperboloide isométrico, usando curvas de Bézier -->
  <g filter="url(#multiShadow)" transform="translate(200,200) scale(1.6)">
    <!-- Ejes centrales -->
    <line x1="0" y1="-110" x2="0" y2="110" stroke="#123c58" stroke-width="2" />
    <line x1="-110" y1="0" x2="110" y2="0" stroke="#123c58" stroke-width="2" />

    <!-- Curvas hiperboloides: dos "cintas" cruzadas en 3D -->
    <path d="M -90,-90 C -30,0 30,0 90,90" stroke="#054a73" stroke-width="4" fill="none" />
    <path d="M -90,90 C -30,0 30,0 90,-90" stroke="#054a73" stroke-width="4" fill="none" />
    <path d="M -90,-20 C -40,40 40,40 90,-20" stroke="#0678a9" stroke-width="6" fill="none" stroke-linecap="round"/>
    <path d="M -90,20 C -40,-40 40,-40 90,20" stroke="#0678a9" stroke-width="6" fill="none" stroke-linecap="round"/>

    <!-- Superficie superior (cara visible) con degradado de glow -->
    <ellipse cx="0" cy="0" rx="90" ry="40" fill="url(#lightGlow)" />

    <!-- líneas internas para dar entidad visual -->
    <g stroke="#085c91" stroke-width="1.3" stroke-opacity="0.7">
      <path d="M -80,-35 Q 0,0 80,-35" fill="none"/>
      <path d="M -70,-10 Q 0,25 70,-10" fill="none"/>
      <path d="M -70,10 Q 0,-25 70,10" fill="none"/>
      <path d="M -80,35 Q 0,0 80,35" fill="none"/>
    </g>

  </g>

  <!-- Agregar 5 orbes translúcidos/esféricos con halos y sombras únicas -->
  <circle cx="90" cy="320" r="26" fill="url(#lightGlow)" filter="url(#multiShadow)" opacity="0.84" />
  <circle cx="90" cy="320" r="18" fill="#3090c7" opacity="0.9" />
  <circle cx="115" cy="355" r="18" fill="url(#lightGlow)" filter="url(#multiShadow)" opacity="0.8" />
  <circle cx="115" cy="355" r="12" fill="#a8cdf2" opacity="0.75" />
  <circle cx="70" cy="355" r="16" fill="url(#lightGlow)" filter="url(#multiShadow)" opacity="0.72" />
  <circle cx="70" cy="355" r="10" fill="#437ecb" opacity="0.85" />

  <!-- Un grupo de pequeños puntos tipo "constelación" con brillo sutil-->
  <g fill="#d0e6ff" stroke="none">
    <circle cx="320" cy="50" r="3" opacity="0.8"/>
    <circle cx="287" cy="65" r="2" opacity="0.6"/>
    <circle cx="350" cy="80" r="2.5" opacity="0.7"/>
    <circle cx="305" cy="105" r="3" opacity="0.9"/>
    <circle cx="335" cy="120" r="1.8" opacity="0.55"/>
    <circle cx="290" cy="130" r="2.2" opacity="0.65"/>
    <circle cx="328" cy="140" r="2" opacity="0.72"/>
  </g>

  <!-- Un "camino de luz" orgánico y curvo -->
  <path d="M 40,380 Q 120,320 200,350 T 360,320" fill="none" stroke="#a3d0ff" stroke-width="7" stroke-linecap="round" opacity="0.18" />
  <path d="M 45,375 Q 125,315 205,345 T 355,315" fill="none" stroke="#2077ee" stroke-width="3" stroke-linecap="round" opacity="0.22" />

  <!-- Texto abstracto generado con líneas en script SVG, que se ve como "arte alienígena" -->
  <g stroke="#2a6597" stroke-width="2" fill="none" transform="translate(50 50) scale(0.9)">
    <!-- Creacion de símbolos con líneas -->
    <path d="M0,0 l20,10 l-20,10 Z" fill="#4a8ecc" />
    <path d="M40,0 L40,20 M40,20 L20,10 L40,0" />
    <path d="M70,0 l0,20 l-20,-10 Z" />
    <path d="M100,0 Q110,15 100,30" />
    <path d="M140,0 Q125,15 140,30" />
    <path d="M170,0 L190,20 L170,40" />
  </g>

</svg>
```