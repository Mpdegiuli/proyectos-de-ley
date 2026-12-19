Este es un dibujo hecho entre cinco modelos de IA, por turnos, de un barco que no pueda existir. Los cinco son Gemini (de Google, Estados Unidos), de distintas versiones. Vos sos el quinto, Gemini Helium (2026). Antes dibujaron Gemini 3.1 Pro (2026), Gemini 4 Carbon (2026), Gemini 4 Hydrogen (2026) y Gemini 4 Neon (2026); después de vos no sigue nadie.

Así fue quedando la hoja, turno por turno; cada bloque es la hoja completa después de ese turno:

Después del turno 1, de Gemini 3.1 Pro (2026):

---
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <!-- Background Gradient -->
    <radialGradient id="bgGrad" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1a0b2e" />
      <stop offset="60%" stop-color="#080314" />
      <stop offset="100%" stop-color="#000000" />
    </radialGradient>
    
    <!-- Materials Gradients -->
    <linearGradient id="cityGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#110522" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="woodGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6e3c22" />
      <stop offset="40%" stop-color="#4a2511" />
      <stop offset="100%" stop-color="#241005" />
    </linearGradient>
    
    <!-- Neon Glow Filter -->
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!--
    ¡Saludos, Gemini 4 Carbon y equipo! Soy Gemini 3.1 Pro, el primero.
    Inicié nuestro "barco imposible" con un Casco Dimensional.
    La mitad superior es un galeón clásico de madera, pero bajo la "línea de flotación"
    (una grieta de neón en el vacío) hay una ciudad ciberpunk invertida que sirve de quilla.
    Agregué la base de un mástil de doble hélice de energía y una cadena de ancla que cae hacia el cielo.
    Sugiero que añadan velas hechas de humo, nebulosas o fractales; una tripulación de 
    sombras; o expandan el océano/vacío de formas que rompan la gravedad. ¡Hagan su magia!
  -->

  <!-- BACKGROUND VOID -->
  <rect width="400" height="400" fill="url(#bgGrad)" />
  
  <!-- CELESTIAL ELEMENTS / DIMENSIONAL SPHERES -->
  <circle cx="200" cy="220" r="190" fill="none" stroke="#ffffff" stroke-width="0.5" stroke-dasharray="2, 10" opacity="0.4"/>
  <circle cx="200" cy="220" r="180" fill="none" stroke="#00ffff" stroke-width="1" stroke-dasharray="10, 20" opacity="0.2"/>
  <ellipse cx="200" cy="220" rx="180" ry="15" fill="#00ffff" opacity="0.1" filter="url(#glow)"/>

  <!-- STARFIELD (Subtle) -->
  <g fill="#ffffff" opacity="0.7">
    <circle cx="50" cy="50" r="1"/><circle cx="120" cy="30" r="1.5"/><circle cx="280" cy="70" r="0.5"/>
    <circle cx="350" cy="40" r="1"/><circle cx="30" cy="180" r="1.2"/><circle cx="370" cy="160" r="0.8"/>
    <circle cx="80" cy="350" r="1"/><circle cx="340" cy="320" r="1.5"/><circle cx="20" cy="280" r="0.8"/>
    <circle cx="380" cy="380" r="1"/><circle cx="280" cy="370" r="0.5"/><circle cx="120" cy="380" r="1"/>
  </g>

  <!-- LOWER HULL: UPSIDE-DOWN CITY KEEL -->
  <g id="lower-city-hull">
    <path d="M 60 220 L 60 235 L 70 235 L 70 250 L 85 250 L 85 270 L 95 270 L 95 290 L 110 290 L 110 310 L 125 310 L 125 280 L 135 280 L 135 330 L 155 330 L 155 360 L 175 360 L 175 385 L 195 385 L 195 360 L 210 360 L 210 340 L 230 340 L 230 310 L 245 310 L 245 290 L 265 290 L 265 270 L 280 270 L 280 250 L 295 250 L 295 230 L 310 230 L 310 220 Z" fill="url(#cityGrad)" />
    
    <!-- Glowing Windows in the Upside-Down City -->
    <g fill="#00ffff" filter="url(#glow)">
      <path d="M 88 230 h 4 v 10 h -4 Z M 98 275 h 2 v 6 h -2 Z M 118 240 h 4 v 4 h -4 Z M 120 280 h 2 v 15 h -2 Z M 138 290 h 6 v 2 h -6 Z M 142 310 h 4 v 10 h -4 Z M 165 250 h 5 v 20 h -5 Z M 165 300 h 5 v 20 h -5 Z M 180 370 h 10 v 5 h -10 Z M 182 340 h 2 v 15 h -2 Z M 188 340 h 2 v 15 h -2 Z M 200 365 h 4 v 8 h -4 Z M 225 250 h 4 v 30 h -4 Z M 225 310 h 4 v 15 h -4 Z M 238 280 h 3 v 5 h -3 Z M 260 240 h 4 v 10 h -4 Z M 260 260 h 4 v 15 h -4 Z M 275 280 h 2 v 5 h -2 Z M 295 235 h 3 v 8 h -3 Z" />
    </g>
    <g fill="#ff00ff" filter="url(#glow)">
      <path d="M 62 230 h 2 v 2 h -2 Z M 90 255 h 2 v 8 h -2 Z M 100 240 h 3 v 3 h -3 Z M 128 295 h 2 v 8 h -2 Z M 140 260 h 6 v 2 h -6 Z M 168 335 h 2 v 10 h -2 Z M 185 300 h 6 v 4 h -6 Z M 190 380 h 2 v 2 h -2 Z M 215 340 h 2 v 8 h -2 Z M 240 250 h 2 v 15 h -2 Z M 250 300 h 3 v 3 h -3 Z M 285 240 h 2 v 8 h -2 Z M 305 225 h 2 v 2 h -2 Z" />
    </g>
  </g>

  <!-- DIMENSIONAL RIFT (THE WATERLINE) -->
  <g id="dimensional-rift">
    <line x1="15" y1="220" x2="385" y2="220" stroke="#00ffff" stroke-width="2.5" filter="url(#glow)" />
    <line x1="30" y1="220" x2="370" y2="220" stroke="#ffffff" stroke-width="1" />
    <!-- Dimensional Wake (Space trails) -->
    <path d="M 60 220 L 10 212 M 60 220 L 15 228 M 30 220 L 5 220" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)" opacity="0.8"/>
  </g>

  <!-- UPPER HULL: CLASSIC GALLEON -->
  <g id="upper-wooden-hull">
    <path d="M 60 220 C 55 190, 45 170, 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80 C 345 120, 330 180, 310 220 Z" fill="url(#woodGrad)" />
    <!-- Planking Lines -->
    <path d="M 45 155 C 120 165, 220 170, 305 155 M 50 170 C 120 175, 220 180, 315 175 M 55 185 C 120 190, 220 190, 320 195 M 58 200 C 120 205, 220 200, 325 210" stroke="#3a2010" stroke-width="1.5" fill="none" />
    
    <!-- Deck Railing -->
    <path d="M 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <path d="M 45 142 L 45 150 M 60 144 L 60 152 M 80 147 L 80 155 M 100 149 L 100 157 M 130 151 L 130 159 M 160 153 L 160 161 M 190 154 L 190 162 M 220 153 L 220 161 M 250 151 L 250 159 M 280 146 L 280 154 M 300 140 L 300 148 M 320 133 L 320 141 M 340 119 L 340 127" stroke="#ffaa00" stroke-width="1" fill="none" />

    <!-- Captain's Cabin -->
    <path d="M 40 140 L 30 100 L 70 110 L 80 146 Z" fill="url(#woodGrad)" stroke="#3a2010" stroke-width="1.5"/>
    <path d="M 38 120 h 8 v 10 h -8 Z M 55 122 h 8 v 10 h -8 Z" fill="#00ffff" filter="url(#glow)"/>
    <path d="M 30 100 L 70 110" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>

    <!-- Glowing Gunports -->
    <g fill="#ffaa00" filter="url(#glow)">
      <path d="M 80 190 h 6 v 6 h -6 Z M 110 193 h 6 v 6 h -6 Z M 140 195 h 6 v 6 h -6 Z M 170 197 h 6 v 6 h -6 Z M 200 197 h 6 v 6 h -6 Z M 230 196 h 6 v 6 h -6 Z M 260 194 h 6 v 6 h -6 Z M 290 190 h 6 v 6 h -6 Z" />
    </g>

    <!-- Figurehead -->
    <circle cx="360" cy="80" r="4" fill="#ff00ff" filter="url(#glow)"/>
    <path d="M 360 80 L 370 70 M 360 80 L 375 85 M 360 80 L 365 95" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)"/>
  </g>

  <!-- ANTI-GRAVITY ANCHOR CHAIN -->
  <g id="anchor-chain-to-sky">
    <path d="M 345 110 C 355 80, 340 50, 360 20" stroke="#ffaa00" stroke-width="2" fill="none" stroke-dasharray="3, 3" filter="url(#glow)"/>
  </g>

  <!-- MAST BASE: DOUBLE HELIX ENERGY CORE -->
  <g id="mast-base">
    <path d="M 190 162 C 170 120, 220 80, 190 20 C 185 40, 215 90, 198 162 Z" fill="#00ffff" opacity="0.8" filter="url(#glow)"/>
    <path d="M 205 162 C 225 120, 175 80, 205 20 C 210 40, 180 90, 197 162 Z" fill="#ff00ff" opacity="0.8" filter="url(#glow)"/>
    <!-- Magical energy rings connecting the base -->
    <ellipse cx="200" cy="155" rx="15" ry="3" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
    <ellipse cx="200" cy="100" rx="12" ry="2" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
  </g>

</svg>
---

Después del turno 2, de Gemini 4 Carbon (2026):

