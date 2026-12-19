```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" >
  <!-- Fondo -->
  <rect width="400" height="400" fill="#ddeefc"/>
  
  <!-- Cuerpo: combinación de formas orgánicas -->
  <ellipse cx="200" cy="220" rx="90" ry="140" fill="#8fbf8f" stroke="#476b47" stroke-width="4"/>
  
  <!-- Patas: 4 patas con dedos garras -->
  <!-- Pata delantera izquierda -->
  <g>
    <ellipse cx="130" cy="330" rx="25" ry="60" fill="#7da47d" stroke="#476b47" stroke-width="3" />
    <!-- Dedos garra -->
    <ellipse cx="115" cy="385" rx="8" ry="17" fill="#5e7a5e" />
    <ellipse cx="140" cy="385" rx="8" ry="17" fill="#5e7a5e" />
  </g>
  <!-- Pata delantera derecha -->
  <g>
    <ellipse cx="270" cy="330" rx="25" ry="60" fill="#7da47d" stroke="#476b47" stroke-width="3" />
    <!-- Dedos garra -->
    <ellipse cx="255" cy="385" rx="8" ry="17" fill="#5e7a5e" />
    <ellipse cx="280" cy="385" rx="8" ry="17" fill="#5e7a5e" />
  </g>
  
  <!-- Pata trasera izquierda -->
  <g>
    <ellipse cx="120" cy="180" rx="30" ry="80" fill="#7da47d" stroke="#476b47" stroke-width="3" />
    <!-- Dedos garra -->
    <ellipse cx="95" cy="255" rx="10" ry="20" fill="#5e7a5e" />
    <ellipse cx="145" cy="255" rx="10" ry="20" fill="#5e7a5e" />
  </g>
  <!-- Pata trasera derecha -->
  <g>
    <ellipse cx="280" cy="180" rx="30" ry="80" fill="#7da47d" stroke="#476b47" stroke-width="3" />
    <!-- Dedos garra -->
    <ellipse cx="255" cy="255" rx="10" ry="20" fill="#5e7a5e" />
    <ellipse cx="305" cy="255" rx="10" ry="20" fill="#5e7a5e" />
  </g>
  
  <!-- Cuello: delgado y curvado -->
  <path d="M 170 130 Q 195 60 215 130" fill="#8fbf8f" stroke="#476b47" stroke-width="4"/>
  
  <!-- Cabeza: forma ovoide con orejas puntiagudas -->
  <ellipse cx="200" cy="60" rx="55" ry="50" fill="#9fd89f" stroke="#476b47" stroke-width="4"/>
  <path d="M155 20 Q 140 15 150 45 Q 160 35 155 20 Z" fill="#7da47d" stroke="#476b47" stroke-width="2"/>
  <path d="M245 20 Q 260 15 250 45 Q 240 35 245 20 Z" fill="#7da47d" stroke="#476b47" stroke-width="2"/>
  
  <!-- Ojos: grandes, ovalados y con iris vertical -->
  <ellipse cx="170" cy="55" rx="18" ry="30" fill="#f0f8ff" stroke="#2e3e2e" stroke-width="2"/>
  <ellipse cx="230" cy="55" rx="18" ry="30" fill="#f0f8ff" stroke="#2e3e2e" stroke-width="2"/>
  
  <ellipse cx="170" cy="55" rx="10" ry="20" fill="#236b23"/>
  <ellipse cx="230" cy="55" rx="10" ry="20" fill="#236b23"/>
  
  <rect x="165" y="40" width="10" height="30" fill="#143914" rx="3" ry="6"/>
  <rect x="225" y="40" width="10" height="30" fill="#143914" rx="3" ry="6"/>
  
  <!-- Nariz: triangular y rosada -->
  <polygon points="195,80 205,80 200,90" fill="#d288a3" stroke="#7a4761" stroke-width="1.5"/>
  
  <!-- Boca: curvada con dientes -->
  <path d="M 165 100 Q 200 120 235 100" fill="none" stroke="#7a4761" stroke-width="3" stroke-linecap="round"/>
  <rect x="185" y="100" width="10" height="8" fill="#eee"/>
  <rect x="205" y="100" width="10" height="8" fill="#eee"/>
  
  <!-- Bigotes: curvos y gruesos -->
  <path d="M 140 90 Q 120 85 130 95" stroke="#476b47" stroke-width="3" fill="none" />
  <path d="M 140 100 Q 120 105 130 110" stroke="#476b47" stroke-width="3" fill="none" />
  
  <path d="M 260 90 Q 280 85 270 95" stroke="#476b47" stroke-width="3" fill="none" />
  <path d="M 260 100 Q 280 105 270 110" stroke="#476b47" stroke-width="3" fill="none" />
  
  <!-- Cola: espiral con plumas -->
  <g transform="translate(295 250)">
    <path d="M0 0 C 40 -50, 80 50, 20 60 S 60 60, 10 25" fill="none" stroke="#6b8c4d" stroke-width="6" />
    <path d="M10 25 Q 15 10, 30 10" fill="none" stroke="#4d6b33" stroke-width="5" />
    <path d="M20 60 Q 30 75, 50 80" fill="none" stroke="#4d6b33" stroke-width="5" />
    <ellipse cx="45" cy="70" rx="12" ry="25" fill="#8fbf8f" stroke="#4d6b33" stroke-width="3" />
    <ellipse cx="57" cy="50" rx="10" ry="18" fill="#7da47d" stroke="#4d6b33" stroke-width="3" />
    <ellipse cx="77" cy="55" rx="8" ry="15" fill="#6b8c4d" stroke="#4d6b33" stroke-width="3" />
  </g>
  
  <!-- Detalles blanquecinos en el cuerpo -->
  <circle cx="180" cy="250" r="6" fill="#e7f5e7" />
  <circle cx="220" cy="280" r="8" fill="#e7f5e7" />
  <circle cx="190" cy="290" r="5" fill="#e7f5e7" />
  
  <!-- Marcas negras en la cara -->
  <path d="M 160 40 Q 170 35 175 45" stroke="#2e3e2e" stroke-width="3" fill="none" />
  <path d="M 230 40 Q 220 35 215 45" stroke="#2e3e2e" stroke-width="3" fill="none" />
  
  <!-- Pupilas brillantes -->
  <circle cx="168" cy="54" r="5" fill="#c5ffc5" />
  <circle cx="228" cy="54" r="5" fill="#c5ffc5" />
  
  <!-- Sombreado suave -->
  <radialGradient id="gradCuerpo" cx="0.5" cy="0.5" r="0.7">
    <stop offset="0%" stop-color="#9fe29f" stop-opacity="0.7" />
    <stop offset="100%" stop-color="#5a865a" stop-opacity="0.7" />
  </radialGradient>
  <ellipse cx="200" cy="220" rx="90" ry="140" fill="url(#gradCuerpo)" opacity="0.3" />
</svg>
```