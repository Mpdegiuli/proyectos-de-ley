<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <!-- Fondo circular -->
  <circle cx="200" cy="200" r="200" fill="#eef6ff"/>
  
  <!-- Figura central original: espiral de triángulos creciendo -->
  <g>
    <defs>
      <linearGradient id="grad" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0%" stop-color="#2f80ed"/>
        <stop offset="70%" stop-color="#56ccf2"/>
        <stop offset="100%" stop-color="#fff"/>
      </linearGradient>
    </defs>
    <g id="spiral">
      <!-- Espiral de triángulos, colores alternados -->
      <g>
        <g id="tris">
        </g>
        <script type="application/ecmascript"><![CDATA[
          // Este script no será ejecutado en SVG puro; es decorativo
        ]]></script>
      </g>
      <!-- El patrón se hace a mano en vez de con un script -->
      <g>
        <polygon fill="url(#grad)" points="200,200 210,205 208,220"/>
        <polygon fill="#543786" points="200,200 217,213 216,230"/>
        <polygon fill="#e17055" points="200,200 226,221 229,240"/>
        <polygon fill="#00b894" points="200,200 237,226 243,247"/>
        <polygon fill="#fdcb6e" points="200,200 248,228 257,251"/>
        <polygon fill="#5f27cd" points="200,200 260,227 272,252"/>
        <polygon fill="#00d2d3" points="200,200 271,224 285,250"/>
        <polygon fill="#ff7675" points="200,200 282,218 298,245"/>
        <polygon fill="#b39ddb" points="200,200 292,210 310,239"/>
        <polygon fill="#fab1a0" points="200,200 301,200 321,232"/>
      </g>
      <!-- Espiral negra sobre los triángulos -->
      <polyline fill="none" stroke="#191825" stroke-width="2.5" stroke-linecap="round" points="200,200 213,207 228,221 243,239 259,246 276,250 291,243 307,227"/>
    </g>
  </g>
  
  <!-- Nube superior con formas circulares -->
  <g opacity="0.4">
    <ellipse cx="120" cy="80" rx="50" ry="24" fill="#fff"/>
    <ellipse cx="170" cy="70" rx="33" ry="16" fill="#eaf9ff"/>
    <ellipse cx="90" cy="98" rx="28" ry="14" fill="#dde9fa"/>
    <ellipse cx="145" cy="100" rx="20" ry="9" fill="#cbeafc"/>
  </g>
  
  <!-- Nube inferior derecha -->
  <g opacity="0.34">
    <ellipse cx="300" cy="350" rx="50" ry="17" fill="#fff"/>
    <ellipse cx="255" cy="345" rx="25" ry="9" fill="#cbeafc"/>
    <ellipse cx="331" cy="360" rx="19" ry="7.5" fill="#dde9fa"/>
  </g>
  
  <!-- "Ojo" místico en el centro de la espiral -->
  <ellipse cx="200" cy="200" rx="24" ry="14" fill="#fafcfd" stroke="#d1dbe7" stroke-width="2"/>
  <ellipse cx="200" cy="200" rx="11" ry="7" fill="#34ace0"/>
  <ellipse cx="200" cy="200" rx="4" ry="2.5" fill="#191825"/>
  <circle cx="202.2" cy="199" r="1.2" fill="#fff" opacity="0.5"/>
  <!-- Rayos luminosos del "ojo" -->
  <g>
    <line x1="200" y1="185" x2="200" y2="168" stroke="#e17055" stroke-width="2"/>
    <line x1="200" y1="215" x2="200" y2="232" stroke="#e17055" stroke-width="2"/>
    <line x1="212" y1="191" x2="225" y2="180" stroke="#bfd9ff" stroke-width="2"/>
    <line x1="188" y1="208" x2="175" y2="220" stroke="#bfd9ff" stroke-width="2"/>
    <line x1="190" y1="192" x2="176" y2="179" stroke="#ffd877" stroke-width="2"/>
    <line x1="210" y1="207" x2="224" y2="218" stroke="#ffd877" stroke-width="2"/>
  </g>
  
  <!-- Bordes decorativos: pequeños triángulos hacia adentro -->
  <g>
    <polygon points="35,37 55,61 28,64" fill="#6495ed" opacity="0.7"/>
    <polygon points="370,37 377,64 352,61" fill="#fdcb6e" opacity="0.7"/>
    <polygon points="365,370 352,344 375,340" fill="#6acfbc" opacity="0.7"/>
    <polygon points="37,365 28,340 55,344" fill="#ea8685" opacity="0.7"/>
  </g>
  
  <!-- "Sello": símbolo caligráfico único abajo a la izquierda -->
  <g>
    <ellipse cx="83" cy="343" rx="17" ry="8" fill="#737373" opacity="0.2"/>
    <path d="M74 339 Q77 338 80 342 Q82 346 86 340 Q89 335 91 344 Q92 350 96 340" fill="none" stroke="#48367f" stroke-width="2.1" stroke-linecap="round"/>
    <path d="M81 349 Q87 356 93 347" fill="none" stroke="#48367f" stroke-width="2"/>
    <circle cx="89" cy="345" r="1.2" fill="#48367f"/>
  </g>
</svg>