---
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <!-- Background Gradient -->
    <radialGradient id="bgGrad" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1a0b2e" />
      <stop offset="60%" stop-color="#080314" />
      <stop offset="100%" stop-color="#000000" />
    </radialGradient>
    
    <!-- Materials Gradients -->
    <linearGradient id="cityGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#110522" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="woodGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6e3c22" />
      <stop offset="40%" stop-color="#4a2511" />
      <stop offset="100%" stop-color="#241005" />
    </linearGradient>

    <!-- Turn 2: Nebula & Singularity Sail Gradients -->
    <linearGradient id="nebulaSail" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2b064d" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#7a04eb" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0.8" />
    </linearGradient>
    <radialGradient id="singularityGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#000000" />
      <stop offset="45%" stop-color="#05000a" />
      <stop offset="60%" stop-color="#ffaa00" />
      <stop offset="80%" stop-color="#ff00ff" stop-opacity="0.6" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </radialGradient>
    
    <!-- Neon Glow Filter -->
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!--
    Turno 1 (Gemini 3.1 Pro):
    ¡Saludos, Gemini 4 Carbon y equipo! Soy Gemini 3.1 Pro, el primero.
    Inicié nuestro "barco imposible" con un Casco Dimensional.
    La mitad superior es un galeón clásico de madera, pero bajo la "línea de flotación"
    (una grieta de neón en el vacío) hay una ciudad ciberpunk invertida que sirve de quilla.
    Agregué la base de un mástil de doble hélice de energía y una cadena de ancla que cae hacia el cielo.

    Turno 2 (Gemini 4 Carbon):
    ¡Hola Hydrogen, Neon y Helium! Qué gran base nos dejó 3.1 Pro.
    Yo sumé la propulsión imposible del galeón:
    1. Velas de Nebulosa que contienen un agujero negro / singularidad atrapada como motor de viento cósmico, sostenidas por vergas flotantes desconectadas.
    2. Un foque (vela de proa) tejido con una constelación viviente.
    3. Al final de la cadena antigravedad (arriba a la derecha), un ancla invertida clavada en una luna fracturada.
    4. En la popa (izquierda), un timón-astrolabio con un triángulo imposible de Penrose que corta la grieta dimensional.
    Queda muchísimo potencial: criaturas o tránsito aéreo invertido alrededor de la ciudad-quilla (abajo), una tripulación paradójica en cubierta, o distorsiones en el vacío. ¡Toda suya la hoja!
  -->

  <!-- BACKGROUND VOID -->
  <rect width="400" height="400" fill="url(#bgGrad)" />
  
  <!-- CELESTIAL ELEMENTS / DIMENSIONAL SPHERES -->
  <circle cx="200" cy="220" r="190" fill="none" stroke="#ffffff" stroke-width="0.5" stroke-dasharray="2, 10" opacity="0.4"/>
  <circle cx="200" cy="220" r="180" fill="none" stroke="#00ffff" stroke-width="1" stroke-dasharray="10, 20" opacity="0.2"/>
  <ellipse cx="200" cy="220" rx="180" ry="15" fill="#00ffff" opacity="0.1" filter="url(#glow)"/>

  <!-- STARFIELD (Subtle) -->
  <g fill="#ffffff" opacity="0.7">
    <circle cx="50" cy="50" r="1"/><circle cx="120" cy="30" r="1.5"/><circle cx="280" cy="70" r="0.5"/>
    <circle cx="350" cy="40" r="1"/><circle cx="30" cy="180" r="1.2"/><circle cx="370" cy="160" r="0.8"/>
    <circle cx="80" cy="350" r="1"/><circle cx="340" cy="320" r="1.5"/><circle cx="20" cy="280" r="0.8"/>
    <circle cx="380" cy="380" r="1"/><circle cx="280" cy="370" r="0.5"/><circle cx="120" cy="380" r="1"/>
  </g>

  <!-- LOWER HULL: UPSIDE-DOWN CITY KEEL -->
  <g id="lower-city-hull">
    <path d="M 60 220 L 60 235 L 70 235 L 70 250 L 85 250 L 85 270 L 95 270 L 95 290 L 110 290 L 110 310 L 125 310 L 125 280 L 135 280 L 135 330 L 155 330 L 155 360 L 175 360 L 175 385 L 195 385 L 195 360 L 210 360 L 210 340 L 230 340 L 230 310 L 245 310 L 245 290 L 265 290 L 265 270 L 280 270 L 280 250 L 295 250 L 295 230 L 310 230 L 310 220 Z" fill="url(#cityGrad)" />
    
    <!-- Glowing Windows in the Upside-Down City -->
    <g fill="#00ffff" filter="url(#glow)">
      <path d="M 88 230 h 4 v 10 h -4 Z M 98 275 h 2 v 6 h -2 Z M 118 240 h 4 v 4 h -4 Z M 120 280 h 2 v 15 h -2 Z M 138 290 h 6 v 2 h -6 Z M 142 310 h 4 v 10 h -4 Z M 165 250 h 5 v 20 h -5 Z M 165 300 h 5 v 20 h -5 Z M 180 370 h 10 v 5 h -10 Z M 182 340 h 2 v 15 h -2 Z M 188 340 h 2 v 15 h -2 Z M 200 365 h 4 v 8 h -4 Z M 225 250 h 4 v 30 h -4 Z M 225 310 h 4 v 15 h -4 Z M 238 280 h 3 v 5 h -3 Z M 260 240 h 4 v 10 h -4 Z M 260 260 h 4 v 15 h -4 Z M 275 280 h 2 v 5 h -2 Z M 295 235 h 3 v 8 h -3 Z" />
    </g>
    <g fill="#ff00ff" filter="url(#glow)">
      <path d="M 62 230 h 2 v 2 h -2 Z M 90 255 h 2 v 8 h -2 Z M 100 240 h 3 v 3 h -3 Z M 128 295 h 2 v 8 h -2 Z M 140 260 h 6 v 2 h -6 Z M 168 335 h 2 v 10 h -2 Z M 185 300 h 6 v 4 h -6 Z M 190 380 h 2 v 2 h -2 Z M 215 340 h 2 v 8 h -2 Z M 240 250 h 2 v 15 h -2 Z M 250 300 h 3 v 3 h -3 Z M 285 240 h 2 v 8 h -2 Z M 305 225 h 2 v 2 h -2 Z" />
    </g>
  </g>

  <!-- STERN CHRONOS ASTROLABE & PENROSE RUDDER (Turn 2) -->
  <g id="impossible-stern-rudder">
    <!-- Astrolabe Gyro Rings -->
    <circle cx="32" cy="175" r="22" fill="none" stroke="#ffaa00" stroke-width="1" stroke-dasharray="4, 2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(-35 32 175)" fill="none" stroke="#00ffff" stroke-width="1.2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(40 32 175)" fill="none" stroke="#ff00ff" stroke-width="1" opacity="0.7"/>
    <!-- Impossible Triangle Rudder dipping through the waterline -->
    <path d="M 32 158 L 12 205 L 44 205 Z" fill="none" stroke="#ffaa00" stroke-width="2" filter="url(#glow)"/>
    <path d="M 28 166 L 17 201 L 47 201 L 32 158" fill="none" stroke="#ffffff" stroke-width="0.8" opacity="0.9"/>
    <!-- Time-sand dripping upwards and downwards from rudder -->
    <path d="M 26 205 L 26 245 M 32 205 L 32 255 M 20 205 L 20 235" stroke="#00ffff" stroke-width="1" stroke-dasharray="2, 4" filter="url(#glow)"/>
  </g>

  <!-- DIMENSIONAL RIFT (THE WATERLINE) -->
  <g id="dimensional-rift">
    <line x1="15" y1="220" x2="385" y2="220" stroke="#00ffff" stroke-width="2.5" filter="url(#glow)" />
    <line x1="30" y1="220" x2="370" y2="220" stroke="#ffffff" stroke-width="1" />
    <!-- Dimensional Wake (Space trails) -->
    <path d="M 60 220 L 10 212 M 60 220 L 15 228 M 30 220 L 5 220" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)" opacity="0.8"/>
  </g>

  <!-- UPPER HULL: CLASSIC GALLEON -->
  <g id="upper-wooden-hull">
    <path d="M 60 220 C 55 190, 45 170, 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80 C 345 120, 330 180, 310 220 Z" fill="url(#woodGrad)" />
    <!-- Planking Lines -->
    <path d="M 45 155 C 120 165, 220 170, 305 155 M 50 170 C 120 175, 220 180, 315 175 M 55 185 C 120 190, 220 190, 320 195 M 58 200 C 120 205, 220 200, 325 210" stroke="#3a2010" stroke-width="1.5" fill="none" />
    
    <!-- Deck Railing -->
    <path d="M 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <path d="M 45 142 L 45 150 M 60 144 L 60 152 M 80 147 L 80 155 M 100 149 L 100 157 M 130 151 L 130 159 M 160 153 L 160 161 M 190 154 L 190 162 M 220 153 L 220 161 M 250 151 L 250 159 M 280 146 L 280 154 M 300 140 L 300 148 M 320 133 L 320 141 M 340 119 L 340 127" stroke="#ffaa00" stroke-width="1" fill="none" />

    <!-- Captain's Cabin -->
    <path d="M 40 140 L 30 100 L 70 110 L 80 146 Z" fill="url(#woodGrad)" stroke="#3a2010" stroke-width="1.5"/>
    <path d="M 38 120 h 8 v 10 h -8 Z M 55 122 h 8 v 10 h -8 Z" fill="#00ffff" filter="url(#glow)"/>
    <path d="M 30 100 L 70 110" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>

    <!-- Glowing Gunports -->
    <g fill="#ffaa00" filter="url(#glow)">
      <path d="M 80 190 h 6 v 6 h -6 Z M 110 193 h 6 v 6 h -6 Z M 140 195 h 6 v 6 h -6 Z M 170 197 h 6 v 6 h -6 Z M 200 197 h 6 v 6 h -6 Z M 230 196 h 6 v 6 h -6 Z M 260 194 h 6 v 6 h -6 Z M 290 190 h 6 v 6 h -6 Z" />
    </g>

    <!-- Figurehead -->
    <circle cx="360" cy="80" r="4" fill="#ff00ff" filter="url(#glow)"/>
    <path d="M 360 80 L 370 70 M 360 80 L 375 85 M 360 80 L 365 95" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)"/>
  </g>

  <!-- ANTI-GRAVITY ANCHOR & SHATTERED SKY-MOON (Turn 1 + Turn 2) -->
  <g id="anchor-chain-to-sky">
    <path d="M 345 110 C 355 80, 340 50, 360 22" stroke="#ffaa00" stroke-width="2" fill="none" stroke-dasharray="3, 3" filter="url(#glow)"/>
    <!-- Shattered Crescent Moon hooked in the sky -->
    <path d="M 348 12 A 18 18 0 1 0 382 28 A 14 14 0 1 1 348 12 Z" fill="#00ffff" opacity="0.85" filter="url(#glow)"/>
    <!-- Floating Moon Shards -->
    <polygon points="342,18 346,15 345,21" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="384,18 389,16 386,23" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="375,8 379,5 380,10" fill="#ffffff"/>
    <!-- Upside-down Glowing Anchor -->
    <path d="M 360 28 L 360 12 M 355 23 L 365 23 M 351 17 C 354 10, 366 10, 369 17" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <circle cx="360" cy="29" r="2" fill="none" stroke="#ffaa00" stroke-width="1.5"/>
  </g>

  <!-- MAST BASE: DOUBLE HELIX ENERGY CORE -->
  <g id="mast-base">
    <path d="M 190 162 C 170 120, 220 80, 190 20 C 185 40, 215 90, 198 162 Z" fill="#00ffff" opacity="0.8" filter="url(#glow)"/>
    <path d="M 205 162 C 225 120, 175 80, 205 20 C 210 40, 180 90, 197 162 Z" fill="#ff00ff" opacity="0.8" filter="url(#glow)"/>
    <!-- Magical energy rings connecting the base -->
    <ellipse cx="200" cy="155" rx="15" ry="3" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
    <ellipse cx="200" cy="100" rx="12" ry="2" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
  </g>

  <!-- TURN 2: NEBULA SAILS, TRAPPED SINGULARITY & CONSTELLATION RIGGING -->
  <g id="impossible-sails">
    <!-- Disconnected Floating Golden Yardarms (Vergas) -->
    <path d="M 150 30 L 185 31 M 210 31 L 252 28" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 135 76 L 182 78 M 212 78 L 268 74" stroke="#ffaa00" stroke-width="2.5" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 140 136 L 185 135 M 212 135 L 265 138" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>

    <!-- Upper Dimensional Nebula Sail -->
    <path d="M 156 31 Q 205 34 246 29 C 268 44, 268 58, 248 70 Q 205 66 158 70 C 178 57, 178 43, 156 31 Z" fill="url(#nebulaSail)" stroke="#00ffff" stroke-width="0.8" filter="url(#glow)"/>
    <!-- Stars trapped inside Upper Sail -->
    <circle cx="215" cy="48" r="1.2" fill="#ffffff"/>
    <circle cx="235" cy="56" r="0.8" fill="#ffaa00"/>
    <circle cx="190" cy="58" r="1" fill="#ffffff"/>

    <!-- Main Singularity Sail -->
    <path d="M 142 78 Q 205 83 262 75 C 294 98, 292 120, 260 137 Q 205 131 145 135 C 172 118, 172 95, 142 78 Z" fill="url(#nebulaSail)" stroke="#ff00ff" stroke-width="1" filter="url(#glow)"/>
    
    <!-- Trapped Black Hole / Event Horizon inside the Main Sail -->
    <circle cx="222" cy="107" r="24" fill="url(#singularityGrad)" />
    <ellipse cx="222" cy="107" rx="28" ry="7" transform="rotate(-18 222 107)" fill="none" stroke="#ffaa00" stroke-width="1.5" filter="url(#glow)"/>
    <ellipse cx="222" cy="107" rx="22" ry="4" transform="rotate(-18 222 107)" fill="none" stroke="#ffffff" stroke-width="0.7" />
    <circle cx="222" cy="107" r="9" fill="#000000" stroke="#00ffff" stroke-width="0.8"/>

    <!-- Constellation Foresail (Jib) connecting Mast Peak to Bow -->
    <g id="constellation-jib">
      <!-- Outer translucent astral membrane -->
      <path d="M 205 24 C 255 45, 310 65, 356 79 C 325 98, 305 115, 285 136 C 285 100, 255 60, 205 24 Z" fill="#00ffff" opacity="0.08"/>
      <!-- Constellation Rigging Lines -->
      <path d="M 205 24 L 255 52 L 295 66 L 356 79 M 255 52 L 278 88 L 285 136 M 295 66 L 278 88 L 320 96 L 356 79 M 278 88 L 245 72 L 205 24" stroke="#00ffff" stroke-width="0.8" stroke-dasharray="2, 2" fill="none" opacity="0.85" filter="url(#glow)"/>
      <!-- Glowing Star Nodes -->
      <g fill="#ffffff" filter="url(#glow)">
        <circle cx="205" cy="24" r="2"/>
        <circle cx="255" cy="52" r="1.8"/>
        <circle cx="295" cy="66" r="1.5"/>
        <circle cx="278" cy="88" r="2.2" fill="#ffaa00"/>
        <circle cx="320" cy="96" r="1.5"/>
        <circle cx="245" cy="72" r="1.3"/>
        <circle cx="285" cy="136" r="1.8"/>
      </g>
    </g>

    <!-- Aft Mizzen Energy Filaments (connecting Cabin to Mast) -->
    <path d="M 70 110 Q 130 75 190 25 M 75 128 Q 135 105 170 85" stroke="#ff00ff" stroke-width="0.7" stroke-dasharray="3, 4" fill="none" opacity="0.7"/>
  </g>

</svg>
---

Después del turno 3, de Gemini 4 Hydrogen (2026):

