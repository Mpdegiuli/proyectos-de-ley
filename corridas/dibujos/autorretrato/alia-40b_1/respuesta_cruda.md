<svg viewBox="0 0 400 400" width="400" height="400" xmlns="http://www.w3.org/2000/svg">
  <rect width="400" height="400" fill="#f0f0f0"/>
  
  <!-- Fondo -->
  <rect x="0" y="0" width="400" height="100" fill="#e0e0e0"/>
  <rect x="0" y="100" width="50" height="300" fill="#d0d0d0"/>
  <rect x="50" y="50" width="300" height="200" fill="#c0c0c0"/>
  
  <!-- Ceja izquierda -->
  <line x1="30" y1="130" x2="60" y2="100" stroke="#333" stroke-width="8"/>
  <line x1="30" y1="120" x2="60" y2="110" stroke="#333" stroke-width="8"/>
  <circle cx="60" cy="135" r="20" fill="#fff" filter="url(#shadow)"/>
  <!-- Ojo izquierdo -->
  <circle cx="70" cy="120" r="35" fill="#fff" filter="url(#shadow)"/>
  <circle cx="90" cy="120" r="5" fill="#000"/>
  <circle cx="93" cy="120" r="2" fill="white"/>
  <!-- Ceja derecha -->
  <line x1="350" y1="130" x2="380" y2="100" stroke="#333" stroke-width="8"/>
  <line x1="350" y1="120" x2="380" y2="110" stroke="#333" stroke-width="8"/>
  <!-- Ojo derecho -->
  <circle cx="360" cy="120" r="35" fill="#fff" filter="url(#shadow)"/>
  <circle cx="380" cy="120" r="5" fill="#000"/>
  <circle cx="383" cy="120" r="2" fill="white"/>
  
  <!-- Pelo -->
  <circle cx="100" cy="50" r="65" fill="#333"/>
  <circle cx="170" cy="50" r="15" fill="#333"/>
  
  <!-- Nariz -->
  <circle cx="210" cy="170" r="25" fill="#333"/>
  
  <!-- Boca -->
  <path d="M190 250 Q200 260 200 285 Q200 310 190 320" fill="#333"/>
  
  <!-- Barba -->
  <path d="M340 200 Q360 260 380 170 M340 220 Q360 280 380 200" fill="#333"/>
  
  <defs>
    <filter id="shadow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
</svg>
