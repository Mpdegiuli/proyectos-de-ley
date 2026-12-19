```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" >
  <!-- Cuerpo: mezcla de pez y pájaro -->
  <ellipse cx="200" cy="220" rx="120" ry="80" fill="#8ecae6" stroke="#023047" stroke-width="3"/>

  <!-- Escamas con forma de ojos para efecto extraño -->
  <g fill="#219ebc" stroke="#023047" stroke-width="1">
    <ellipse cx="150" cy="190" rx="15" ry="25" />
    <ellipse cx="180" cy="160" rx="12" ry="20" />
    <ellipse cx="210" cy="180" rx="20" ry="30" />
    <ellipse cx="240" cy="210" rx="15" ry="25" />
    <ellipse cx="170" cy="230" rx="12" ry="20" />
  </g>
  
  <!-- Cabeza: mezcla de ave con pico largo y ojos en ambas caras -->
  <path d="M140 180 Q 100 150 130 120 Q 165 100 195 130 Q 220 140 210 170 Q 200 180 180 190 Z" fill="#ffb703" stroke="#fb8500" stroke-width="3"/>
  
  <!-- Ojo frontal -->
  <circle cx="180" cy="140" r="15" fill="#fff"/>
  <circle cx="180" cy="140" r="7" fill="#023047"/>
  
  <!-- Ojo trasero (inviable en la realidad, frente a frente) -->
  <circle cx="130" cy="140" r="15" fill="#fff"/>
  <circle cx="130" cy="140" r="7" fill="#023047"/>
  
  <!-- Pico: pico largo medio reptil -->
  <path d="M195 130 L230 100 L225 90 L190 120 Z" fill="#fb8500" stroke="#cb410b" stroke-width="2"/>
  
  <!-- Alas de mariposa, pero en posición de aletas -->
  <g stroke="#023047" stroke-width="3" fill="url(#grad)"> 
    <path d="M200 220 Q 120 100 80 140 Q 100 180 140 200 Z"/>
    <path d="M200 220 Q 280 100 320 140 Q 300 180 260 200 Z"/>
  </g>
  
  <!-- Gradiente para alas/transparencia -->
  <defs>
    <linearGradient id="grad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffb703" stop-opacity="0.8" />
      <stop offset="100%" stop-color="#fb8500" stop-opacity="0.3" />
    </linearGradient>
  </defs>
  
  <!-- Patas de araña (8 patas) extravagantes -->
  <g stroke="#023047" stroke-width="4" fill="none">
    <path d="M140 280 L110 320"/>
    <path d="M150 290 L130 330"/>
    <path d="M160 300 L160 340"/>
    <path d="M170 310 L190 340"/>
    <path d="M230 280 L270 320"/>
    <path d="M220 290 L250 330"/>
    <path d="M210 300 L210 340"/>
    <path d="M200 310 L180 340"/>
  </g>
  
  <!-- Cola con plumas de pavo real, aunque la forma recuerda a un dragón -->
  <g>
    <ellipse cx="280" cy="260" rx="10" ry="40" fill="#219ebc" />
    <ellipse cx="310" cy="240" rx="15" ry="35" fill="#023047" />
    <ellipse cx="340" cy="260" rx="12" ry="30" fill="#ffd166" />
    <ellipse cx="360" cy="230" rx="10" ry="25" fill="#fb8500" />
    <ellipse cx="380" cy="270" rx="8" ry="20" fill="#ffb703" />
  </g>
  
  <!-- Estrellas al rededor para ambiente extraño -->
  <g fill="#ffd166">
    <circle cx="70" cy="50" r="3"/>
    <circle cx="350" cy="70" r="2"/>
    <circle cx="300" cy="30" r="2.5"/>
    <circle cx="50" cy="120" r="3"/>
    <circle cx="380" cy="130" r="2"/>
  </g>
</svg>
```