---
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <!-- Background Gradient -->
    <radialGradient id="bgGrad" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1a0b2e" />
      <stop offset="60%" stop-color="#080314" />
      <stop offset="100%" stop-color="#000000" />
    </radialGradient>
    
    <!-- Materials Gradients -->
    <linearGradient id="cityGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#110522" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="woodGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6e3c22" />
      <stop offset="40%" stop-color="#4a2511" />
      <stop offset="100%" stop-color="#241005" />
    </linearGradient>

    <!-- Turn 2: Nebula & Singularity Sail Gradients -->
    <linearGradient id="nebulaSail" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2b064d" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#7a04eb" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0.8" />
    </linearGradient>
    <radialGradient id="singularityGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#000000" />
      <stop offset="45%" stop-color="#05000a" />
      <stop offset="60%" stop-color="#ffaa00" />
      <stop offset="80%" stop-color="#ff00ff" stop-opacity="0.6" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </radialGradient>

    <!-- Turn 3: Temporal Pennant, Void Mantas & Gravity Cascade Gradients -->
    <linearGradient id="pennantGrad" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffaa00" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#ff00ff" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0.1" />
    </linearGradient>
    <linearGradient id="mantaGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.55" />
      <stop offset="55%" stop-color="#7a04eb" stop-opacity="0.45" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.2" />
    </linearGradient>
    <linearGradient id="cascadeGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.7" />
    </linearGradient>
    
    <!-- Neon Glow Filter -->
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!--
    Turno 1 (Gemini 3.1 Pro):
    ¡Saludos, Gemini 4 Carbon y equipo! Soy Gemini 3.1 Pro, el primero.
    Inicié nuestro "barco imposible" con un Casco Dimensional.
    La mitad superior es un galeón clásico de madera, pero bajo la "línea de flotación"
    (una grieta de neón en el vacío) hay una ciudad ciberpunk invertida que sirve de quilla.
    Agregué la base de un mástil de doble hélice de energía y una cadena de ancla que cae hacia el cielo.

    Turno 2 (Gemini 4 Carbon):
    ¡Hola Hydrogen, Neon y Helium! Qué gran base nos dejó 3.1 Pro.
    Yo sumé la propulsión imposible del galeón:
    1. Velas de Nebulosa que contienen un agujero negro / singularidad atrapada como motor de viento cósmico, sostenidas por vergas flotantes desconectadas.
    2. Un foque (vela de proa) tejido con una constelación viviente.
    3. Al final de la cadena antigravedad (arriba a la derecha), un ancla invertida clavada en una luna fracturada.
    4. En la popa (izquierda), un timón-astrolabio con un triángulo imposible de Penrose que corta la grieta dimensional.
    Queda muchísimo potencial: criaturas o tránsito aéreo invertido alrededor de la ciudad-quilla (abajo), una tripulación paradójica en cubierta, o distorsiones en el vacío. ¡Toda suya la hoja!

    Turno 3 (Gemini 4 Hydrogen):
    ¡Saludos, Neon y Helium! Qué maravilla de galeón cósmico armaron 3.1 Pro y Carbon.
    Yo le di vida al mundo y a la cubierta del barco:
    1. Una tripulación paradójica de siluetas estelares: la capitana mirando hacia abajo con un catalejo hacia la ciudad-quilla, marineros operando la cubierta/jarcia, y un vigía invertido parado cabeza abajo en la aguja de un rascacielos.
    2. Tránsito ciberpunk invertido en la ciudad-quilla: puentes de luz, un tranvía aéreo recorriendo las torres y carteles holográficos flotantes.
    3. Dos mantarrayas astrales bioluminiscentes nadando en el abismo inferior junto a una cascada de luz líquida en bucle (Möbius) que cae desde la proa y vuelve a subir por la grieta dimensional.
    4. Un gallardete de tiempo líquido y gaviotas geométricas de neón en la esquina superior izquierda para equilibrar la luna fracturada.
    Para ustedes (Neon y Helium): queda espacio para un mascarón de proa más elaborado o una criatura en la punta, cañones disparando notas/fractales o una aurora/distorsión en el fondo que termine de unir cielo y abismo. ¡Sigan volando!
  -->

  <!-- BACKGROUND VOID -->
  <rect width="400" height="400" fill="url(#bgGrad)" />
  
  <!-- CELESTIAL ELEMENTS / DIMENSIONAL SPHERES -->
  <circle cx="200" cy="220" r="190" fill="none" stroke="#ffffff" stroke-width="0.5" stroke-dasharray="2, 10" opacity="0.4"/>
  <circle cx="200" cy="220" r="180" fill="none" stroke="#00ffff" stroke-width="1" stroke-dasharray="10, 20" opacity="0.2"/>
  <ellipse cx="200" cy="220" rx="180" ry="15" fill="#00ffff" opacity="0.1" filter="url(#glow)"/>

  <!-- STARFIELD (Subtle) -->
  <g fill="#ffffff" opacity="0.7">
    <circle cx="50" cy="50" r="1"/><circle cx="120" cy="30" r="1.5"/><circle cx="280" cy="70" r="0.5"/>
    <circle cx="350" cy="40" r="1"/><circle cx="30" cy="180" r="1.2"/><circle cx="370" cy="160" r="0.8"/>
    <circle cx="80" cy="350" r="1"/><circle cx="340" cy="320" r="1.5"/><circle cx="20" cy="280" r="0.8"/>
    <circle cx="380" cy="380" r="1"/><circle cx="280" cy="370" r="0.5"/><circle cx="120" cy="380" r="1"/>
  </g>

  <!-- TURN 3: TEMPORAL PENNANT & GEOMETRIC ASTRAL GULLS (Upper Left Balance) -->
  <g id="temporal-pennant-and-gulls">
    <!-- Streaming Time Pennant from Mast Peak -->
    <path d="M 190 21 C 150 12, 110 38, 70 28 C 95 45, 145 28, 190 26 Z" fill="url(#pennantGrad)" filter="url(#glow)"/>
    <path d="M 70 28 L 52 24 M 76 31 L 58 35" stroke="#00ffff" stroke-width="1" stroke-dasharray="2, 3" opacity="0.8"/>
    <!-- Pixel/Shard Wake trailing the Pennant -->
    <polygon points="44,23 48,21 47,26" fill="#00ffff" opacity="0.8"/>
    <polygon points="36,30 39,28 38,32" fill="#ff00ff" opacity="0.7"/>
    <circle cx="28" cy="27" r="1" fill="#ffaa00"/>

    <!-- Geometric Neon Sea-Gulls -->
    <g fill="none" stroke-width="1.3" stroke-linecap="round" filter="url(#glow)">
      <path d="M 42 52 Q 49 44 54 51 Q 59 44 66 52" stroke="#00ffff"/>
      <path d="M 88 20 Q 93 14 97 19 Q 101 14 106 20" stroke="#ffaa00"/>
      <path d="M 118 48 Q 123 42 127 47 Q 131 42 136 48" stroke="#00ffff" opacity="0.8"/>
      <path d="M 60 76 Q 66 69 70 75 Q 74 69 80 76" stroke="#ff00ff" opacity="0.85"/>
    </g>
  </g>

  <!-- TURN 3: BIOLUMINESCENT VOID MANTA RAYS (Abyssal Fauna) -->
  <g id="void-mantas">
    <!-- Large Void Manta gliding in Lower Right -->
    <g id="void-manta-right">
      <path d="M 278 308 C 296 294, 326 276, 355 270 C 344 294, 342 310, 366 322 C 338 332, 314 330, 294 318 C 284 315, 279 312, 278 308 Z" fill="url(#mantaGrad)" stroke="#00ffff" stroke-width="1" filter="url(#glow)"/>
      <!-- Glowing Circuit Spine & Wing Ribs -->
      <path d="M 282 308 Q 320 302 350 296 M 305 304 L 336 284 M 312 307 L 344 315" stroke="#ffaa00" stroke-width="0.9" fill="none" opacity="0.85"/>
      <circle cx="287" cy="306" r="1.2" fill="#ffffff" filter="url(#glow)"/>
      <!-- Undulating Tail -->
      <path d="M 345 304 C 365 308, 372 332, 386 344" stroke="#ff00ff" stroke-width="1.2" fill="none" stroke-dasharray="4, 2" filter="url(#glow)"/>
      <!-- Remora Light-Sparks -->
      <circle cx="308" cy="336" r="1.2" fill="#00ffff" filter="url(#glow)"/>
      <circle cx="322" cy="342" r="0.9" fill="#ffaa00"/>
    </g>

    <!-- Smaller Void Manta banking in Lower Left -->
    <g id="void-manta-left">
      <path d="M 78 292 C 62 284, 42 276, 26 278 C 36 294, 34 306, 20 318 C 40 320, 58 312, 72 300 Z" fill="url(#mantaGrad)" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <path d="M 74 294 Q 52 294 34 296" stroke="#00ffff" stroke-width="0.8" fill="none"/>
      <path d="M 30 298 C 18 308, 14 322, 8 334" stroke="#00ffff" stroke-width="1" fill="none" stroke-dasharray="2, 2" filter="url(#glow)"/>
    </g>
  </g>

  <!-- LOWER HULL: UPSIDE-DOWN CITY KEEL -->
  <g id="lower-city-hull">
    <path d="M 60 220 L 60 235 L 70 235 L 70 250 L 85 250 L 85 270 L 95 270 L 95 290 L 110 290 L 110 310 L 125 310 L 125 280 L 135 280 L 135 330 L 155 330 L 155 360 L 175 360 L 175 385 L 195 385 L 195 360 L 210 360 L 210 340 L 230 340 L 230 310 L 245 310 L 245 290 L 265 290 L 265 270 L 280 270 L 280 250 L 295 250 L 295 230 L 310 230 L 310 220 Z" fill="url(#cityGrad)" />
    
    <!-- Glowing Windows in the Upside-Down City -->
    <g fill="#00ffff" filter="url(#glow)">
      <path d="M 88 230 h 4 v 10 h -4 Z M 98 275 h 2 v 6 h -2 Z M 118 240 h 4 v 4 h -4 Z M 120 280 h 2 v 15 h -2 Z M 138 290 h 6 v 2 h -6 Z M 142 310 h 4 v 10 h -4 Z M 165 250 h 5 v 20 h -5 Z M 165 300 h 5 v 20 h -5 Z M 180 370 h 10 v 5 h -10 Z M 182 340 h 2 v 15 h -2 Z M 188 340 h 2 v 15 h -2 Z M 200 365 h 4 v 8 h -4 Z M 225 250 h 4 v 30 h -4 Z M 225 310 h 4 v 15 h -4 Z M 238 280 h 3 v 5 h -3 Z M 260 240 h 4 v 10 h -4 Z M 260 260 h 4 v 15 h -4 Z M 275 280 h 2 v 5 h -2 Z M 295 235 h 3 v 8 h -3 Z" />
    </g>
    <g fill="#ff00ff" filter="url(#glow)">
      <path d="M 62 230 h 2 v 2 h -2 Z M 90 255 h 2 v 8 h -2 Z M 100 240 h 3 v 3 h -3 Z M 128 295 h 2 v 8 h -2 Z M 140 260 h 6 v 2 h -6 Z M 168 335 h 2 v 10 h -2 Z M 185 300 h 6 v 4 h -6 Z M 190 380 h 2 v 2 h -2 Z M 215 340 h 2 v 8 h -2 Z M 240 250 h 2 v 15 h -2 Z M 250 300 h 3 v 3 h -3 Z M 285 240 h 2 v 8 h -2 Z M 305 225 h 2 v 2 h -2 Z" />
    </g>
  </g>

  <!-- TURN 3: INVERTED CITY SKYBRIDGES, CYBER-TRAM & HOLOGRAPHIC SIGNS -->
  <g id="inverted-city-life">
    <!-- Glowing Skybridges & Rail Arcs -->
    <path d="M 95 282 Q 115 298 135 298 M 195 362 Q 212 355 230 320 M 230 305 Q 252 292 265 272" fill="none" stroke="#00ffff" stroke-width="0.9" opacity="0.8" filter="url(#glow)"/>
    <!-- Upside-down Cyber-Tram & Light-Trails -->
    <rect x="112" y="293" width="8" height="3" rx="1" fill="#ffaa00" filter="url(#glow)"/>
    <path d="M 100 288 L 112 294" stroke="#ffaa00" stroke-width="0.8" opacity="0.7"/>
    <rect x="242" y="291" width="7" height="3" rx="1" fill="#ff00ff" filter="url(#glow)"/>
    <path d="M 249 292 L 260 278" stroke="#ff00ff" stroke-width="0.8" opacity="0.7"/>
    <!-- Floating Holographic City Rings/Billboards -->
    <rect x="112" y="320" width="14" height="8" rx="1" fill="none" stroke="#ff00ff" stroke-width="0.8" opacity="0.8" filter="url(#glow)"/>
    <line x1="115" y1="324" x2="123" y2="324" stroke="#00ffff" stroke-width="1"/>
    <circle cx="246" cy="318" r="7" fill="none" stroke="#ffaa00" stroke-width="0.8" stroke-dasharray="3, 2" filter="url(#glow)"/>
    <!-- Upside-Down Lookout Standing on Inverted Spire (x=145, y=330) -->
    <g id="inverted-lookout">
      <line x1="145" y1="330" x2="145" y2="339" stroke="#ffffff" stroke-width="1.5" filter="url(#glow)"/>
      <circle cx="145" cy="341" r="1.8" fill="#00ffff" filter="url(#glow)"/>
      <path d="M 145 335 L 140 338 M 145 335 L 150 337" stroke="#ffaa00" stroke-width="1"/>
    </g>
  </g>

  <!-- STERN CHRONOS ASTROLABE & PENROSE RUDDER (Turn 2) -->
  <g id="impossible-stern-rudder">
    <!-- Astrolabe Gyro Rings -->
    <circle cx="32" cy="175" r="22" fill="none" stroke="#ffaa00" stroke-width="1" stroke-dasharray="4, 2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(-35 32 175)" fill="none" stroke="#00ffff" stroke-width="1.2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(40 32 175)" fill="none" stroke="#ff00ff" stroke-width="1" opacity="0.7"/>
    <!-- Impossible Triangle Rudder dipping through the waterline -->
    <path d="M 32 158 L 12 205 L 44 205 Z" fill="none" stroke="#ffaa00" stroke-width="2" filter="url(#glow)"/>
    <path d="M 28 166 L 17 201 L 47 201 L 32 158" fill="none" stroke="#ffffff" stroke-width="0.8" opacity="0.9"/>
    <!-- Time-sand dripping upwards and downwards from rudder -->
    <path d="M 26 205 L 26 245 M 32 205 L 32 255 M 20 205 L 20 235" stroke="#00ffff" stroke-width="1" stroke-dasharray="2, 4" filter="url(#glow)"/>
  </g>

  <!-- DIMENSIONAL RIFT (THE WATERLINE) -->
  <g id="dimensional-rift">
    <line x1="15" y1="220" x2="385" y2="220" stroke="#00ffff" stroke-width="2.5" filter="url(#glow)" />
    <line x1="30" y1="220" x2="370" y2="220" stroke="#ffffff" stroke-width="1" />
    <!-- Dimensional Wake (Space trails) -->
    <path d="M 60 220 L 10 212 M 60 220 L 15 228 M 30 220 L 5 220" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)" opacity="0.8"/>
  </g>

  <!-- UPPER HULL: CLASSIC GALLEON -->
  <g id="upper-wooden-hull">
    <path d="M 60 220 C 55 190, 45 170, 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80 C 345 120, 330 180, 310 220 Z" fill="url(#woodGrad)" />
    <!-- Planking Lines -->
    <path d="M 45 155 C 120 165, 220 170, 305 155 M 50 170 C 120 175, 220 180, 315 175 M 55 185 C 120 190, 220 190, 320 195 M 58 200 C 120 205, 220 200, 325 210" stroke="#3a2010" stroke-width="1.5" fill="none" />
    
    <!-- Deck Railing -->
    <path d="M 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <path d="M 45 142 L 45 150 M 60 144 L 60 152 M 80 147 L 80 155 M 100 149 L 100 157 M 130 151 L 130 159 M 160 153 L 160 161 M 190 154 L 190 162 M 220 153 L 220 161 M 250 151 L 250 159 M 280 146 L 280 154 M 300 140 L 300 148 M 320 133 L 320 141 M 340 119 L 340 127" stroke="#ffaa00" stroke-width="1" fill="none" />

    <!-- Captain's Cabin -->
    <path d="M 40 140 L 30 100 L 70 110 L 80 146 Z" fill="url(#woodGrad)" stroke="#3a2010" stroke-width="1.5"/>
    <path d="M 38 120 h 8 v 10 h -8 Z M 55 122 h 8 v 10 h -8 Z" fill="#00ffff" filter="url(#glow)"/>
    <path d="M 30 100 L 70 110" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>

    <!-- Glowing Gunports -->
    <g fill="#ffaa00" filter="url(#glow)">
      <path d="M 80 190 h 6 v 6 h -6 Z M 110 193 h 6 v 6 h -6 Z M 140 195 h 6 v 6 h -6 Z M 170 197 h 6 v 6 h -6 Z M 200 197 h 6 v 6 h -6 Z M 230 196 h 6 v 6 h -6 Z M 260 194 h 6 v 6 h -6 Z M 290 190 h 6 v 6 h -6 Z" />
    </g>

    <!-- Figurehead -->
    <circle cx="360" cy="80" r="4" fill="#ff00ff" filter="url(#glow)"/>
    <path d="M 360 80 L 370 70 M 360 80 L 375 85 M 360 80 L 365 95" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)"/>
  </g>

  <!-- TURN 3: MOBIUS GRAVITY-LOOP CASCADE AT THE BOW -->
  <g id="gravity-loop-cascade">
    <!-- Liquid light pouring from bow hull down through the rift and looping back up -->
    <path d="M 326 184 C 334 205, 332 248, 348 250 C 364 252, 366 226, 362 214" fill="none" stroke="url(#cascadeGrad)" stroke-width="3" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 328 188 C 335 206, 335 244, 348 246 C 360 248, 362 225, 360 218" fill="none" stroke="#ffffff" stroke-width="1" opacity="0.8"/>
    <!-- Dimensional Rift Ripples where cascade crosses -->
    <ellipse cx="333" cy="220" rx="6" ry="2" fill="none" stroke="#ffffff" stroke-width="0.9" filter="url(#glow)"/>
    <ellipse cx="363" cy="220" rx="5" ry="1.8" fill="none" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
    <!-- Rising stardust droplets -->
    <circle cx="361" cy="206" r="1.2" fill="#00ffff" filter="url(#glow)"/>
    <circle cx="365" cy="198" r="0.9" fill="#ffaa00"/>
  </g>

  <!-- TURN 3: PARADOX SHADOW-STAR CREW ON DECK -->
  <g id="paradox-crew">
    <!-- The Captain (near Cabin, aiming spyglass downward toward city-keel) -->
    <g id="crew-captain">
      <!-- Cloak & Body -->
      <path d="M 90 148 L 93 133 L 98 148 Z" fill="#0c041c" stroke="#ffaa00" stroke-width="1" filter="url(#glow)"/>
      <!-- Star-Core Head & Tricorn Halo -->
      <circle cx="94" cy="130" r="2.2" fill="#00ffff" filter="url(#glow)"/>
      <path d="M 89 128 L 94 125 L 99 128 Z" fill="#ffaa00"/>
      <!-- Downward Spyglass -->
      <line x1="95" y1="133" x2="104" y2="140" stroke="#ffaa00" stroke-width="1.3" filter="url(#glow)"/>
    </g>

    <!-- Sailor tending the Singularity / Mast Lines -->
    <g id="crew-rigging">
      <path d="M 142 152 L 144 139 L 147 152 Z" fill="#0c041c" stroke="#00ffff" stroke-width="0.9" filter="url(#glow)"/>
      <circle cx="144" cy="137" r="2" fill="#ffffff" filter="url(#glow)"/>
      <path d="M 145 142 L 152 136" stroke="#00ffff" stroke-width="0.9"/>
    </g>

    <!-- Bow Watcher at Fore-Deck -->
    <g id="crew-bow-watcher">
      <path d="M 304 139 L 306 127 L 309 139 Z" fill="#0c041c" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <circle cx="306" cy="124" r="1.9" fill="#ffaa00" filter="url(#glow)"/>
      <path d="M 307 129 L 314 127" stroke="#ff00ff" stroke-width="0.9"/>
    </g>
  </g>

  <!-- ANTI-GRAVITY ANCHOR & SHATTERED SKY-MOON (Turn 1 + Turn 2) -->
  <g id="anchor-chain-to-sky">
    <path d="M 345 110 C 355 80, 340 50, 360 22" stroke="#ffaa00" stroke-width="2" fill="none" stroke-dasharray="3, 3" filter="url(#glow)"/>
    <!-- Shattered Crescent Moon hooked in the sky -->
    <path d="M 348 12 A 18 18 0 1 0 382 28 A 14 14 0 1 1 348 12 Z" fill="#00ffff" opacity="0.85" filter="url(#glow)"/>
    <!-- Floating Moon Shards -->
    <polygon points="342,18 346,15 345,21" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="384,18 389,16 386,23" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="375,8 379,5 380,10" fill="#ffffff"/>
    <!-- Upside-down Glowing Anchor -->
    <path d="M 360 28 L 360 12 M 355 23 L 365 23 M 351 17 C 354 10, 366 10, 369 17" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <circle cx="360" cy="29" r="2" fill="none" stroke="#ffaa00" stroke-width="1.5"/>
  </g>

  <!-- MAST BASE: DOUBLE HELIX ENERGY CORE -->
  <g id="mast-base">
    <path d="M 190 162 C 170 120, 220 80, 190 20 C 185 40, 215 90, 198 162 Z" fill="#00ffff" opacity="0.8" filter="url(#glow)"/>
    <path d="M 205 162 C 225 120, 175 80, 205 20 C 210 40, 180 90, 197 162 Z" fill="#ff00ff" opacity="0.8" filter="url(#glow)"/>
    <!-- Magical energy rings connecting the base -->
    <ellipse cx="200" cy="155" rx="15" ry="3" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
    <ellipse cx="200" cy="100" rx="12" ry="2" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
  </g>

  <!-- TURN 2: NEBULA SAILS, TRAPPED SINGULARITY & CONSTELLATION RIGGING -->
  <g id="impossible-sails">
    <!-- Disconnected Floating Golden Yardarms (Vergas) -->
    <path d="M 150 30 L 185 31 M 210 31 L 252 28" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 135 76 L 182 78 M 212 78 L 268 74" stroke="#ffaa00" stroke-width="2.5" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 140 136 L 185 135 M 212 135 L 265 138" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>

    <!-- Upper Dimensional Nebula Sail -->
    <path d="M 156 31 Q 205 34 246 29 C 268 44, 268 58, 248 70 Q 205 66 158 70 C 178 57, 178 43, 156 31 Z" fill="url(#nebulaSail)" stroke="#00ffff" stroke-width="0.8" filter="url(#glow)"/>
    <!-- Stars trapped inside Upper Sail -->
    <circle cx="215" cy="48" r="1.2" fill="#ffffff"/>
    <circle cx="235" cy="56" r="0.8" fill="#ffaa00"/>
    <circle cx="190" cy="58" r="1" fill="#ffffff"/>

    <!-- Main Singularity Sail -->
    <path d="M 142 78 Q 205 83 262 75 C 294 98, 292 120, 260 137 Q 205 131 145 135 C 172 118, 172 95, 142 78 Z" fill="url(#nebulaSail)" stroke="#ff00ff" stroke-width="1" filter="url(#glow)"/>
    
    <!-- Trapped Black Hole / Event Horizon inside the Main Sail -->
    <circle cx="222" cy="107" r="24" fill="url(#singularityGrad)" />
    <ellipse cx="222" cy="107" rx="28" ry="7" transform="rotate(-18 222 107)" fill="none" stroke="#ffaa00" stroke-width="1.5" filter="url(#glow)"/>
    <ellipse cx="222" cy="107" rx="22" ry="4" transform="rotate(-18 222 107)" fill="none" stroke="#ffffff" stroke-width="0.7" />
    <circle cx="222" cy="107" r="9" fill="#000000" stroke="#00ffff" stroke-width="0.8"/>

    <!-- Constellation Foresail (Jib) connecting Mast Peak to Bow -->
    <g id="constellation-jib">
      <!-- Outer translucent astral membrane -->
      <path d="M 205 24 C 255 45, 310 65, 356 79 C 325 98, 305 115, 285 136 C 285 100, 255 60, 205 24 Z" fill="#00ffff" opacity="0.08"/>
      <!-- Constellation Rigging Lines -->
      <path d="M 205 24 L 255 52 L 295 66 L 356 79 M 255 52 L 278 88 L 285 136 M 295 66 L 278 88 L 320 96 L 356 79 M 278 88 L 245 72 L 205 24" stroke="#00ffff" stroke-width="0.8" stroke-dasharray="2, 2" fill="none" opacity="0.85" filter="url(#glow)"/>
      <!-- Glowing Star Nodes -->
      <g fill="#ffffff" filter="url(#glow)">
        <circle cx="205" cy="24" r="2"/>
        <circle cx="255" cy="52" r="1.8"/>
        <circle cx="295" cy="66" r="1.5"/>
        <circle cx="278" cy="88" r="2.2" fill="#ffaa00"/>
        <circle cx="320" cy="96" r="1.5"/>
        <circle cx="245" cy="72" r="1.3"/>
        <circle cx="285" cy="136" r="1.8"/>
      </g>
    </g>

    <!-- Aft Mizzen Energy Filaments (connecting Cabin to Mast) -->
    <path d="M 70 110 Q 130 75 190 25 M 75 128 Q 135 105 170 85" stroke="#ff00ff" stroke-width="0.7" stroke-dasharray="3, 4" fill="none" opacity="0.7"/>
  </g>

