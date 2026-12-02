

s un lienzo cuadrado (viewBox="0 0 400 400"), en no más de 8.000 caracteres. Podés usar cualquier elemento del SVG, pero no imágenes externas ni scripts. Todo lo demás lo decis vos.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0b1a3a"/>
      <stop offset="100%" stop-color="#3a5a7a"/>
    </linearGradient>
    <radialGradient id="moonGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#fff9c4" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#fff9c4" stop-opacity="0"/>
    </radialGradient>
  </defs>
  
  <!-- Fondo cielo -->
  <rect width="400" height="400" fill="url(#sky)"/>
  
  <!-- Luna con glow -->
  <circle cx="300" cy="100" r="60" fill="url(#moonGlow)"/>
  <circle cx="300" cy="100" r="25" fill="#fff9c4"/>
  
  <!-- Estrellas -->
  <g fill="#fff" opacity="0.8">
    <circle cx="50" cy="60" r="1.5"/>
    <circle cx="80" cy="40" r="2"/>
    <circle cx="120" cy="80" r="1"/>
    <circle cx="160" cy="30" r="1.5"/>
    <circle cx="200" cy="70" r="2"/>
    <circle cx="250" cy="50" r="1"/>
    <circle cx="350" cy="40" r="1.5"/>
    <circle cx="380" cy="80" r="2"/>
    <circle cx="60" cy="120" r="1"/>
    <circle cx="140" cy="140" r="1.5"/>
    <circle cx="220" cy="120" r="1"/>
    <circle cx="320" cy="150" r="1.5"/>
  </g>
  
  <!-- Montañas atrás -->
  <path d="M0 280 L60 220 L120 250 L180 200 L240 240 L300 210 L360 230 L400 220 L400 350 L0 350 Z" fill="#1a2a4a"/>
  
  <!-- Montañas al frente -->
  <path d="M0 300 L50 340 L120 290 L180 350 L250 280 L320 320 L400 290 L400 400 L0 400 Z" fill="#0f1a2f"/>
  
  <!-- Silueta árbol izquierda -->
  <g fill="#0a1220">
    <rect x="45" y="340" width="10" height="40"/>
    <polygon points="50,290 20,340 80,340"/>
    <polygon points="50,300 25,330 75,330"/>
    <polygon points="50,315 30,335 70,335"/>
  </g>
  
  <!-- Silueta árbol derecho -->
  <g fill="#0a1220">
    <rect x="335" y="340" width="10" height="40"/>
    <polygon points="340,290 310,340 370,340"/>
    <polygon points="340,300 315,330 365,330"/>
    <polygon points="340,315 320,335 360,335"/>
  </g>
  
  <!-- líneas de horizonte -->
  <rect x="160" y="280" width="80" height="3" fill="#0f1a2f" opacity="0.5"/>
  <rect x="170" y="290" width="60" height="2" fill="#0f1a2f" opacity="0.5"/>
  
  <style>
    @media (prefers-reduced-motion: no-preference) {
      .twinkle { animation: tw 3s ease-in-out infinite; }
      @keyframes tw {
        0%,100% { opacity: 0.3; }
        50% { opacity: 1; }
      }
    }
  </style>
  <circle class="twinkle" cx="50" cy="60" r="1.5" style="animation-delay:0s"/>
  <circle class="twinkle" cx="120" cy="80" r="1" style="animation-delay:1s"/>
  <circle class="twinkle" cx="200" cy="70" r="2" style="animation-delay:1.5s"/>
  <circle class="twinkle" cx="350" cy="40" r="1.5" style="animation-delay:2s"/>
</svg>
```