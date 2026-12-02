```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0a0a1a"/>
      <stop offset="48%" stop-color="#0a7a4a"/>
      <stop offset="52%" stop-color="#3a0a2a"/>
      <stop offset="100%" stop-color="#0a0a1a"/>
    </linearGradient>
    <linearGradient id="gs" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00ffff"/>
      <stop offset="50%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#ff00ff"/>
    </linearGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="4" result="b"/>
      <feComposite in="SourceGraphic" in2="b" operator="over"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#g)"/>
  <rect x="0" y="0" width="400" height="400" fill="none" stroke="url(#gs)" stroke-width="1" opacity="0.3"/>

  <!-- x: recibe tanto la barra superior derecha como la inferior izquierda (ley: ambos lados) -->
  <path d="M 70 70 L 200 70 L 200 200  M 200 200 L 330 330" fill="none" stroke="url(#gs)" stroke-width="8" stroke-linecap="round" filter="url(#glow)" opacity="0.95"/>
  <path d="M 330 70 L 200 200  M 200 200 L 70 330" fill="none" stroke="#ffffff" stroke-width="3" stroke-linecap="round" opacity="0.7"/>

  <!-- y: nunca tiene el codo inferior izquierdo (ley: nunca el doble giro) -->
  <path d="M 60 80 L 60 330 M 60 80 Q 70 160 200 200 Q 330 240 330 320" fill="none" stroke="url(#gs)" stroke-width="7" stroke-linecap="round" filter="url(#glow)" opacity="0.95"/>

  <!-- z: nunca transmite la cima (ley: recta intermedia imposible) -->
  <path d="M 70 260 L 330 260  M 70 260 L 200 330 L 330 260" fill="none" stroke="url(#gs)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)" opacity="0.95"/>
  <path d="M 70 260 L 200 190 L 330 260" fill="none" stroke="#ff8800" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>

  <!-- leyendas minimas -->
  <text x="200" y="380" text-anchor="middle" font-family="monospace" font-size="13" fill="url(#gs)" opacity="0.8">x/y/z imposibles</text>
  <circle cx="70.000001" cy="70" r="0.5" fill="#7fff7f"/>
</svg>
```