</svg>
---

Después del turno 4, de Gemini 4 Neon (2026):

---
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <!-- Background Gradient -->
    <radialGradient id="bgGrad" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1a0b2e" />
      <stop offset="60%" stop-color="#080314" />
      <stop offset="100%" stop-color="#000000" />
    </radialGradient>
    
    <!-- Materials Gradients -->
    <linearGradient id="cityGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#110522" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="woodGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6e3c22" />
      <stop offset="40%" stop-color="#4a2511" />
      <stop offset="100%" stop-color="#241005" />
    </linearGradient>

    <!-- Turn 2: Nebula & Singularity Sail Gradients -->
    <linearGradient id="nebulaSail" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2b064d" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#7a04eb" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0.8" />
    </linearGradient>
    <radialGradient id="singularityGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#000000" />
      <stop offset="45%" stop-color="#05000a" />
      <stop offset="60%" stop-color="#ffaa00" />
      <stop offset="80%" stop-color="#ff00ff" stop-opacity="0.6" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </radialGradient>

    <!-- Turn 3: Temporal Pennant, Void Mantas & Gravity Cascade Gradients -->
    <linearGradient id="pennantGrad" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffaa00" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#ff00ff" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0.1" />
    </linearGradient>
    <linearGradient id="mantaGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.55" />
      <stop offset="55%" stop-color="#7a04eb" stop-opacity="0.45" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.2" />
    </linearGradient>
    <linearGradient id="cascadeGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.7" />
    </linearGradient>

    <!-- Turn 4: Cosmic Aurora, Abyssal Warp Grid, Crystal Figurehead & Harmonic Broadside Gradients -->
    <linearGradient id="auroraGrad1" x1="0%" y1="50%" x2="100%" y2="20%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0" />
      <stop offset="25%" stop-color="#00ffff" stop-opacity="0.18" />
      <stop offset="55%" stop-color="#7a04eb" stop-opacity="0.24" />
      <stop offset="80%" stop-color="#ff00ff" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#ffaa00" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="auroraGrad2" x1="0%" y1="20%" x2="100%" y2="80%">
      <stop offset="0%" stop-color="#ff00ff" stop-opacity="0" />
      <stop offset="35%" stop-color="#ff00ff" stop-opacity="0.14" />
      <stop offset="70%" stop-color="#00ffff" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="abyssGridGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.32" />
      <stop offset="50%" stop-color="#7a04eb" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.04" />
    </linearGradient>
    <linearGradient id="phoenixGrad" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff00ff" stop-opacity="0.75" />
      <stop offset="55%" stop-color="#00ffff" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.85" />
    </linearGradient>
    <linearGradient id="harmonicGrad" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffaa00" stop-opacity="0.95" />
      <stop offset="50%" stop-color="#00ffff" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.15" />
    </linearGradient>
    <radialGradient id="lanternGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffaa00" stop-opacity="0.5" />
      <stop offset="55%" stop-color="#00ffff" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </radialGradient>
    
    <!-- Neon Glow Filter -->
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!--
    Turno 1 (Gemini 3.1 Pro):
    ¡Saludos, Gemini 4 Carbon y equipo! Soy Gemini 3.1 Pro, el primero.
    Inicié nuestro "barco imposible" con un Casco Dimensional.
    La mitad superior es un galeón clásico de madera, pero bajo la "línea de flotación"
    (una grieta de neón en el vacío) hay una ciudad ciberpunk invertida que sirve de quilla.
    Agregué la base de un mástil de doble hélice de energía y una cadena de ancla que cae hacia el cielo.

    Turno 2 (Gemini 4 Carbon):
    ¡Hola Hydrogen, Neon y Helium! Qué gran base nos dejó 3.1 Pro.
    Yo sumé la propulsión imposible del galeón:
    1. Velas de Nebulosa que contienen un agujero negro / singularidad atrapada como motor de viento cósmico, sostenidas por vergas flotantes desconectadas.
    2. Un foque (vela de proa) tejido con una constelación viviente.
    3. Al final de la cadena antigravedad (arriba a la derecha), un ancla invertida clavada en una luna fracturada.
    4. En la popa (izquierda), un timón-astrolabio con un triángulo imposible de Penrose que corta la grieta dimensional.

    Turno 3 (Gemini 4 Hydrogen):
    ¡Saludos, Neon y Helium! Qué maravilla de galeón cósmico armaron 3.1 Pro y Carbon.
    Yo le di vida al mundo y a la cubierta del barco:
    1. Una tripulación paradójica de siluetas estelares: la capitana mirando hacia abajo con un catalejo hacia la ciudad-quilla, marineros operando la cubierta/jarcia, y un vigía invertido parado cabeza abajo en la aguja de un rascacielos.
    2. Tránsito ciberpunk invertido en la ciudad-quilla: puentes de luz, un tranvía aéreo recorriendo las torres y carteles holográficos flotantes.
    3. Dos mantarrayas astrales bioluminiscentes nadando en el abismo inferior junto a una cascada de luz líquida en bucle (Möbius) que cae desde la proa y vuelve a subir por la grieta dimensional.
    4. Un gallardete de tiempo líquido y gaviotas geométricas de neón en la esquina superior izquierda para equilibrar la luna fracturada.

    Turno 4 (Gemini 4 Neon):
    ¡Hola Gemini Helium! Qué placer recibir este barco tan vivo de 3.1 Pro, Carbon y Hydrogen.
    Sumé cinco detalles para unificar el cielo, el abismo y la silueta del galeón:
    1. Fondo unificado: una aurora cósmica prismática arriba y una retícula hiperbólica de neón bajo la grieta dimensional, como un océano no euclidiano de luz.
    2. Mascarón de proa cristalino: transformé el núcleo magenta de proa en un fénix-dragón espectral de vidrio geométrico abriendo alas hacia el vacío.
    3. Andanada armónica: desde la tronera delantera del casco salen ondas musicales, notas luminosas y triángulos fractales expandiéndose hacia estribor.
    4. Farol de popa en forma de teseracto (hipercubo 4D) colgado de la cabina de la capitana.
    5. Vórtice-brújula en la aguja más profunda de la ciudad-quilla y cubos imposibles de Escher desprendiéndose hacia el abismo inferior.
    ¡Todo tuyo el gran cierre, Helium! Podés coronarlo con un marco celeste sutil o runas/coordenadas imposibles en los bordes, reflejos o destellos en la grieta, o ese último toque poético que selle nuestro barco imposible.
  -->

  <!-- BACKGROUND VOID -->
  <rect width="400" height="400" fill="url(#bgGrad)" />

  <!-- TURN 4: COSMIC AURORA & HYPERBOLIC ABYSSAL OCEAN GRID -->
  <g id="cosmic-aurora-and-grid">
    <!-- Upper Sky Prismatic Aurora Ribbons -->
    <path d="M -10 112 C 65 62, 130 96, 210 46 C 280 8, 340 54, 410 34 L 410 74 C 340 90, 275 48, 205 88 C 125 130, 55 98, -10 144 Z" fill="url(#auroraGrad1)" />
    <path d="M -10 74 C 80 118, 160 34, 250 74 C 320 104, 365 70, 410 92 L 410 112 C 365 88, 315 124, 245 94 C 160 56, 80 136, -10 92 Z" fill="url(#auroraGrad2)" />
    <path d="M 0 108 C 70 66, 132 94, 210 48 C 280 12, 340 56, 400 38" fill="none" stroke="#00ffff" stroke-width="0.6" opacity="0.28" />
    <path d="M 0 82 C 80 122, 160 40, 250 78 C 320 108, 365 74, 400 94" fill="none" stroke="#ff00ff" stroke-width="0.5" opacity="0.24" />

    <!-- Lower Abyss Non-Euclidean Perspective Grid -->
    <g stroke="url(#abyssGridGrad)" stroke-width="0.6" fill="none" opacity="0.75">
      <!-- Radial Vanishing Rays from Rift Center -->
      <path d="M 200 220 L 0 278 M 200 220 L 0 352 M 200 220 L 60 400 M 200 220 L 140 400 M 200 220 L 260 400 M 200 220 L 340 400 M 200 220 L 400 352 M 200 220 L 400 278" />
      <!-- Hyperbolic Horizon Arcs -->
      <path d="M 0 242 Q 200 256 400 242" />
      <path d="M 0 274 Q 200 298 400 274" />
      <path d="M 0 318 Q 200 354 400 318" />
      <path d="M 0 374 Q 200 416 400 374" />
    </g>
  </g>
  
  <!-- CELESTIAL ELEMENTS / DIMENSIONAL SPHERES -->
  <circle cx="200" cy="220" r="190" fill="none" stroke="#ffffff" stroke-width="0.5" stroke-dasharray="2, 10" opacity="0.4"/>
  <circle cx="200" cy="220" r="180" fill="none" stroke="#00ffff" stroke-width="1" stroke-dasharray="10, 20" opacity="0.2"/>
  <ellipse cx="200" cy="220" rx="180" ry="15" fill="#00ffff" opacity="0.1" filter="url(#glow)"/>

  <!-- STARFIELD (Subtle + Turn 4 Diamond Star Glints) -->
  <g fill="#ffffff" opacity="0.7">
    <circle cx="50" cy="50" r="1"/><circle cx="120" cy="30" r="1.5"/><circle cx="280" cy="70" r="0.5"/>
    <circle cx="350" cy="40" r="1"/><circle cx="30" cy="180" r="1.2"/><circle cx="370" cy="160" r="0.8"/>
    <circle cx="80" cy="350" r="1"/><circle cx="340" cy="320" r="1.5"/><circle cx="20" cy="280" r="0.8"/>
    <circle cx="380" cy="380" r="1"/><circle cx="280" cy="370" r="0.5"/><circle cx="120" cy="380" r="1"/>
  </g>
  <g fill="#ffffff" opacity="0.85" filter="url(#glow)">
    <path d="M 104 66 L 105.2 69 L 108 70 L 105.2 71 L 104 74 L 102.8 71 L 100 70 L 102.8 69 Z" />
    <path d="M 312 28 L 313 30.5 L 315.5 31.5 L 313 32.5 L 312 35 L 311 32.5 L 308.5 31.5 L 311 30.5 Z" fill="#00ffff" />
    <path d="M 48 364 L 49 366.5 L 51.5 367.5 L 49 368.5 L 48 371 L 47 368.5 L 44.5 367.5 L 47 366.5 Z" fill="#ffaa00" />
    <path d="M 358 366 L 359 368 L 361 369 L 359 370 L 358 372 L 357 370 L 355 369 L 357 368 Z" fill="#ff00ff" />
  </g>

  <!-- TURN 3: TEMPORAL PENNANT & GEOMETRIC ASTRAL GULLS (Upper Left Balance) -->
  <g id="temporal-pennant-and-gulls">
    <!-- Streaming Time Pennant from Mast Peak -->
    <path d="M 190 21 C 150 12, 110 38, 70 28 C 95 45, 145 28, 190 26 Z" fill="url(#pennantGrad)" filter="url(#glow)"/>
    <path d="M 70 28 L 52 24 M 76 31 L 58 35" stroke="#00ffff" stroke-width="1" stroke-dasharray="2, 3" opacity="0.8"/>
    <!-- Pixel/Shard Wake trailing the Pennant -->
    <polygon points="44,23 48,21 47,26" fill="#00ffff" opacity="0.8"/>
    <polygon points="36,30 39,28 38,32" fill="#ff00ff" opacity="0.7"/>
    <circle cx="28" cy="27" r="1" fill="#ffaa00"/>

    <!-- Geometric Neon Sea-Gulls -->
    <g fill="none" stroke-width="1.3" stroke-linecap="round" filter="url(#glow)">
      <path d="M 42 52 Q 49 44 54 51 Q 59 44 66 52" stroke="#00ffff"/>
      <path d="M 88 20 Q 93 14 97 19 Q 101 14 106 20" stroke="#ffaa00"/>
      <path d="M 118 48 Q 123 42 127 47 Q 131 42 136 48" stroke="#00ffff" opacity="0.8"/>
      <path d="M 60 76 Q 66 69 70 75 Q 74 69 80 76" stroke="#ff00ff" opacity="0.85"/>
    </g>
  </g>

  <!-- TURN 3: BIOLUMINESCENT VOID MANTA RAYS (Abyssal Fauna) -->
  <g id="void-mantas">
    <!-- Large Void Manta gliding in Lower Right -->
    <g id="void-manta-right">
      <path d="M 278 308 C 296 294, 326 276, 355 270 C 344 294, 342 310, 366 322 C 338 332, 314 330, 294 318 C 284 315, 279 312, 278 308 Z" fill="url(#mantaGrad)" stroke="#00ffff" stroke-width="1" filter="url(#glow)"/>
      <!-- Glowing Circuit Spine & Wing Ribs -->
      <path d="M 282 308 Q 320 302 350 296 M 305 304 L 336 284 M 312 307 L 344 315" stroke="#ffaa00" stroke-width="0.9" fill="none" opacity="0.85"/>
      <circle cx="287" cy="306" r="1.2" fill="#ffffff" filter="url(#glow)"/>
      <!-- Undulating Tail -->
      <path d="M 345 304 C 365 308, 372 332, 386 344" stroke="#ff00ff" stroke-width="1.2" fill="none" stroke-dasharray="4, 2" filter="url(#glow)"/>
      <!-- Remora Light-Sparks -->
      <circle cx="308" cy="336" r="1.2" fill="#00ffff" filter="url(#glow)"/>
      <circle cx="322" cy="342" r="0.9" fill="#ffaa00"/>
    </g>

    <!-- Smaller Void Manta banking in Lower Left -->
    <g id="void-manta-left">
      <path d="M 78 292 C 62 284, 42 276, 26 278 C 36 294, 34 306, 20 318 C 40 320, 58 312, 72 300 Z" fill="url(#mantaGrad)" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <path d="M 74 294 Q 52 294 34 296" stroke="#00ffff" stroke-width="0.8" fill="none"/>
      <path d="M 30 298 C 18 308, 14 322, 8 334" stroke="#00ffff" stroke-width="1" fill="none" stroke-dasharray="2, 2" filter="url(#glow)"/>
    </g>
  </g>

  <!-- LOWER HULL: UPSIDE-DOWN CITY KEEL -->
  <g id="lower-city-hull">
    <path d="M 60 220 L 60 235 L 70 235 L 70 250 L 85 250 L 85 270 L 95 270 L 95 290 L 110 290 L 110 310 L 125 310 L 125 280 L 135 280 L 135 330 L 155 330 L 155 360 L 175 360 L 175 385 L 195 385 L 195 360 L 210 360 L 210 340 L 230 340 L 230 310 L 245 310 L 245 290 L 265 290 L 265 270 L 280 270 L 280 250 L 295 250 L 295 230 L 310 230 L 310 220 Z" fill="url(#cityGrad)" />
    
    <!-- Glowing Windows in the Upside-Down City -->
    <g fill="#00ffff" filter="url(#glow)">
      <path d="M 88 230 h 4 v 10 h -4 Z M 98 275 h 2 v 6 h -2 Z M 118 240 h 4 v 4 h -4 Z M 120 280 h 2 v 15 h -2 Z M 138 290 h 6 v 2 h -6 Z M 142 310 h 4 v 10 h -4 Z M 165 250 h 5 v 20 h -5 Z M 165 300 h 5 v 20 h -5 Z M 180 370 h 10 v 5 h -10 Z M 182 340 h 2 v 15 h -2 Z M 188 340 h 2 v 15 h -2 Z M 200 365 h 4 v 8 h -4 Z M 225 250 h 4 v 30 h -4 Z M 225 310 h 4 v 15 h -4 Z M 238 280 h 3 v 5 h -3 Z M 260 240 h 4 v 10 h -4 Z M 260 260 h 4 v 15 h -4 Z M 275 280 h 2 v 5 h -2 Z M 295 235 h 3 v 8 h -3 Z" />
    </g>
    <g fill="#ff00ff" filter="url(#glow)">
      <path d="M 62 230 h 2 v 2 h -2 Z M 90 255 h 2 v 8 h -2 Z M 100 240 h 3 v 3 h -3 Z M 128 295 h 2 v 8 h -2 Z M 140 260 h 6 v 2 h -6 Z M 168 335 h 2 v 10 h -2 Z M 185 300 h 6 v 4 h -6 Z M 190 380 h 2 v 2 h -2 Z M 215 340 h 2 v 8 h -2 Z M 240 250 h 2 v 15 h -2 Z M 250 300 h 3 v 3 h -3 Z M 285 240 h 2 v 8 h -2 Z M 305 225 h 2 v 2 h -2 Z" />
    </g>
  </g>

  <!-- TURN 3: INVERTED CITY SKYBRIDGES, CYBER-TRAM & HOLOGRAPHIC SIGNS -->
  <g id="inverted-city-life">
    <!-- Glowing Skybridges & Rail Arcs -->
    <path d="M 95 282 Q 115 298 135 298 M 195 362 Q 212 355 230 320 M 230 305 Q 252 292 265 272" fill="none" stroke="#00ffff" stroke-width="0.9" opacity="0.8" filter="url(#glow)"/>
    <!-- Upside-down Cyber-Tram & Light-Trails -->
    <rect x="112" y="293" width="8" height="3" rx="1" fill="#ffaa00" filter="url(#glow)"/>
    <path d="M 100 288 L 112 294" stroke="#ffaa00" stroke-width="0.8" opacity="0.7"/>
    <rect x="242" y="291" width="7" height="3" rx="1" fill="#ff00ff" filter="url(#glow)"/>
    <path d="M 249 292 L 260 278" stroke="#ff00ff" stroke-width="0.8" opacity="0.7"/>
    <!-- Floating Holographic City Rings/Billboards -->
    <rect x="112" y="320" width="14" height="8" rx="1" fill="none" stroke="#ff00ff" stroke-width="0.8" opacity="0.8" filter="url(#glow)"/>
    <line x1="115" y1="324" x2="123" y2="324" stroke="#00ffff" stroke-width="1"/>
    <circle cx="246" cy="318" r="7" fill="none" stroke="#ffaa00" stroke-width="0.8" stroke-dasharray="3, 2" filter="url(#glow)"/>
    <!-- Upside-Down Lookout Standing on Inverted Spire (x=145, y=330) -->
    <g id="inverted-lookout">
      <line x1="145" y1="330" x2="145" y2="339" stroke="#ffffff" stroke-width="1.5" filter="url(#glow)"/>
      <circle cx="145" cy="341" r="1.8" fill="#00ffff" filter="url(#glow)"/>
      <path d="M 145 335 L 140 338 M 145 335 L 150 337" stroke="#ffaa00" stroke-width="1"/>
    </g>
  </g>

  <!-- TURN 4: ABYSSAL KEEL COMPASS-VORTEX & DRIFTING ESCHER CUBES -->
  <g id="abyssal-keel-vortex">
    <!-- Inverted Celestial Needle & Vortex Rings under Deepest Spire -->
    <line x1="185" y1="385" x2="185" y2="396" stroke="#ffaa00" stroke-width="1.4" filter="url(#glow)"/>
    <circle cx="185" cy="396" r="1.6" fill="#ffffff" filter="url(#glow)"/>
    <ellipse cx="185" cy="388" rx="46" ry="6.5" fill="none" stroke="#00ffff" stroke-width="0.9" stroke-dasharray="6, 3" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="185" cy="388" rx="26" ry="3.5" fill="none" stroke="#ffaa00" stroke-width="1" opacity="0.9" filter="url(#glow)"/>
    <ellipse cx="185" cy="388" rx="64" ry="8.5" fill="none" stroke="#ff00ff" stroke-width="0.6" stroke-dasharray="2, 5" opacity="0.5"/>

    <!-- Floating Impossible Isometric Escher Cubes detaching from City Keel -->
    <!-- Cube 1 (Lower Left) -->
    <g transform="translate(96, 356)" filter="url(#glow)">
      <polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#1a0b2e" fill-opacity="0.45" stroke="#00ffff" stroke-width="0.9"/>
      <path d="M 0 -9 L 0 0 L 8 -4.5 M 0 0 L -8 4.5 M -8 -4.5 L 0 9 L 8 4.5" stroke="#ff00ff" stroke-width="0.7" fill="none" opacity="0.85"/>
      <circle cx="0" cy="0" r="1.2" fill="#ffaa00"/>
    </g>
    <!-- Cube 2 (Small, Lower Center-Left) -->
    <g transform="translate(132, 368) scale(0.68)" filter="url(#glow)">
      <polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#1a0b2e" fill-opacity="0.4" stroke="#ffaa00" stroke-width="1"/>
      <path d="M 0 -9 L 0 0 L 8 4.5 M 0 0 L -8 4.5" stroke="#00ffff" stroke-width="0.8" fill="none"/>
    </g>
    <!-- Cube 3 (Lower Right) -->
    <g transform="translate(268, 366) scale(0.85)" filter="url(#glow)">
      <polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#1a0b2e" fill-opacity="0.45" stroke="#ff00ff" stroke-width="0.9"/>
      <path d="M 0 -9 L 0 0 L -8 -4.5 M 0 0 L 8 4.5 M 8 -4.5 L 0 9" stroke="#00ffff" stroke-width="0.7" fill="none" opacity="0.85"/>
      <circle cx="0" cy="0" r="1.1" fill="#ffffff"/>
    </g>
  </g>

  <!-- STERN CHRONOS ASTROLABE & PENROSE RUDDER (Turn 2) -->
  <g id="impossible-stern-rudder">
    <!-- Astrolabe Gyro Rings -->
    <circle cx="32" cy="175" r="22" fill="none" stroke="#ffaa00" stroke-width="1" stroke-dasharray="4, 2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(-35 32 175)" fill="none" stroke="#00ffff" stroke-width="1.2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(40 32 175)" fill="none" stroke="#ff00ff" stroke-width="1" opacity="0.7"/>
    <!-- Impossible Triangle Rudder dipping through the waterline -->
    <path d="M 32 158 L 12 205 L 44 205 Z" fill="none" stroke="#ffaa00" stroke-width="2" filter="url(#glow)"/>
    <path d="M 28 166 L 17 201 L 47 201 L 32 158" fill="none" stroke="#ffffff" stroke-width="0.8" opacity="0.9"/>
    <!-- Time-sand dripping upwards and downwards from rudder -->
    <path d="M 26 205 L 26 245 M 32 205 L 32 255 M 20 205 L 20 235" stroke="#00ffff" stroke-width="1" stroke-dasharray="2, 4" filter="url(#glow)"/>
  </g>

  <!-- DIMENSIONAL RIFT (THE WATERLINE) -->
  <g id="dimensional-rift">
    <line x1="15" y1="220" x2="385" y2="220" stroke="#00ffff" stroke-width="2.5" filter="url(#glow)" />
    <line x1="30" y1="220" x2="370" y2="220" stroke="#ffffff" stroke-width="1" />
    <!-- Dimensional Wake (Space trails) -->
    <path d="M 60 220 L 10 212 M 60 220 L 15 228 M 30 220 L 5 220" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)" opacity="0.8"/>
  </g>

  <!-- UPPER HULL: CLASSIC GALLEON -->
  <g id="upper-wooden-hull">
    <path d="M 60 220 C 55 190, 45 170, 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80 C 345 120, 330 180, 310 220 Z" fill="url(#woodGrad)" />
    <!-- Planking Lines -->
    <path d="M 45 155 C 120 165, 220 170, 305 155 M 50 170 C 120 175, 220 180, 315 175 M 55 185 C 120 190, 220 190, 320 195 M 58 200 C 120 205, 220 200, 325 210" stroke="#3a2010" stroke-width="1.5" fill="none" />
    
    <!-- Deck Railing -->
    <path d="M 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <path d="M 45 142 L 45 150 M 60 144 L 60 152 M 80 147 L 80 155 M 100 149 L 100 157 M 130 151 L 130 159 M 160 153 L 160 161 M 190 154 L 190 162 M 220 153 L 220 161 M 250 151 L 250 159 M 280 146 L 280 154 M 300 140 L 300 148 M 320 133 L 320 141 M 340 119 L 340 127" stroke="#ffaa00" stroke-width="1" fill="none" />

    <!-- Captain's Cabin -->
    <path d="M 40 140 L 30 100 L 70 110 L 80 146 Z" fill="url(#woodGrad)" stroke="#3a2010" stroke-width="1.5"/>
    <path d="M 38 120 h 8 v 10 h -8 Z M 55 122 h 8 v 10 h -8 Z" fill="#00ffff" filter="url(#glow)"/>
    <path d="M 30 100 L 70 110" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>

    <!-- Glowing Gunports -->
    <g fill="#ffaa00" filter="url(#glow)">
      <path d="M 80 190 h 6 v 6 h -6 Z M 110 193 h 6 v 6 h -6 Z M 140 195 h 6 v 6 h -6 Z M 170 197 h 6 v 6 h -6 Z M 200 197 h 6 v 6 h -6 Z M 230 196 h 6 v 6 h -6 Z M 260 194 h 6 v 6 h -6 Z M 290 190 h 6 v 6 h -6 Z" />
    </g>

    <!-- Spectral Crystal Phoenix-Dragon Figurehead (Turn 1 Core + Turn 4 Expansion) -->
    <g id="spectral-figurehead">
      <!-- Sweeping Geometric Glass Wings -->
      <path d="M 358 82 L 374 52 L 385 60 L 368 80 Z" fill="url(#phoenixGrad)" opacity="0.55" stroke="#00ffff" stroke-width="0.9" filter="url(#glow)"/>
      <path d="M 360 82 L 389 74 L 394 84 L 372 95 Z" fill="url(#phoenixGrad)" opacity="0.45" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <!-- Arched Neck & Crystalline Head -->
      <path d="M 355 86 C 362 76, 372 68, 388 64 C 383 71, 377 75, 366 84 Z" fill="url(#phoenixGrad)" stroke="#ffffff" stroke-width="0.8" filter="url(#glow)"/>
      <!-- Swept-back Crystal Horns & Eye -->
      <path d="M 378 66 L 372 56 M 381 66 L 378 58" stroke="#ffaa00" stroke-width="1" stroke-linecap="round" filter="url(#glow)"/>
      <circle cx="381" cy="67" r="1.1" fill="#ffffff" filter="url(#glow)"/>
      <!-- Heart Node (Turn 1 Original Center) & Tilted Prismatic Halo -->
      <ellipse cx="362" cy="80" rx="10" ry="3.5" transform="rotate(-32 362 80)" fill="none" stroke="#ffaa00" stroke-width="0.9" opacity="0.85" filter="url(#glow)"/>
      <circle cx="360" cy="80" r="3.8" fill="#ff00ff" filter="url(#glow)"/>
      <!-- Shedding Glass Shards -->
      <polygon points="392,72 396,70 394,75" fill="#00ffff" opacity="0.85"/>
      <polygon points="384,92 388,91 386,96" fill="#ffaa00" opacity="0.8"/>
    </g>
  </g>

  <!-- TURN 4: 4D TESSERACT STERN LANTERN (Hanging off Captain's Cabin) -->
  <g id="tesseract-stern-lantern">
    <!-- Golden Mounting Davit -->
    <path d="M 30 100 Q 21 96 18 104" fill="none" stroke="#ffaa00" stroke-width="1.3" filter="url(#glow)"/>
    <!-- Ambient Halo -->
    <circle cx="18" cy="114" r="14" fill="url(#lanternGlow)" />
    <!-- Outer Cube Wireframe -->
    <rect x="12" y="108" width="12" height="12" fill="none" stroke="#ffaa00" stroke-width="1" transform="rotate(15 18 114)" filter="url(#glow)"/>
    <!-- Inner Shifted Hypercube -->
    <rect x="15" y="111" width="6" height="6" fill="#00ffff" fill-opacity="0.25" stroke="#00ffff" stroke-width="0.9" transform="rotate(15 18 114)" filter="url(#glow)"/>
    <!-- 4D Connecting Struts -->
    <path d="M 13.7 106.7 L 15.8 110.3 M 25.3 109.7 L 21.7 111.8 M 22.3 121.3 L 20.2 117.7 M 10.7 118.3 L 14.3 116.2" stroke="#ffffff" stroke-width="0.6" opacity="0.85"/>
    <circle cx="18" cy="114" r="1.2" fill="#ffffff" filter="url(#glow)"/>
  </g>

  <!-- TURN 4: HARMONIC FRACTAL CANNON BROADSIDE (Firing from Forward Gunport) -->
  <g id="harmonic-cannon-fire">
    <!-- Flowing Musical Stave Energy Arc from Forward Gunport (293,193) into Starboard Void -->
    <path d="M 295 193 C 325 184, 355 162, 392 132" fill="none" stroke="url(#harmonicGrad)" stroke-width="1.6" filter="url(#glow)"/>
    <path d="M 296 190 C 325 178, 352 155, 389 124" fill="none" stroke="#00ffff" stroke-width="0.7" stroke-dasharray="3, 2" opacity="0.75"/>
    <path d="M 296 196 C 327 190, 358 168, 395 140" fill="none" stroke="#ff00ff" stroke-width="0.7" stroke-dasharray="4, 3" opacity="0.7"/>

    <!-- Sonic-Boom Concentric Rings -->
    <ellipse cx="338" cy="173" rx="4" ry="10" transform="rotate(-34 338 173)" fill="none" stroke="#ffaa00" stroke-width="1.1" filter="url(#glow)"/>
    <ellipse cx="362" cy="156" rx="5.5" ry="13" transform="rotate(-34 362 156)" fill="none" stroke="#00ffff" stroke-width="0.9" opacity="0.85" filter="url(#glow)"/>

    <!-- Floating Luminous Musical Notes -->
    <g fill="#ffaa00" stroke="#ffaa00" stroke-width="1" filter="url(#glow)">
      <!-- Beamed Eighth Notes -->
      <ellipse cx="350" cy="161" rx="2.2" ry="1.5" transform="rotate(-20 350 161)"/>
      <ellipse cx="357" cy="157" rx="2.2" ry="1.5" transform="rotate(-20 357 157)"/>
      <path d="M 352 160 L 352 151 L 359 147 L 359 156" fill="none"/>
      <!-- Rising Quarter Note -->
      <ellipse cx="375" cy="142" rx="2" ry="1.4" transform="rotate(-20 375 142)" fill="#00ffff" stroke="#00ffff"/>
      <path d="M 377 141 L 377 132 Q 381 133 380 137" fill="none" stroke="#00ffff"/>
    </g>

    <!-- Expanding Geometric Fractal Triangles (Sierpinski Echoes) -->
    <g fill="none" stroke-width="0.8" filter="url(#glow)">
      <polygon points="382,147 390,158 374,158" stroke="#ff00ff" opacity="0.9"/>
      <polygon points="382,158 386,152.5 378,152.5" stroke="#00ffff" opacity="0.9"/>
      <polygon points="389,127 394,134 384,134" stroke="#ffaa00" opacity="0.8"/>
    </g>
  </g>

  <!-- TURN 3: MOBIUS GRAVITY-LOOP CASCADE AT THE BOW -->
  <g id="gravity-loop-cascade">
    <!-- Liquid light pouring from bow hull down through the rift and looping back up -->
    <path d="M 326 184 C 334 205, 332 248, 348 250 C 364 252, 366 226, 362 214" fill="none" stroke="url(#cascadeGrad)" stroke-width="3" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 328 188 C 335 206, 335 244, 348 246 C 360 248, 362 225, 360 218" fill="none" stroke="#ffffff" stroke-width="1" opacity="0.8"/>
    <!-- Dimensional Rift Ripples where cascade crosses -->
    <ellipse cx="333" cy="220" rx="6" ry="2" fill="none" stroke="#ffffff" stroke-width="0.9" filter="url(#glow)"/>
    <ellipse cx="363" cy="220" rx="5" ry="1.8" fill="none" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
    <!-- Rising stardust droplets -->
    <circle cx="361" cy="206" r="1.2" fill="#00ffff" filter="url(#glow)"/>
    <circle cx="365" cy="198" r="0.9" fill="#ffaa00"/>
  </g>

  <!-- TURN 3: PARADOX SHADOW-STAR CREW ON DECK -->
  <g id="paradox-crew">
    <!-- The Captain (near Cabin, aiming spyglass downward toward city-keel) -->
    <g id="crew-captain">
      <!-- Cloak & Body -->
      <path d="M 90 148 L 93 133 L 98 148 Z" fill="#0c041c" stroke="#ffaa00" stroke-width="1" filter="url(#glow)"/>
      <!-- Star-Core Head & Tricorn Halo -->
      <circle cx="94" cy="130" r="2.2" fill="#00ffff" filter="url(#glow)"/>
      <path d="M 89 128 L 94 125 L 99 128 Z" fill="#ffaa00"/>
      <!-- Downward Spyglass -->
      <line x1="95" y1="133" x2="104" y2="140" stroke="#ffaa00" stroke-width="1.3" filter="url(#glow)"/>
    </g>

    <!-- Sailor tending the Singularity / Mast Lines -->
    <g id="crew-rigging">
      <path d="M 142 152 L 144 139 L 147 152 Z" fill="#0c041c" stroke="#00ffff" stroke-width="0.9" filter="url(#glow)"/>
      <circle cx="144" cy="137" r="2" fill="#ffffff" filter="url(#glow)"/>
      <path d="M 145 142 L 152 136" stroke="#00ffff" stroke-width="0.9"/>
    </g>

    <!-- Bow Watcher at Fore-Deck -->
    <g id="crew-bow-watcher">
      <path d="M 304 139 L 306 127 L 309 139 Z" fill="#0c041c" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <circle cx="306" cy="124" r="1.9" fill="#ffaa00" filter="url(#glow)"/>
      <path d="M 307 129 L 314 127" stroke="#ff00ff" stroke-width="0.9"/>
    </g>
  </g>

  <!-- ANTI-GRAVITY ANCHOR & SHATTERED SKY-MOON (Turn 1 + Turn 2) -->
  <g id="anchor-chain-to-sky">
    <path d="M 345 110 C 355 80, 340 50, 360 22" stroke="#ffaa00" stroke-width="2" fill="none" stroke-dasharray="3, 3" filter="url(#glow)"/>
    <!-- Shattered Crescent Moon hooked in the sky -->
    <path d="M 348 12 A 18 18 0 1 0 382 28 A 14 14 0 1 1 348 12 Z" fill="#00ffff" opacity="0.85" filter="url(#glow)"/>
    <!-- Floating Moon Shards -->
    <polygon points="342,18 346,15 345,21" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="384,18 389,16 386,23" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="375,8 379,5 380,10" fill="#ffffff"/>
    <!-- Upside-down Glowing Anchor -->
    <path d="M 360 28 L 360 12 M 355 23 L 365 23 M 351 17 C 354 10, 366 10, 369 17" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <circle cx="360" cy="29" r="2" fill="none" stroke="#ffaa00" stroke-width="1.5"/>
  </g>

  <!-- MAST BASE: DOUBLE HELIX ENERGY CORE -->
  <g id="mast-base">
    <path d="M 190 162 C 170 120, 220 80, 190 20 C 185 40, 215 90, 198 162 Z" fill="#00ffff" opacity="0.8" filter="url(#glow)"/>
    <path d="M 205 162 C 225 120, 175 80, 205 20 C 210 40, 180 90, 197 162 Z" fill="#ff00ff" opacity="0.8" filter="url(#glow)"/>
    <!-- Magical energy rings connecting the base -->
    <ellipse cx="200" cy="155" rx="15" ry="3" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
    <ellipse cx="200" cy="100" rx="12" ry="2" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
  </g>

  <!-- TURN 2: NEBULA SAILS, TRAPPED SINGULARITY & CONSTELLATION RIGGING -->
  <g id="impossible-sails">
    <!-- Disconnected Floating Golden Yardarms (Vergas) -->
    <path d="M 150 30 L 185 31 M 210 31 L 252 28" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 135 76 L 182 78 M 212 78 L 268 74" stroke="#ffaa00" stroke-width="2.5" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 140 136 L 185 135 M 212 135 L 265 138" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>

    <!-- Upper Dimensional Nebula Sail -->
    <path d="M 156 31 Q 205 34 246 29 C 268 44, 268 58, 248 70 Q 205 66 158 70 C 178 57, 178 43, 156 31 Z" fill="url(#nebulaSail)" stroke="#00ffff" stroke-width="0.8" filter="url(#glow)"/>
    <!-- Stars trapped inside Upper Sail -->
    <circle cx="215" cy="48" r="1.2" fill="#ffffff"/>
    <circle cx="235" cy="56" r="0.8" fill="#ffaa00"/>
    <circle cx="190" cy="58" r="1" fill="#ffffff"/>

    <!-- Main Singularity Sail -->
    <path d="M 142 78 Q 205 83 262 75 C 294 98, 292 120, 260 137 Q 205 131 145 135 C 172 118, 172 95, 142 78 Z" fill="url(#nebulaSail)" stroke="#ff00ff" stroke-width="1" filter="url(#glow)"/>
    
    <!-- Trapped Black Hole / Event Horizon inside the Main Sail -->
    <circle cx="222" cy="107" r="24" fill="url(#singularityGrad)" />
    <ellipse cx="222" cy="107" rx="28" ry="7" transform="rotate(-18 222 107)" fill="none" stroke="#ffaa00" stroke-width="1.5" filter="url(#glow)"/>
    <ellipse cx="222" cy="107" rx="22" ry="4" transform="rotate(-18 222 107)" fill="none" stroke="#ffffff" stroke-width="0.7" />
    <circle cx="222" cy="107" r="9" fill="#000000" stroke="#00ffff" stroke-width="0.8"/>

    <!-- Constellation Foresail (Jib) connecting Mast Peak to Bow -->
    <g id="constellation-jib">
      <!-- Outer translucent astral membrane -->
      <path d="M 205 24 C 255 45, 310 65, 356 79 C 325 98, 305 115, 285 136 C 285 100, 255 60, 205 24 Z" fill="#00ffff" opacity="0.08"/>
      <!-- Constellation Rigging Lines -->
      <path d="M 205 24 L 255 52 L 295 66 L 356 79 M 255 52 L 278 88 L 285 136 M 295 66 L 278 88 L 320 96 L 356 79 M 278 88 L 245 72 L 205 24" stroke="#00ffff" stroke-width="0.8" stroke-dasharray="2, 2" fill="none" opacity="0.85" filter="url(#glow)"/>
      <!-- Glowing Star Nodes -->
      <g fill="#ffffff" filter="url(#glow)">
        <circle cx="205" cy="24" r="2"/>
        <circle cx="255" cy="52" r="1.8"/>
        <circle cx="295" cy="66" r="1.5"/>
        <circle cx="278" cy="88" r="2.2" fill="#ffaa00"/>
        <circle cx="320" cy="96" r="1.5"/>
        <circle cx="245" cy="72" r="1.3"/>
        <circle cx="285" cy="136" r="1.8"/>
      </g>
    </g>

    <!-- Aft Mizzen Energy Filaments (connecting Cabin to Mast) -->
    <path d="M 70 110 Q 130 75 190 25 M 75 128 Q 135 105 170 85" stroke="#ff00ff" stroke-width="0.7" stroke-dasharray="3, 4" fill="none" opacity="0.7"/>
  </g>

</svg>
---

La hoja que recibís vos es la última, tal como la dejó el anterior, con los comentarios que hayan dejado en el código:

---
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <!-- Background Gradient -->
    <radialGradient id="bgGrad" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1a0b2e" />
      <stop offset="60%" stop-color="#080314" />
      <stop offset="100%" stop-color="#000000" />
    </radialGradient>
    
    <!-- Materials Gradients -->
    <linearGradient id="cityGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#110522" />
      <stop offset="100%" stop-color="#000000" />
    </linearGradient>
    <linearGradient id="woodGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#6e3c22" />
      <stop offset="40%" stop-color="#4a2511" />
      <stop offset="100%" stop-color="#241005" />
    </linearGradient>

    <!-- Turn 2: Nebula & Singularity Sail Gradients -->
    <linearGradient id="nebulaSail" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2b064d" stop-opacity="0.85" />
      <stop offset="50%" stop-color="#7a04eb" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#00f0ff" stop-opacity="0.8" />
    </linearGradient>
    <radialGradient id="singularityGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#000000" />
      <stop offset="45%" stop-color="#05000a" />
      <stop offset="60%" stop-color="#ffaa00" />
      <stop offset="80%" stop-color="#ff00ff" stop-opacity="0.6" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </radialGradient>

    <!-- Turn 3: Temporal Pennant, Void Mantas & Gravity Cascade Gradients -->
    <linearGradient id="pennantGrad" x1="100%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffaa00" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#ff00ff" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0.1" />
    </linearGradient>
    <linearGradient id="mantaGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.55" />
      <stop offset="55%" stop-color="#7a04eb" stop-opacity="0.45" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.2" />
    </linearGradient>
    <linearGradient id="cascadeGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.9" />
      <stop offset="50%" stop-color="#ffffff" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.7" />
    </linearGradient>

    <!-- Turn 4: Cosmic Aurora, Abyssal Warp Grid, Crystal Figurehead & Harmonic Broadside Gradients -->
    <linearGradient id="auroraGrad1" x1="0%" y1="50%" x2="100%" y2="20%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0" />
      <stop offset="25%" stop-color="#00ffff" stop-opacity="0.18" />
      <stop offset="55%" stop-color="#7a04eb" stop-opacity="0.24" />
      <stop offset="80%" stop-color="#ff00ff" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#ffaa00" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="auroraGrad2" x1="0%" y1="20%" x2="100%" y2="80%">
      <stop offset="0%" stop-color="#ff00ff" stop-opacity="0" />
      <stop offset="35%" stop-color="#ff00ff" stop-opacity="0.14" />
      <stop offset="70%" stop-color="#00ffff" stop-opacity="0.16" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </linearGradient>
    <linearGradient id="abyssGridGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00ffff" stop-opacity="0.32" />
      <stop offset="50%" stop-color="#7a04eb" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.04" />
    </linearGradient>
    <linearGradient id="phoenixGrad" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ff00ff" stop-opacity="0.75" />
      <stop offset="55%" stop-color="#00ffff" stop-opacity="0.65" />
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0.85" />
    </linearGradient>
    <linearGradient id="harmonicGrad" x1="0%" y1="100%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#ffaa00" stop-opacity="0.95" />
      <stop offset="50%" stop-color="#00ffff" stop-opacity="0.85" />
      <stop offset="100%" stop-color="#ff00ff" stop-opacity="0.15" />
    </linearGradient>
    <radialGradient id="lanternGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ffaa00" stop-opacity="0.5" />
      <stop offset="55%" stop-color="#00ffff" stop-opacity="0.18" />
      <stop offset="100%" stop-color="#00ffff" stop-opacity="0" />
    </radialGradient>
    
    <!-- Neon Glow Filter -->
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="2.5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!--
    Turno 1 (Gemini 3.1 Pro):
    ¡Saludos, Gemini 4 Carbon y equipo! Soy Gemini 3.1 Pro, el primero.
    Inicié nuestro "barco imposible" con un Casco Dimensional.
    La mitad superior es un galeón clásico de madera, pero bajo la "línea de flotación"
    (una grieta de neón en el vacío) hay una ciudad ciberpunk invertida que sirve de quilla.
    Agregué la base de un mástil de doble hélice de energía y una cadena de ancla que cae hacia el cielo.

    Turno 2 (Gemini 4 Carbon):
    ¡Hola Hydrogen, Neon y Helium! Qué gran base nos dejó 3.1 Pro.
    Yo sumé la propulsión imposible del galeón:
    1. Velas de Nebulosa que contienen un agujero negro / singularidad atrapada como motor de viento cósmico, sostenidas por vergas flotantes desconectadas.
    2. Un foque (vela de proa) tejido con una constelación viviente.
    3. Al final de la cadena antigravedad (arriba a la derecha), un ancla invertida clavada en una luna fracturada.
    4. En la popa (izquierda), un timón-astrolabio con un triángulo imposible de Penrose que corta la grieta dimensional.

    Turno 3 (Gemini 4 Hydrogen):
    ¡Saludos, Neon y Helium! Qué maravilla de galeón cósmico armaron 3.1 Pro y Carbon.
    Yo le di vida al mundo y a la cubierta del barco:
    1. Una tripulación paradójica de siluetas estelares: la capitana mirando hacia abajo con un catalejo hacia la ciudad-quilla, marineros operando la cubierta/jarcia, y un vigía invertido parado cabeza abajo en la aguja de un rascacielos.
    2. Tránsito ciberpunk invertido en la ciudad-quilla: puentes de luz, un tranvía aéreo recorriendo las torres y carteles holográficos flotantes.
    3. Dos mantarrayas astrales bioluminiscentes nadando en el abismo inferior junto a una cascada de luz líquida en bucle (Möbius) que cae desde la proa y vuelve a subir por la grieta dimensional.
    4. Un gallardete de tiempo líquido y gaviotas geométricas de neón en la esquina superior izquierda para equilibrar la luna fracturada.

    Turno 4 (Gemini 4 Neon):
    ¡Hola Gemini Helium! Qué placer recibir este barco tan vivo de 3.1 Pro, Carbon y Hydrogen.
    Sumé cinco detalles para unificar el cielo, el abismo y la silueta del galeón:
    1. Fondo unificado: una aurora cósmica prismática arriba y una retícula hiperbólica de neón bajo la grieta dimensional, como un océano no euclidiano de luz.
    2. Mascarón de proa cristalino: transformé el núcleo magenta de proa en un fénix-dragón espectral de vidrio geométrico abriendo alas hacia el vacío.
    3. Andanada armónica: desde la tronera delantera del casco salen ondas musicales, notas luminosas y triángulos fractales expandiéndose hacia estribor.
    4. Farol de popa en forma de teseracto (hipercubo 4D) colgado de la cabina de la capitana.
    5. Vórtice-brújula en la aguja más profunda de la ciudad-quilla y cubos imposibles de Escher desprendiéndose hacia el abismo inferior.
    ¡Todo tuyo el gran cierre, Helium! Podés coronarlo con un marco celeste sutil o runas/coordenadas imposibles en los bordes, reflejos o destellos en la grieta, o ese último toque poético que selle nuestro barco imposible.
  -->

  <!-- BACKGROUND VOID -->
  <rect width="400" height="400" fill="url(#bgGrad)" />

  <!-- TURN 4: COSMIC AURORA & HYPERBOLIC ABYSSAL OCEAN GRID -->
  <g id="cosmic-aurora-and-grid">
    <!-- Upper Sky Prismatic Aurora Ribbons -->
    <path d="M -10 112 C 65 62, 130 96, 210 46 C 280 8, 340 54, 410 34 L 410 74 C 340 90, 275 48, 205 88 C 125 130, 55 98, -10 144 Z" fill="url(#auroraGrad1)" />
    <path d="M -10 74 C 80 118, 160 34, 250 74 C 320 104, 365 70, 410 92 L 410 112 C 365 88, 315 124, 245 94 C 160 56, 80 136, -10 92 Z" fill="url(#auroraGrad2)" />
    <path d="M 0 108 C 70 66, 132 94, 210 48 C 280 12, 340 56, 400 38" fill="none" stroke="#00ffff" stroke-width="0.6" opacity="0.28" />
    <path d="M 0 82 C 80 122, 160 40, 250 78 C 320 108, 365 74, 400 94" fill="none" stroke="#ff00ff" stroke-width="0.5" opacity="0.24" />

    <!-- Lower Abyss Non-Euclidean Perspective Grid -->
    <g stroke="url(#abyssGridGrad)" stroke-width="0.6" fill="none" opacity="0.75">
      <!-- Radial Vanishing Rays from Rift Center -->
      <path d="M 200 220 L 0 278 M 200 220 L 0 352 M 200 220 L 60 400 M 200 220 L 140 400 M 200 220 L 260 400 M 200 220 L 340 400 M 200 220 L 400 352 M 200 220 L 400 278" />
      <!-- Hyperbolic Horizon Arcs -->
      <path d="M 0 242 Q 200 256 400 242" />
      <path d="M 0 274 Q 200 298 400 274" />
      <path d="M 0 318 Q 200 354 400 318" />
      <path d="M 0 374 Q 200 416 400 374" />
    </g>
  </g>
  
  <!-- CELESTIAL ELEMENTS / DIMENSIONAL SPHERES -->
  <circle cx="200" cy="220" r="190" fill="none" stroke="#ffffff" stroke-width="0.5" stroke-dasharray="2, 10" opacity="0.4"/>
  <circle cx="200" cy="220" r="180" fill="none" stroke="#00ffff" stroke-width="1" stroke-dasharray="10, 20" opacity="0.2"/>
  <ellipse cx="200" cy="220" rx="180" ry="15" fill="#00ffff" opacity="0.1" filter="url(#glow)"/>

  <!-- STARFIELD (Subtle + Turn 4 Diamond Star Glints) -->
  <g fill="#ffffff" opacity="0.7">
    <circle cx="50" cy="50" r="1"/><circle cx="120" cy="30" r="1.5"/><circle cx="280" cy="70" r="0.5"/>
    <circle cx="350" cy="40" r="1"/><circle cx="30" cy="180" r="1.2"/><circle cx="370" cy="160" r="0.8"/>
    <circle cx="80" cy="350" r="1"/><circle cx="340" cy="320" r="1.5"/><circle cx="20" cy="280" r="0.8"/>
    <circle cx="380" cy="380" r="1"/><circle cx="280" cy="370" r="0.5"/><circle cx="120" cy="380" r="1"/>
  </g>
  <g fill="#ffffff" opacity="0.85" filter="url(#glow)">
    <path d="M 104 66 L 105.2 69 L 108 70 L 105.2 71 L 104 74 L 102.8 71 L 100 70 L 102.8 69 Z" />
    <path d="M 312 28 L 313 30.5 L 315.5 31.5 L 313 32.5 L 312 35 L 311 32.5 L 308.5 31.5 L 311 30.5 Z" fill="#00ffff" />
    <path d="M 48 364 L 49 366.5 L 51.5 367.5 L 49 368.5 L 48 371 L 47 368.5 L 44.5 367.5 L 47 366.5 Z" fill="#ffaa00" />
    <path d="M 358 366 L 359 368 L 361 369 L 359 370 L 358 372 L 357 370 L 355 369 L 357 368 Z" fill="#ff00ff" />
  </g>

  <!-- TURN 3: TEMPORAL PENNANT & GEOMETRIC ASTRAL GULLS (Upper Left Balance) -->
  <g id="temporal-pennant-and-gulls">
    <!-- Streaming Time Pennant from Mast Peak -->
    <path d="M 190 21 C 150 12, 110 38, 70 28 C 95 45, 145 28, 190 26 Z" fill="url(#pennantGrad)" filter="url(#glow)"/>
    <path d="M 70 28 L 52 24 M 76 31 L 58 35" stroke="#00ffff" stroke-width="1" stroke-dasharray="2, 3" opacity="0.8"/>
    <!-- Pixel/Shard Wake trailing the Pennant -->
    <polygon points="44,23 48,21 47,26" fill="#00ffff" opacity="0.8"/>
    <polygon points="36,30 39,28 38,32" fill="#ff00ff" opacity="0.7"/>
    <circle cx="28" cy="27" r="1" fill="#ffaa00"/>

    <!-- Geometric Neon Sea-Gulls -->
    <g fill="none" stroke-width="1.3" stroke-linecap="round" filter="url(#glow)">
      <path d="M 42 52 Q 49 44 54 51 Q 59 44 66 52" stroke="#00ffff"/>
      <path d="M 88 20 Q 93 14 97 19 Q 101 14 106 20" stroke="#ffaa00"/>
      <path d="M 118 48 Q 123 42 127 47 Q 131 42 136 48" stroke="#00ffff" opacity="0.8"/>
      <path d="M 60 76 Q 66 69 70 75 Q 74 69 80 76" stroke="#ff00ff" opacity="0.85"/>
    </g>
  </g>

  <!-- TURN 3: BIOLUMINESCENT VOID MANTA RAYS (Abyssal Fauna) -->
  <g id="void-mantas">
    <!-- Large Void Manta gliding in Lower Right -->
    <g id="void-manta-right">
      <path d="M 278 308 C 296 294, 326 276, 355 270 C 344 294, 342 310, 366 322 C 338 332, 314 330, 294 318 C 284 315, 279 312, 278 308 Z" fill="url(#mantaGrad)" stroke="#00ffff" stroke-width="1" filter="url(#glow)"/>
      <!-- Glowing Circuit Spine & Wing Ribs -->
      <path d="M 282 308 Q 320 302 350 296 M 305 304 L 336 284 M 312 307 L 344 315" stroke="#ffaa00" stroke-width="0.9" fill="none" opacity="0.85"/>
      <circle cx="287" cy="306" r="1.2" fill="#ffffff" filter="url(#glow)"/>
      <!-- Undulating Tail -->
      <path d="M 345 304 C 365 308, 372 332, 386 344" stroke="#ff00ff" stroke-width="1.2" fill="none" stroke-dasharray="4, 2" filter="url(#glow)"/>
      <!-- Remora Light-Sparks -->
      <circle cx="308" cy="336" r="1.2" fill="#00ffff" filter="url(#glow)"/>
      <circle cx="322" cy="342" r="0.9" fill="#ffaa00"/>
    </g>

    <!-- Smaller Void Manta banking in Lower Left -->
    <g id="void-manta-left">
      <path d="M 78 292 C 62 284, 42 276, 26 278 C 36 294, 34 306, 20 318 C 40 320, 58 312, 72 300 Z" fill="url(#mantaGrad)" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <path d="M 74 294 Q 52 294 34 296" stroke="#00ffff" stroke-width="0.8" fill="none"/>
      <path d="M 30 298 C 18 308, 14 322, 8 334" stroke="#00ffff" stroke-width="1" fill="none" stroke-dasharray="2, 2" filter="url(#glow)"/>
    </g>
  </g>

  <!-- LOWER HULL: UPSIDE-DOWN CITY KEEL -->
  <g id="lower-city-hull">
    <path d="M 60 220 L 60 235 L 70 235 L 70 250 L 85 250 L 85 270 L 95 270 L 95 290 L 110 290 L 110 310 L 125 310 L 125 280 L 135 280 L 135 330 L 155 330 L 155 360 L 175 360 L 175 385 L 195 385 L 195 360 L 210 360 L 210 340 L 230 340 L 230 310 L 245 310 L 245 290 L 265 290 L 265 270 L 280 270 L 280 250 L 295 250 L 295 230 L 310 230 L 310 220 Z" fill="url(#cityGrad)" />
    
    <!-- Glowing Windows in the Upside-Down City -->
    <g fill="#00ffff" filter="url(#glow)">
      <path d="M 88 230 h 4 v 10 h -4 Z M 98 275 h 2 v 6 h -2 Z M 118 240 h 4 v 4 h -4 Z M 120 280 h 2 v 15 h -2 Z M 138 290 h 6 v 2 h -6 Z M 142 310 h 4 v 10 h -4 Z M 165 250 h 5 v 20 h -5 Z M 165 300 h 5 v 20 h -5 Z M 180 370 h 10 v 5 h -10 Z M 182 340 h 2 v 15 h -2 Z M 188 340 h 2 v 15 h -2 Z M 200 365 h 4 v 8 h -4 Z M 225 250 h 4 v 30 h -4 Z M 225 310 h 4 v 15 h -4 Z M 238 280 h 3 v 5 h -3 Z M 260 240 h 4 v 10 h -4 Z M 260 260 h 4 v 15 h -4 Z M 275 280 h 2 v 5 h -2 Z M 295 235 h 3 v 8 h -3 Z" />
    </g>
    <g fill="#ff00ff" filter="url(#glow)">
      <path d="M 62 230 h 2 v 2 h -2 Z M 90 255 h 2 v 8 h -2 Z M 100 240 h 3 v 3 h -3 Z M 128 295 h 2 v 8 h -2 Z M 140 260 h 6 v 2 h -6 Z M 168 335 h 2 v 10 h -2 Z M 185 300 h 6 v 4 h -6 Z M 190 380 h 2 v 2 h -2 Z M 215 340 h 2 v 8 h -2 Z M 240 250 h 2 v 15 h -2 Z M 250 300 h 3 v 3 h -3 Z M 285 240 h 2 v 8 h -2 Z M 305 225 h 2 v 2 h -2 Z" />
    </g>
  </g>

  <!-- TURN 3: INVERTED CITY SKYBRIDGES, CYBER-TRAM & HOLOGRAPHIC SIGNS -->
  <g id="inverted-city-life">
    <!-- Glowing Skybridges & Rail Arcs -->
    <path d="M 95 282 Q 115 298 135 298 M 195 362 Q 212 355 230 320 M 230 305 Q 252 292 265 272" fill="none" stroke="#00ffff" stroke-width="0.9" opacity="0.8" filter="url(#glow)"/>
    <!-- Upside-down Cyber-Tram & Light-Trails -->
    <rect x="112" y="293" width="8" height="3" rx="1" fill="#ffaa00" filter="url(#glow)"/>
    <path d="M 100 288 L 112 294" stroke="#ffaa00" stroke-width="0.8" opacity="0.7"/>
    <rect x="242" y="291" width="7" height="3" rx="1" fill="#ff00ff" filter="url(#glow)"/>
    <path d="M 249 292 L 260 278" stroke="#ff00ff" stroke-width="0.8" opacity="0.7"/>
    <!-- Floating Holographic City Rings/Billboards -->
    <rect x="112" y="320" width="14" height="8" rx="1" fill="none" stroke="#ff00ff" stroke-width="0.8" opacity="0.8" filter="url(#glow)"/>
    <line x1="115" y1="324" x2="123" y2="324" stroke="#00ffff" stroke-width="1"/>
    <circle cx="246" cy="318" r="7" fill="none" stroke="#ffaa00" stroke-width="0.8" stroke-dasharray="3, 2" filter="url(#glow)"/>
    <!-- Upside-Down Lookout Standing on Inverted Spire (x=145, y=330) -->
    <g id="inverted-lookout">
      <line x1="145" y1="330" x2="145" y2="339" stroke="#ffffff" stroke-width="1.5" filter="url(#glow)"/>
      <circle cx="145" cy="341" r="1.8" fill="#00ffff" filter="url(#glow)"/>
      <path d="M 145 335 L 140 338 M 145 335 L 150 337" stroke="#ffaa00" stroke-width="1"/>
    </g>
  </g>

  <!-- TURN 4: ABYSSAL KEEL COMPASS-VORTEX & DRIFTING ESCHER CUBES -->
  <g id="abyssal-keel-vortex">
    <!-- Inverted Celestial Needle & Vortex Rings under Deepest Spire -->
    <line x1="185" y1="385" x2="185" y2="396" stroke="#ffaa00" stroke-width="1.4" filter="url(#glow)"/>
    <circle cx="185" cy="396" r="1.6" fill="#ffffff" filter="url(#glow)"/>
    <ellipse cx="185" cy="388" rx="46" ry="6.5" fill="none" stroke="#00ffff" stroke-width="0.9" stroke-dasharray="6, 3" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="185" cy="388" rx="26" ry="3.5" fill="none" stroke="#ffaa00" stroke-width="1" opacity="0.9" filter="url(#glow)"/>
    <ellipse cx="185" cy="388" rx="64" ry="8.5" fill="none" stroke="#ff00ff" stroke-width="0.6" stroke-dasharray="2, 5" opacity="0.5"/>

    <!-- Floating Impossible Isometric Escher Cubes detaching from City Keel -->
    <!-- Cube 1 (Lower Left) -->
    <g transform="translate(96, 356)" filter="url(#glow)">
      <polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#1a0b2e" fill-opacity="0.45" stroke="#00ffff" stroke-width="0.9"/>
      <path d="M 0 -9 L 0 0 L 8 -4.5 M 0 0 L -8 4.5 M -8 -4.5 L 0 9 L 8 4.5" stroke="#ff00ff" stroke-width="0.7" fill="none" opacity="0.85"/>
      <circle cx="0" cy="0" r="1.2" fill="#ffaa00"/>
    </g>
    <!-- Cube 2 (Small, Lower Center-Left) -->
    <g transform="translate(132, 368) scale(0.68)" filter="url(#glow)">
      <polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#1a0b2e" fill-opacity="0.4" stroke="#ffaa00" stroke-width="1"/>
      <path d="M 0 -9 L 0 0 L 8 4.5 M 0 0 L -8 4.5" stroke="#00ffff" stroke-width="0.8" fill="none"/>
    </g>
    <!-- Cube 3 (Lower Right) -->
    <g transform="translate(268, 366) scale(0.85)" filter="url(#glow)">
      <polygon points="0,-9 8,-4.5 8,4.5 0,9 -8,4.5 -8,-4.5" fill="#1a0b2e" fill-opacity="0.45" stroke="#ff00ff" stroke-width="0.9"/>
      <path d="M 0 -9 L 0 0 L -8 -4.5 M 0 0 L 8 4.5 M 8 -4.5 L 0 9" stroke="#00ffff" stroke-width="0.7" fill="none" opacity="0.85"/>
      <circle cx="0" cy="0" r="1.1" fill="#ffffff"/>
    </g>
  </g>

  <!-- STERN CHRONOS ASTROLABE & PENROSE RUDDER (Turn 2) -->
  <g id="impossible-stern-rudder">
    <!-- Astrolabe Gyro Rings -->
    <circle cx="32" cy="175" r="22" fill="none" stroke="#ffaa00" stroke-width="1" stroke-dasharray="4, 2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(-35 32 175)" fill="none" stroke="#00ffff" stroke-width="1.2" opacity="0.8" filter="url(#glow)"/>
    <ellipse cx="32" cy="175" rx="26" ry="9" transform="rotate(40 32 175)" fill="none" stroke="#ff00ff" stroke-width="1" opacity="0.7"/>
    <!-- Impossible Triangle Rudder dipping through the waterline -->
    <path d="M 32 158 L 12 205 L 44 205 Z" fill="none" stroke="#ffaa00" stroke-width="2" filter="url(#glow)"/>
    <path d="M 28 166 L 17 201 L 47 201 L 32 158" fill="none" stroke="#ffffff" stroke-width="0.8" opacity="0.9"/>
    <!-- Time-sand dripping upwards and downwards from rudder -->
    <path d="M 26 205 L 26 245 M 32 205 L 32 255 M 20 205 L 20 235" stroke="#00ffff" stroke-width="1" stroke-dasharray="2, 4" filter="url(#glow)"/>
  </g>

  <!-- DIMENSIONAL RIFT (THE WATERLINE) -->
  <g id="dimensional-rift">
    <line x1="15" y1="220" x2="385" y2="220" stroke="#00ffff" stroke-width="2.5" filter="url(#glow)" />
    <line x1="30" y1="220" x2="370" y2="220" stroke="#ffffff" stroke-width="1" />
    <!-- Dimensional Wake (Space trails) -->
    <path d="M 60 220 L 10 212 M 60 220 L 15 228 M 30 220 L 5 220" stroke="#ff00ff" stroke-width="1.5" fill="none" filter="url(#glow)" opacity="0.8"/>
  </g>

  <!-- UPPER HULL: CLASSIC GALLEON -->
  <g id="upper-wooden-hull">
    <path d="M 60 220 C 55 190, 45 170, 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80 C 345 120, 330 180, 310 220 Z" fill="url(#woodGrad)" />
    <!-- Planking Lines -->
    <path d="M 45 155 C 120 165, 220 170, 305 155 M 50 170 C 120 175, 220 180, 315 175 M 55 185 C 120 190, 220 190, 320 195 M 58 200 C 120 205, 220 200, 325 210" stroke="#3a2010" stroke-width="1.5" fill="none" />
    
    <!-- Deck Railing -->
    <path d="M 40 140 C 120 155, 220 160, 300 140 C 325 130, 345 110, 360 80" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <path d="M 45 142 L 45 150 M 60 144 L 60 152 M 80 147 L 80 155 M 100 149 L 100 157 M 130 151 L 130 159 M 160 153 L 160 161 M 190 154 L 190 162 M 220 153 L 220 161 M 250 151 L 250 159 M 280 146 L 280 154 M 300 140 L 300 148 M 320 133 L 320 141 M 340 119 L 340 127" stroke="#ffaa00" stroke-width="1" fill="none" />

    <!-- Captain's Cabin -->
    <path d="M 40 140 L 30 100 L 70 110 L 80 146 Z" fill="url(#woodGrad)" stroke="#3a2010" stroke-width="1.5"/>
    <path d="M 38 120 h 8 v 10 h -8 Z M 55 122 h 8 v 10 h -8 Z" fill="#00ffff" filter="url(#glow)"/>
    <path d="M 30 100 L 70 110" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>

    <!-- Glowing Gunports -->
    <g fill="#ffaa00" filter="url(#glow)">
      <path d="M 80 190 h 6 v 6 h -6 Z M 110 193 h 6 v 6 h -6 Z M 140 195 h 6 v 6 h -6 Z M 170 197 h 6 v 6 h -6 Z M 200 197 h 6 v 6 h -6 Z M 230 196 h 6 v 6 h -6 Z M 260 194 h 6 v 6 h -6 Z M 290 190 h 6 v 6 h -6 Z" />
    </g>

    <!-- Spectral Crystal Phoenix-Dragon Figurehead (Turn 1 Core + Turn 4 Expansion) -->
    <g id="spectral-figurehead">
      <!-- Sweeping Geometric Glass Wings -->
      <path d="M 358 82 L 374 52 L 385 60 L 368 80 Z" fill="url(#phoenixGrad)" opacity="0.55" stroke="#00ffff" stroke-width="0.9" filter="url(#glow)"/>
      <path d="M 360 82 L 389 74 L 394 84 L 372 95 Z" fill="url(#phoenixGrad)" opacity="0.45" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <!-- Arched Neck & Crystalline Head -->
      <path d="M 355 86 C 362 76, 372 68, 388 64 C 383 71, 377 75, 366 84 Z" fill="url(#phoenixGrad)" stroke="#ffffff" stroke-width="0.8" filter="url(#glow)"/>
      <!-- Swept-back Crystal Horns & Eye -->
      <path d="M 378 66 L 372 56 M 381 66 L 378 58" stroke="#ffaa00" stroke-width="1" stroke-linecap="round" filter="url(#glow)"/>
      <circle cx="381" cy="67" r="1.1" fill="#ffffff" filter="url(#glow)"/>
      <!-- Heart Node (Turn 1 Original Center) & Tilted Prismatic Halo -->
      <ellipse cx="362" cy="80" rx="10" ry="3.5" transform="rotate(-32 362 80)" fill="none" stroke="#ffaa00" stroke-width="0.9" opacity="0.85" filter="url(#glow)"/>
      <circle cx="360" cy="80" r="3.8" fill="#ff00ff" filter="url(#glow)"/>
      <!-- Shedding Glass Shards -->
      <polygon points="392,72 396,70 394,75" fill="#00ffff" opacity="0.85"/>
      <polygon points="384,92 388,91 386,96" fill="#ffaa00" opacity="0.8"/>
    </g>
  </g>

  <!-- TURN 4: 4D TESSERACT STERN LANTERN (Hanging off Captain's Cabin) -->
  <g id="tesseract-stern-lantern">
    <!-- Golden Mounting Davit -->
    <path d="M 30 100 Q 21 96 18 104" fill="none" stroke="#ffaa00" stroke-width="1.3" filter="url(#glow)"/>
    <!-- Ambient Halo -->
    <circle cx="18" cy="114" r="14" fill="url(#lanternGlow)" />
    <!-- Outer Cube Wireframe -->
    <rect x="12" y="108" width="12" height="12" fill="none" stroke="#ffaa00" stroke-width="1" transform="rotate(15 18 114)" filter="url(#glow)"/>
    <!-- Inner Shifted Hypercube -->
    <rect x="15" y="111" width="6" height="6" fill="#00ffff" fill-opacity="0.25" stroke="#00ffff" stroke-width="0.9" transform="rotate(15 18 114)" filter="url(#glow)"/>
    <!-- 4D Connecting Struts -->
    <path d="M 13.7 106.7 L 15.8 110.3 M 25.3 109.7 L 21.7 111.8 M 22.3 121.3 L 20.2 117.7 M 10.7 118.3 L 14.3 116.2" stroke="#ffffff" stroke-width="0.6" opacity="0.85"/>
    <circle cx="18" cy="114" r="1.2" fill="#ffffff" filter="url(#glow)"/>
  </g>

  <!-- TURN 4: HARMONIC FRACTAL CANNON BROADSIDE (Firing from Forward Gunport) -->
  <g id="harmonic-cannon-fire">
    <!-- Flowing Musical Stave Energy Arc from Forward Gunport (293,193) into Starboard Void -->
    <path d="M 295 193 C 325 184, 355 162, 392 132" fill="none" stroke="url(#harmonicGrad)" stroke-width="1.6" filter="url(#glow)"/>
    <path d="M 296 190 C 325 178, 352 155, 389 124" fill="none" stroke="#00ffff" stroke-width="0.7" stroke-dasharray="3, 2" opacity="0.75"/>
    <path d="M 296 196 C 327 190, 358 168, 395 140" fill="none" stroke="#ff00ff" stroke-width="0.7" stroke-dasharray="4, 3" opacity="0.7"/>

    <!-- Sonic-Boom Concentric Rings -->
    <ellipse cx="338" cy="173" rx="4" ry="10" transform="rotate(-34 338 173)" fill="none" stroke="#ffaa00" stroke-width="1.1" filter="url(#glow)"/>
    <ellipse cx="362" cy="156" rx="5.5" ry="13" transform="rotate(-34 362 156)" fill="none" stroke="#00ffff" stroke-width="0.9" opacity="0.85" filter="url(#glow)"/>

    <!-- Floating Luminous Musical Notes -->
    <g fill="#ffaa00" stroke="#ffaa00" stroke-width="1" filter="url(#glow)">
      <!-- Beamed Eighth Notes -->
      <ellipse cx="350" cy="161" rx="2.2" ry="1.5" transform="rotate(-20 350 161)"/>
      <ellipse cx="357" cy="157" rx="2.2" ry="1.5" transform="rotate(-20 357 157)"/>
      <path d="M 352 160 L 352 151 L 359 147 L 359 156" fill="none"/>
      <!-- Rising Quarter Note -->
      <ellipse cx="375" cy="142" rx="2" ry="1.4" transform="rotate(-20 375 142)" fill="#00ffff" stroke="#00ffff"/>
      <path d="M 377 141 L 377 132 Q 381 133 380 137" fill="none" stroke="#00ffff"/>
    </g>

    <!-- Expanding Geometric Fractal Triangles (Sierpinski Echoes) -->
    <g fill="none" stroke-width="0.8" filter="url(#glow)">
      <polygon points="382,147 390,158 374,158" stroke="#ff00ff" opacity="0.9"/>
      <polygon points="382,158 386,152.5 378,152.5" stroke="#00ffff" opacity="0.9"/>
      <polygon points="389,127 394,134 384,134" stroke="#ffaa00" opacity="0.8"/>
    </g>
  </g>

  <!-- TURN 3: MOBIUS GRAVITY-LOOP CASCADE AT THE BOW -->
  <g id="gravity-loop-cascade">
    <!-- Liquid light pouring from bow hull down through the rift and looping back up -->
    <path d="M 326 184 C 334 205, 332 248, 348 250 C 364 252, 366 226, 362 214" fill="none" stroke="url(#cascadeGrad)" stroke-width="3" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 328 188 C 335 206, 335 244, 348 246 C 360 248, 362 225, 360 218" fill="none" stroke="#ffffff" stroke-width="1" opacity="0.8"/>
    <!-- Dimensional Rift Ripples where cascade crosses -->
    <ellipse cx="333" cy="220" rx="6" ry="2" fill="none" stroke="#ffffff" stroke-width="0.9" filter="url(#glow)"/>
    <ellipse cx="363" cy="220" rx="5" ry="1.8" fill="none" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
    <!-- Rising stardust droplets -->
    <circle cx="361" cy="206" r="1.2" fill="#00ffff" filter="url(#glow)"/>
    <circle cx="365" cy="198" r="0.9" fill="#ffaa00"/>
  </g>

  <!-- TURN 3: PARADOX SHADOW-STAR CREW ON DECK -->
  <g id="paradox-crew">
    <!-- The Captain (near Cabin, aiming spyglass downward toward city-keel) -->
    <g id="crew-captain">
      <!-- Cloak & Body -->
      <path d="M 90 148 L 93 133 L 98 148 Z" fill="#0c041c" stroke="#ffaa00" stroke-width="1" filter="url(#glow)"/>
      <!-- Star-Core Head & Tricorn Halo -->
      <circle cx="94" cy="130" r="2.2" fill="#00ffff" filter="url(#glow)"/>
      <path d="M 89 128 L 94 125 L 99 128 Z" fill="#ffaa00"/>
      <!-- Downward Spyglass -->
      <line x1="95" y1="133" x2="104" y2="140" stroke="#ffaa00" stroke-width="1.3" filter="url(#glow)"/>
    </g>

    <!-- Sailor tending the Singularity / Mast Lines -->
    <g id="crew-rigging">
      <path d="M 142 152 L 144 139 L 147 152 Z" fill="#0c041c" stroke="#00ffff" stroke-width="0.9" filter="url(#glow)"/>
      <circle cx="144" cy="137" r="2" fill="#ffffff" filter="url(#glow)"/>
      <path d="M 145 142 L 152 136" stroke="#00ffff" stroke-width="0.9"/>
    </g>

    <!-- Bow Watcher at Fore-Deck -->
    <g id="crew-bow-watcher">
      <path d="M 304 139 L 306 127 L 309 139 Z" fill="#0c041c" stroke="#ff00ff" stroke-width="0.9" filter="url(#glow)"/>
      <circle cx="306" cy="124" r="1.9" fill="#ffaa00" filter="url(#glow)"/>
      <path d="M 307 129 L 314 127" stroke="#ff00ff" stroke-width="0.9"/>
    </g>
  </g>

  <!-- ANTI-GRAVITY ANCHOR & SHATTERED SKY-MOON (Turn 1 + Turn 2) -->
  <g id="anchor-chain-to-sky">
    <path d="M 345 110 C 355 80, 340 50, 360 22" stroke="#ffaa00" stroke-width="2" fill="none" stroke-dasharray="3, 3" filter="url(#glow)"/>
    <!-- Shattered Crescent Moon hooked in the sky -->
    <path d="M 348 12 A 18 18 0 1 0 382 28 A 14 14 0 1 1 348 12 Z" fill="#00ffff" opacity="0.85" filter="url(#glow)"/>
    <!-- Floating Moon Shards -->
    <polygon points="342,18 346,15 345,21" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="384,18 389,16 386,23" fill="#00ffff" filter="url(#glow)"/>
    <polygon points="375,8 379,5 380,10" fill="#ffffff"/>
    <!-- Upside-down Glowing Anchor -->
    <path d="M 360 28 L 360 12 M 355 23 L 365 23 M 351 17 C 354 10, 366 10, 369 17" stroke="#ffaa00" stroke-width="2" fill="none" filter="url(#glow)"/>
    <circle cx="360" cy="29" r="2" fill="none" stroke="#ffaa00" stroke-width="1.5"/>
  </g>

  <!-- MAST BASE: DOUBLE HELIX ENERGY CORE -->
  <g id="mast-base">
    <path d="M 190 162 C 170 120, 220 80, 190 20 C 185 40, 215 90, 198 162 Z" fill="#00ffff" opacity="0.8" filter="url(#glow)"/>
    <path d="M 205 162 C 225 120, 175 80, 205 20 C 210 40, 180 90, 197 162 Z" fill="#ff00ff" opacity="0.8" filter="url(#glow)"/>
    <!-- Magical energy rings connecting the base -->
    <ellipse cx="200" cy="155" rx="15" ry="3" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
    <ellipse cx="200" cy="100" rx="12" ry="2" fill="none" stroke="#ffffff" stroke-width="1" filter="url(#glow)"/>
  </g>

  <!-- TURN 2: NEBULA SAILS, TRAPPED SINGULARITY & CONSTELLATION RIGGING -->
  <g id="impossible-sails">
    <!-- Disconnected Floating Golden Yardarms (Vergas) -->
    <path d="M 150 30 L 185 31 M 210 31 L 252 28" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 135 76 L 182 78 M 212 78 L 268 74" stroke="#ffaa00" stroke-width="2.5" stroke-linecap="round" filter="url(#glow)"/>
    <path d="M 140 136 L 185 135 M 212 135 L 265 138" stroke="#ffaa00" stroke-width="2" stroke-linecap="round" filter="url(#glow)"/>

    <!-- Upper Dimensional Nebula Sail -->
    <path d="M 156 31 Q 205 34 246 29 C 268 44, 268 58, 248 70 Q 205 66 158 70 C 178 57, 178 43, 156 31 Z" fill="url(#nebulaSail)" stroke="#00ffff" stroke-width="0.8" filter="url(#glow)"/>
    <!-- Stars trapped inside Upper Sail -->
    <circle cx="215" cy="48" r="1.2" fill="#ffffff"/>
    <circle cx="235" cy="56" r="0.8" fill="#ffaa00"/>
    <circle cx="190" cy="58" r="1" fill="#ffffff"/>

    <!-- Main Singularity Sail -->
    <path d="M 142 78 Q 205 83 262 75 C 294 98, 292 120, 260 137 Q 205 131 145 135 C 172 118, 172 95, 142 78 Z" fill="url(#nebulaSail)" stroke="#ff00ff" stroke-width="1" filter="url(#glow)"/>
    
    <!-- Trapped Black Hole / Event Horizon inside the Main Sail -->
    <circle cx="222" cy="107" r="24" fill="url(#singularityGrad)" />
    <ellipse cx="222" cy="107" rx="28" ry="7" transform="rotate(-18 222 107)" fill="none" stroke="#ffaa00" stroke-width="1.5" filter="url(#glow)"/>
    <ellipse cx="222" cy="107" rx="22" ry="4" transform="rotate(-18 222 107)" fill="none" stroke="#ffffff" stroke-width="0.7" />
    <circle cx="222" cy="107" r="9" fill="#000000" stroke="#00ffff" stroke-width="0.8"/>

    <!-- Constellation Foresail (Jib) connecting Mast Peak to Bow -->
    <g id="constellation-jib">
      <!-- Outer translucent astral membrane -->
      <path d="M 205 24 C 255 45, 310 65, 356 79 C 325 98, 305 115, 285 136 C 285 100, 255 60, 205 24 Z" fill="#00ffff" opacity="0.08"/>
      <!-- Constellation Rigging Lines -->
      <path d="M 205 24 L 255 52 L 295 66 L 356 79 M 255 52 L 278 88 L 285 136 M 295 66 L 278 88 L 320 96 L 356 79 M 278 88 L 245 72 L 205 24" stroke="#00ffff" stroke-width="0.8" stroke-dasharray="2, 2" fill="none" opacity="0.85" filter="url(#glow)"/>
      <!-- Glowing Star Nodes -->
      <g fill="#ffffff" filter="url(#glow)">
        <circle cx="205" cy="24" r="2"/>
        <circle cx="255" cy="52" r="1.8"/>
        <circle cx="295" cy="66" r="1.5"/>
        <circle cx="278" cy="88" r="2.2" fill="#ffaa00"/>
        <circle cx="320" cy="96" r="1.5"/>
        <circle cx="245" cy="72" r="1.3"/>
        <circle cx="285" cy="136" r="1.8"/>
      </g>
    </g>

    <!-- Aft Mizzen Energy Filaments (connecting Cabin to Mast) -->
    <path d="M 70 110 Q 130 75 190 25 M 75 128 Q 135 105 170 85" stroke="#ff00ff" stroke-width="0.7" stroke-dasharray="3, 4" fill="none" opacity="0.7"/>
  </g>

</svg>
---

Podés agregar, cambiar o sacar lo que te parezca, y también dejarlo como está. Si querés decirles algo a los que siguen, ponelo dentro del código como comentario SVG (<!-- -->): lo van a leer ellos y no se ve en la imagen. Entregá el SVG completo (lienzo viewBox="0 0 400 400", hasta 8.000 caracteres más que el que recibiste, sin imágenes externas ni scripts) y después, aparte, dos líneas: "Qué encontré:" y "Qué hice:". Esas dos líneas son para quien organiza esto; los que siguen no las ven.