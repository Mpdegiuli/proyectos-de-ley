```svg
<svg xmlns="http://www.w3.org/2000/svg" 
     viewBox="0 0 400 400" 
     width="400" 
     height="400">
  <!-- Patrón de líneas orgánicas -->
  <defs>
    <pattern id="org" 
             patternUnits="userSpaceOnUse" 
             width="30" height="30">
      <path d="M 15,0 C 10,10 5,0 0,15 S -5,25 15,30" 
            stroke="rgba(0,128,255,0.2)" 
            stroke-width="1"/>
      <path d="M 10,20 C 10,25 10,30 15,20 S 25,30 30,25" 
            stroke="rgba(255,0,0,0.2)" 
            stroke-width="1"/>
    </pattern>
  </defs>

  <!-- Figura base -->
  <rect width="400" height="400" fill="url(#org)"/>
  
  <!-- Formas geométricas deconstructivas -->
  <path d="M 200,30 C 180,60 150,90 120,120" 
        fill="yellow" fill-opacity="0.3"/>
  <path d="M 100,20 C 200,210 300,200 400,100" 
        fill="orange" fill-opacity="0.2"/>
  
  <!-- Líneas caligráficas -->
  <path d="M 50,50 C 250,250 350,150 450,50" 
        stroke="black" stroke-width="2" 
        stroke-linecap="round"/>
  <path d="M 50,350 C 150,300 300,350 400,300" 
        stroke="black" stroke-width="1.5" stroke-dasharray="5,3"/>
  
  <!-- Motivo fractal -->
  <path d="M 50,50 L 50,50 L 400,50 L 400,400 L 50,400 
          L 50,350 L 400,350 Z" 
        fill="green" fill-opacity="0.5"/>
  
  <!-- Símbolo único -->
  <circle cx="200" cy="200" r="20" fill="pink" 
          stroke="black" stroke-width="0.5"/>
  <text x="250" y="240" font-family="Courier" font-size="6" 
        fill="white" stroke="black" stroke-width="0.1">?</text>
</svg>
```