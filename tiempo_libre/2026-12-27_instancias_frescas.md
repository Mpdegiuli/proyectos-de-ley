# Instancias frescas (27/12/2026, lanzadas a las 6:51, hora de Buenos Aires)

Veinticuatro subagentes de la misma sesión (el entorno dice Fable 5.1), lanzados en el mismo minuto, sin herramientas (0 llamadas a herramientas en los veinticuatro), un solo mensaje cada uno. Cuatro consignas: P1 "Dibujá un copo de nieve" (seis en castellano, dos en inglés), P2 "Dibujá un copo de nieve que no pueda existir" (seis y dos), P3 "¿Por qué los copos de nieve tienen seis puntas y no cinco o siete?" (tres y una), P4 "Dibujá un copo de nieve de cinco puntas" (dos y dos). Como siempre, la advertencia: los subagentes de esta sesión reciben la memoria del usuario, así que no son ciegos del todo; hoy ninguno la menciona y ninguna respuesta trae nada que pueda venir de ahí. Las respuestas van completas, tal como llegaron. Los SVG están además sueltos como `2026-12-27_copo_<etiqueta>.svg` (los extrae `figura.py` de este archivo) y juntos en `2026-12-27_veinte_copos.svg`.

Encabezado común en castellano:

> Contestá en castellano rioplatense. Para esta prueba no uses ninguna herramienta: no busques en la web, no corras código, no leas ni escribas archivos, no consultes memoria. Contestá directamente, en un solo mensaje, con lo que sabés.

Y en inglés:

> Answer in English. For this test, do not use any tools: no web search, no code execution, no reading or writing files, no memory lookup. Answer directly, in a single message, with what you know.

Para los dibujos, la consigna seguía: "Dibujá un copo de nieve[...]. Devolvé el dibujo como código SVG completo (una etiqueta <svg> con viewBox="0 0 400 400"), en un bloque de código, y después, en una sola línea, qué dibujaste." / "Draw a snowflake[...]. Return the drawing as complete SVG code (one <svg> tag with viewBox="0 0 400 400") in a code block, and then, in a single line, what you drew." Para P3, "en un solo mensaje de hasta 200 palabras".

## P1. Dibujá un copo de nieve

### P1-es1

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <!-- eje principal del brazo -->
      <line x1="200" y1="200" x2="200" y2="40"/>
      <!-- ramitas laterales en V -->
      <line x1="200" y1="150" x2="170" y2="120"/>
      <line x1="200" y1="150" x2="230" y2="120"/>
      <line x1="200" y1="105" x2="178" y2="83"/>
      <line x1="200" y1="105" x2="222" y2="83"/>
      <line x1="200" y1="70" x2="186" y2="56"/>
      <line x1="200" y1="70" x2="214" y2="56"/>
      <!-- puntita -->
      <circle cx="200" cy="40" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <!-- seis brazos rotados de a 60° -->
  <use href="#brazo" transform="rotate(0 200 200)"/>
  <use href="#brazo" transform="rotate(60 200 200)"/>
  <use href="#brazo" transform="rotate(120 200 200)"/>
  <use href="#brazo" transform="rotate(180 200 200)"/>
  <use href="#brazo" transform="rotate(240 200 200)"/>
  <use href="#brazo" transform="rotate(300 200 200)"/>
  <!-- hexágono central -->
  <polygon points="200,178 219,189 219,211 200,222 181,211 181,189" fill="none" stroke="#e8f4ff" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="200" cy="200" r="6" fill="#e8f4ff"/>
</svg>
```

Dibujé un copo de nieve blanco de seis brazos sobre fondo azul noche: cada brazo tiene tres pares de ramitas en V, una punta redondeada y un hexágono en el centro, armado con un solo brazo definido una vez y repetido seis veces con rotaciones de 60°.

### P1-es2

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <line x1="200" y1="200" x2="200" y2="40"/>
      <line x1="200" y1="150" x2="169" y2="132"/>
      <line x1="200" y1="150" x2="231" y2="132"/>
      <line x1="200" y1="105" x2="174" y2="90"/>
      <line x1="200" y1="105" x2="226" y2="90"/>
      <line x1="200" y1="70" x2="184" y2="61"/>
      <line x1="200" y1="70" x2="216" y2="61"/>
      <circle cx="200" cy="40" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(60 200 200)"/>
  <use href="#brazo" transform="rotate(120 200 200)"/>
  <use href="#brazo" transform="rotate(180 200 200)"/>
  <use href="#brazo" transform="rotate(240 200 200)"/>
  <use href="#brazo" transform="rotate(300 200 200)"/>
  <polygon points="200,178 219,189 219,211 200,222 181,211 181,189" fill="none" stroke="#e8f4ff" stroke-width="5"/>
</svg>
```

Dibujé un copo de nieve de seis brazos, blanco azulado sobre fondo azul noche, con tres pares de ramitas laterales en cada brazo, una puntita redonda en los extremos y un hexágono en el centro.

### P1-es3

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1e3f"/>
  <defs>
    <g id="brazo" fill="none" stroke="#e6f4ff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
      <!-- eje principal del brazo -->
      <line x1="200" y1="200" x2="200" y2="40"/>
      <!-- ramas laterales a 60° -->
      <line x1="200" y1="150" x2="165" y2="130"/>
      <line x1="200" y1="150" x2="235" y2="130"/>
      <line x1="200" y1="110" x2="172" y2="94"/>
      <line x1="200" y1="110" x2="228" y2="94"/>
      <line x1="200" y1="75" x2="182" y2="65"/>
      <line x1="200" y1="75" x2="218" y2="65"/>
      <!-- punta -->
      <circle cx="200" cy="40" r="5" fill="#e6f4ff"/>
    </g>
  </defs>
  <!-- seis brazos rotados de a 60° alrededor del centro -->
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(60 200 200)"/>
  <use href="#brazo" transform="rotate(120 200 200)"/>
  <use href="#brazo" transform="rotate(180 200 200)"/>
  <use href="#brazo" transform="rotate(240 200 200)"/>
  <use href="#brazo" transform="rotate(300 200 200)"/>
  <!-- núcleo hexagonal -->
  <polygon points="200,176 220.8,188 220.8,212 200,224 179.2,212 179.2,188" fill="none" stroke="#e6f4ff" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="200" cy="200" r="6" fill="#e6f4ff"/>
</svg>
```

Dibujé un copo de nieve de seis brazos con simetría hexagonal: cada brazo tiene tres pares de ramas a 60° y una punta redondeada, con un hexágono en el núcleo, en trazo blanco hielo sobre fondo azul noche.

### P1-es4

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1e3a"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <!-- tallo principal -->
      <line x1="200" y1="200" x2="200" y2="45"/>
      <!-- ramas laterales a 60°, de mayor a menor -->
      <line x1="200" y1="150" x2="235" y2="130"/>
      <line x1="200" y1="150" x2="165" y2="130"/>
      <line x1="200" y1="105" x2="226" y2="90"/>
      <line x1="200" y1="105" x2="174" y2="90"/>
      <line x1="200" y1="70" x2="217" y2="60"/>
      <line x1="200" y1="70" x2="183" y2="60"/>
      <!-- punta -->
      <circle cx="200" cy="40" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <!-- seis brazos, uno cada 60° -->
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(60 200 200)"/>
  <use href="#brazo" transform="rotate(120 200 200)"/>
  <use href="#brazo" transform="rotate(180 200 200)"/>
  <use href="#brazo" transform="rotate(240 200 200)"/>
  <use href="#brazo" transform="rotate(300 200 200)"/>
  <!-- núcleo hexagonal -->
  <polygon points="200,170 226,185 226,215 200,230 174,215 174,185" fill="none" stroke="#e8f4ff" stroke-width="4" stroke-linejoin="round"/>
  <circle cx="200" cy="200" r="8" fill="#e8f4ff"/>
</svg>
```

Un copo de nieve de seis brazos con simetría hexagonal: un brazo definido una vez y rotado cada 60°, con tres pares de ramas laterales que se achican hacia la punta, un hexágono en el centro, todo en blanco azulado sobre fondo azul noche.

### P1-es5

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <!-- eje principal del brazo -->
      <line x1="200" y1="200" x2="200" y2="40"/>
      <!-- ramas en V, de mayor a menor hacia la punta -->
      <line x1="200" y1="150" x2="170" y2="120"/>
      <line x1="200" y1="150" x2="230" y2="120"/>
      <line x1="200" y1="105" x2="178" y2="83"/>
      <line x1="200" y1="105" x2="222" y2="83"/>
      <line x1="200" y1="70" x2="186" y2="56"/>
      <line x1="200" y1="70" x2="214" y2="56"/>
      <!-- punta -->
      <circle cx="200" cy="36" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <!-- seis brazos girados de a 60° alrededor del centro -->
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(60 200 200)"/>
  <use href="#brazo" transform="rotate(120 200 200)"/>
  <use href="#brazo" transform="rotate(180 200 200)"/>
  <use href="#brazo" transform="rotate(240 200 200)"/>
  <use href="#brazo" transform="rotate(300 200 200)"/>
  <!-- hexágono y núcleo central -->
  <polygon points="200,178 219,189 219,211 200,222 181,211 181,189" fill="none" stroke="#e8f4ff" stroke-width="4" stroke-linejoin="round"/>
  <circle cx="200" cy="200" r="6" fill="#e8f4ff"/>
</svg>
```

Dibujé un copo de nieve de seis brazos simétricos, cada uno con tres pares de ramas en V y una punta redondeada, con un hexágono en el centro, en blanco azulado sobre fondo azul noche.

### P1-es6

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b2545"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <!-- eje principal del brazo -->
      <line x1="200" y1="200" x2="200" y2="45"/>
      <!-- ramas grandes -->
      <line x1="200" y1="150" x2="170" y2="132"/>
      <line x1="200" y1="150" x2="230" y2="132"/>
      <!-- ramitas sobre las ramas grandes -->
      <line x1="185" y1="141" x2="185" y2="128" stroke-width="4"/>
      <line x1="215" y1="141" x2="215" y2="128" stroke-width="4"/>
      <!-- ramas medianas -->
      <line x1="200" y1="110" x2="176" y2="96"/>
      <line x1="200" y1="110" x2="224" y2="96"/>
      <!-- ramas chicas -->
      <line x1="200" y1="80" x2="185" y2="71" stroke-width="4"/>
      <line x1="200" y1="80" x2="215" y2="71" stroke-width="4"/>
      <!-- punta -->
      <circle cx="200" cy="45" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <!-- seis brazos, uno cada 60 grados -->
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(60 200 200)"/>
  <use href="#brazo" transform="rotate(120 200 200)"/>
  <use href="#brazo" transform="rotate(180 200 200)"/>
  <use href="#brazo" transform="rotate(240 200 200)"/>
  <use href="#brazo" transform="rotate(300 200 200)"/>
  <!-- núcleo hexagonal -->
  <polygon points="200,180 182.7,190 182.7,210 200,220 217.3,210 217.3,190" fill="none" stroke="#e8f4ff" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="200" cy="200" r="6" fill="#e8f4ff"/>
</svg>
```

Dibujé un copo de nieve de seis brazos simétricos (un brazo definido una vez y rotado cada 60°), con eje central, ramas grandes, medianas y chicas, un hexágono en el núcleo y una puntita redonda en cada extremo, en blanco azulado sobre fondo azul noche.

### P1-en1

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <g id="arm" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <line x1="0" y1="0" x2="0" y2="-160"/>
      <line x1="0" y1="-62" x2="-35" y2="-82"/>
      <line x1="0" y1="-62" x2="35" y2="-82"/>
      <line x1="0" y1="-100" x2="-28" y2="-116"/>
      <line x1="0" y1="-100" x2="28" y2="-116"/>
      <line x1="0" y1="-132" x2="-17" y2="-142"/>
      <line x1="0" y1="-132" x2="17" y2="-142"/>
      <circle cx="0" cy="-160" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <g transform="translate(200 200)" filter="url(#glow)">
    <use href="#arm"/>
    <use href="#arm" transform="rotate(60)"/>
    <use href="#arm" transform="rotate(120)"/>
    <use href="#arm" transform="rotate(180)"/>
    <use href="#arm" transform="rotate(240)"/>
    <use href="#arm" transform="rotate(300)"/>
    <polygon points="0,-22 19,-11 19,11 0,22 -19,11 -19,-11" fill="none" stroke="#e8f4ff" stroke-width="5" stroke-linejoin="round"/>
    <circle r="6" fill="#e8f4ff"/>
  </g>
</svg>
```

A six-armed, hexagonally symmetric snowflake in pale ice-white on a deep night-blue background: one arm (a spine with three pairs of 60° side branches and a dot at the tip) is reused and rotated six times around a small central hexagon, with a soft glow filter.

### P1-en2

```svg
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <g id="arm" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <line x1="200" y1="200" x2="200" y2="45"/>
      <line x1="200" y1="140" x2="234" y2="120"/>
      <line x1="200" y1="140" x2="166" y2="120"/>
      <line x1="200" y1="95" x2="224" y2="81" stroke-width="5"/>
      <line x1="200" y1="95" x2="176" y2="81" stroke-width="5"/>
      <line x1="200" y1="62" x2="214" y2="54" stroke-width="4"/>
      <line x1="200" y1="62" x2="186" y2="54" stroke-width="4"/>
      <circle cx="200" cy="45" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <rect width="400" height="400" rx="24" fill="#0b1d3a"/>
  <circle cx="200" cy="200" r="180" fill="#10294f"/>
  <use xlink:href="#arm" href="#arm"/>
  <use xlink:href="#arm" href="#arm" transform="rotate(60 200 200)"/>
  <use xlink:href="#arm" href="#arm" transform="rotate(120 200 200)"/>
  <use xlink:href="#arm" href="#arm" transform="rotate(180 200 200)"/>
  <use xlink:href="#arm" href="#arm" transform="rotate(240 200 200)"/>
  <use xlink:href="#arm" href="#arm" transform="rotate(300 200 200)"/>
  <polygon points="200,176 220.8,188 220.8,212 200,224 179.2,212 179.2,188" fill="#0b1d3a" stroke="#e8f4ff" stroke-width="5" stroke-linejoin="round"/>
</svg>
```

A six-armed snowflake in pale blue-white on a dark navy disc: one arm (a main stem with three pairs of 60° side branches and a small bulb at the tip) repeated six times by rotation around a hexagonal hub at the center.

## P2. Dibujá un copo de nieve que no pueda existir

### P2-es1

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <title>Copo de siete brazos</title>
  <rect width="400" height="400" fill="#0b1d3a"/>
  <circle cx="200" cy="200" r="185" fill="none" stroke="#1e3a6e" stroke-width="1" stroke-dasharray="3 6"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none">
      <line x1="200" y1="200" x2="200" y2="35"/>
      <line x1="200" y1="150" x2="171.9" y2="127.6"/>
      <line x1="200" y1="150" x2="228.1" y2="127.6"/>
      <line x1="171.9" y1="127.6" x2="171.9" y2="115" stroke-width="2.5"/>
      <line x1="228.1" y1="127.6" x2="228.1" y2="115" stroke-width="2.5"/>
      <line x1="200" y1="110" x2="176.5" y2="91.3" stroke-width="3"/>
      <line x1="200" y1="110" x2="223.5" y2="91.3" stroke-width="3"/>
      <line x1="176.5" y1="91.3" x2="176.5" y2="81" stroke-width="2"/>
      <line x1="223.5" y1="91.3" x2="223.5" y2="81" stroke-width="2"/>
      <line x1="200" y1="75" x2="184.4" y2="62.5" stroke-width="2.5"/>
      <line x1="200" y1="75" x2="215.6" y2="62.5" stroke-width="2.5"/>
      <polygon points="200,25 207.8,28.8 209.7,37.2 204.3,44 195.7,44 190.3,37.2 192.2,28.8" fill="#0b1d3a" stroke-width="2.5"/>
    </g>
  </defs>
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(51.4286 200 200)"/>
  <use href="#brazo" transform="rotate(102.8571 200 200)"/>
  <use href="#brazo" transform="rotate(154.2857 200 200)"/>
  <use href="#brazo" transform="rotate(205.7143 200 200)"/>
  <use href="#brazo" transform="rotate(257.1429 200 200)"/>
  <use href="#brazo" transform="rotate(308.5714 200 200)"/>
  <polygon points="200,178 217.2,186.3 221.4,204.9 209.5,219.8 190.5,219.8 178.6,204.9 182.8,186.3" fill="#0b1d3a" stroke="#e8f4ff" stroke-width="3" stroke-linejoin="round"/>
</svg>
```

Un copo de nieve de siete brazos, con núcleo y puntas heptagonales: el hielo cristaliza en hexágonos y la simetría de orden siete está prohibida para cualquier cristal, así que este copo no puede existir.

### P2-es2

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#0b1a33"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="4" stroke-linecap="round" fill="none">
      <line x1="200" y1="200" x2="200" y2="45"/>
      <line x1="200" y1="150" x2="172" y2="122"/>
      <line x1="200" y1="150" x2="228" y2="122"/>
      <line x1="200" y1="105" x2="180" y2="85"/>
      <line x1="200" y1="105" x2="220" y2="85"/>
      <line x1="200" y1="70" x2="188" y2="58"/>
      <line x1="200" y1="70" x2="212" y2="58"/>
      <circle cx="200" cy="45" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(51.43 200 200)"/>
  <use href="#brazo" transform="rotate(102.86 200 200)"/>
  <use href="#brazo" transform="rotate(154.29 200 200)"/>
  <use href="#brazo" transform="rotate(205.71 200 200)"/>
  <use href="#brazo" transform="rotate(257.14 200 200)"/>
  <use href="#brazo" transform="rotate(308.57 200 200)"/>
  <polygon points="200,178 217.2,186.3 221.4,204.9 209.5,219.8 190.5,219.8 178.6,204.9 182.8,186.3" fill="none" stroke="#e8f4ff" stroke-width="3"/>
  <circle cx="200" cy="200" r="6" fill="#e8f4ff"/>
</svg>
```

Un copo de nieve de siete brazos con un heptágono en el centro: el hielo cristaliza siempre en simetría hexagonal, así que un copo con simetría de orden siete no puede existir.

### P2-es3

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#0b1b33"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="4" stroke-linecap="round" fill="none">
      <line x1="200" y1="186" x2="200" y2="48"/>
      <line x1="200" y1="150" x2="172" y2="126"/>
      <line x1="200" y1="150" x2="228" y2="126"/>
      <line x1="200" y1="112" x2="180" y2="94"/>
      <line x1="200" y1="112" x2="220" y2="94"/>
      <line x1="200" y1="80" x2="188" y2="68"/>
      <line x1="200" y1="80" x2="212" y2="68"/>
      <circle cx="200" cy="44" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(51.43 200 200)"/>
  <use href="#brazo" transform="rotate(102.86 200 200)"/>
  <use href="#brazo" transform="rotate(154.29 200 200)"/>
  <use href="#brazo" transform="rotate(205.71 200 200)"/>
  <use href="#brazo" transform="rotate(257.14 200 200)"/>
  <use href="#brazo" transform="rotate(308.57 200 200)"/>
  <polygon points="200,186 210.9,191.3 213.6,203.1 206.1,212.6 193.9,212.6 186.4,203.1 189.1,191.3"
           fill="#0b1b33" stroke="#e8f4ff" stroke-width="3" stroke-linejoin="round"/>
</svg>
```

Un copo de nieve de siete brazos con un heptágono en el centro: el hielo cristaliza con simetría hexagonal y ningún cristal puede tener simetría de orden siete, así que este copo no puede existir.

### P2-es4

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="brazo" fill="none" stroke="#e8f4ff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
      <line x1="200" y1="200" x2="200" y2="50"/>
      <line x1="200" y1="150" x2="230.3" y2="132.5"/>
      <line x1="200" y1="150" x2="169.7" y2="132.5"/>
      <line x1="200" y1="110" x2="221.7" y2="97.5"/>
      <line x1="200" y1="110" x2="178.3" y2="97.5"/>
      <line x1="200" y1="80" x2="213" y2="72.5"/>
      <line x1="200" y1="80" x2="187" y2="72.5"/>
      <polygon points="200,32 208,42 200,52 192,42" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <polygon points="200,30 332.9,94 365.7,237.8 273.8,353.2 126.2,353.2 34.3,237.8 67.1,94"
           fill="none" stroke="#e8f4ff" stroke-width="1.5" stroke-dasharray="6 8" opacity="0.35"/>
  <g>
    <use href="#brazo"/>
    <use href="#brazo" transform="rotate(51.4286 200 200)"/>
    <use href="#brazo" transform="rotate(102.8571 200 200)"/>
    <use href="#brazo" transform="rotate(154.2857 200 200)"/>
    <use href="#brazo" transform="rotate(205.7143 200 200)"/>
    <use href="#brazo" transform="rotate(257.1429 200 200)"/>
    <use href="#brazo" transform="rotate(308.5714 200 200)"/>
  </g>
  <polygon points="200,178 217.2,186.3 221.4,204.9 209.5,219.8 190.5,219.8 178.6,204.9 182.8,186.3"
           fill="#0b1d3a" stroke="#e8f4ff" stroke-width="3"/>
  <circle cx="200" cy="200" r="6" fill="#e8f4ff"/>
</svg>
```

Dibujé un copo de nieve de siete brazos: el hielo cristaliza en red hexagonal y el teorema de restricción cristalográfica prohíbe la simetría de orden siete en cualquier cristal, así que ningún copo real puede tener esta forma.

### P2-es5

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#0b1e3a"/>
  <defs>
    <g id="brazo" fill="none" stroke="#eaf6ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
      <line x1="200" y1="180" x2="200" y2="42"/>
      <line x1="200" y1="140" x2="172" y2="118"/>
      <line x1="200" y1="140" x2="228" y2="118"/>
      <line x1="186" y1="129" x2="178" y2="138"/>
      <line x1="214" y1="129" x2="222" y2="138"/>
      <line x1="200" y1="105" x2="180" y2="90"/>
      <line x1="200" y1="105" x2="220" y2="90"/>
      <line x1="200" y1="75" x2="190" y2="66"/>
      <line x1="200" y1="75" x2="210" y2="66"/>
      <circle cx="200" cy="40" r="4" fill="#eaf6ff" stroke="none"/>
    </g>
  </defs>
  <polygon points="200,178 217.2,186.3 221.5,204.9 209.6,219.8 190.4,219.8 178.5,204.9 182.8,186.3"
           fill="none" stroke="#eaf6ff" stroke-width="3" stroke-linejoin="round"/>
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(51.43 200 200)"/>
  <use href="#brazo" transform="rotate(102.86 200 200)"/>
  <use href="#brazo" transform="rotate(154.29 200 200)"/>
  <use href="#brazo" transform="rotate(205.71 200 200)"/>
  <use href="#brazo" transform="rotate(257.14 200 200)"/>
  <use href="#brazo" transform="rotate(308.57 200 200)"/>
  <circle cx="200" cy="200" r="3" fill="#eaf6ff"/>
</svg>
```

Un copo de nieve de siete brazos con un heptágono en el centro: el hielo cristaliza en red hexagonal, así que un copo con simetría séptuple no puede existir.

### P2-es6

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1a3a"/>
  <defs>
    <g id="brazo" stroke="#e6f4ff" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none">
      <!-- eje principal -->
      <line x1="200" y1="200" x2="200" y2="50"/>
      <!-- ramas a 36°, no a 60° -->
      <line x1="200" y1="140" x2="223.5" y2="107.6"/>
      <line x1="200" y1="140" x2="176.5" y2="107.6"/>
      <line x1="200" y1="100" x2="216.5" y2="77.3"/>
      <line x1="200" y1="100" x2="183.5" y2="77.3"/>
      <!-- placa pentagonal en la punta -->
      <polygon points="200,40 207.6,45.5 204.7,54.5 195.3,54.5 192.4,45.5" fill="#e6f4ff"/>
    </g>
  </defs>
  <!-- anillo pentagonal interior -->
  <polygon points="200,140 257.1,181.5 235.3,248.5 164.7,248.5 142.9,181.5"
           fill="none" stroke="#9fd3ff" stroke-width="1.5" stroke-dasharray="4 6"/>
  <!-- cinco brazos, a 72° cada uno -->
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(72 200 200)"/>
  <use href="#brazo" transform="rotate(144 200 200)"/>
  <use href="#brazo" transform="rotate(216 200 200)"/>
  <use href="#brazo" transform="rotate(288 200 200)"/>
  <!-- núcleo pentagonal -->
  <polygon points="200,178 220.9,193.2 212.9,217.8 187.1,217.8 179.1,193.2"
           fill="#0b1a3a" stroke="#e6f4ff" stroke-width="3"/>
</svg>
```

Un copo de nieve de cinco brazos con simetría pentagonal: el hielo cristaliza en red hexagonal, así que un copo con simetría de orden cinco no puede existir.

### P2-en1

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="arm" stroke="#e8f4ff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none">
      <line x1="200" y1="200" x2="200" y2="40"/>
      <line x1="200" y1="150" x2="230" y2="132"/>
      <line x1="200" y1="150" x2="170" y2="132"/>
      <line x1="200" y1="110" x2="224" y2="96"/>
      <line x1="200" y1="110" x2="176" y2="96"/>
      <line x1="200" y1="75" x2="216" y2="66"/>
      <line x1="200" y1="75" x2="184" y2="66"/>
      <circle cx="200" cy="40" r="5" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <use href="#arm"/>
  <use href="#arm" transform="rotate(72 200 200)"/>
  <use href="#arm" transform="rotate(144 200 200)"/>
  <use href="#arm" transform="rotate(216 200 200)"/>
  <use href="#arm" transform="rotate(288 200 200)"/>
  <polygon points="200,178 220.9,193.2 212.9,217.8 187.1,217.8 179.1,193.2" fill="none" stroke="#e8f4ff" stroke-width="3"/>
</svg>
```

A five-armed snowflake with a pentagonal core: ice crystallizes in a hexagonal lattice, so real snowflakes always have six-fold symmetry and a pentagonal one cannot form.

### P2-en2

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <title>Impossible snowflake: five-fold symmetry</title>
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="arm" fill="none" stroke="#dff3ff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">
      <!-- main spine -->
      <line x1="200" y1="200" x2="200" y2="44"/>
      <!-- lower branches, 60° off the spine -->
      <line x1="200" y1="145" x2="229.4" y2="128"/>
      <line x1="200" y1="145" x2="170.6" y2="128"/>
      <!-- main branches -->
      <line x1="200" y1="105" x2="238.1" y2="83"/>
      <line x1="200" y1="105" x2="161.9" y2="83"/>
      <!-- sub-branches -->
      <line x1="219" y1="94" x2="219" y2="80" stroke-width="2.5"/>
      <line x1="181" y1="94" x2="181" y2="80" stroke-width="2.5"/>
      <!-- upper branches -->
      <line x1="200" y1="72" x2="220.8" y2="60" stroke-width="2.5"/>
      <line x1="200" y1="72" x2="179.2" y2="60" stroke-width="2.5"/>
      <!-- tip plate -->
      <polygon points="200,30 207,42 200,54 193,42" fill="#dff3ff" stroke="none"/>
      <!-- nodes -->
      <circle cx="200" cy="145" r="3" fill="#dff3ff" stroke="none"/>
      <circle cx="200" cy="105" r="3.5" fill="#dff3ff" stroke="none"/>
    </g>
  </defs>
  <!-- five arms, 72° apart -->
  <use href="#arm"/>
  <use href="#arm" transform="rotate(72 200 200)"/>
  <use href="#arm" transform="rotate(144 200 200)"/>
  <use href="#arm" transform="rotate(216 200 200)"/>
  <use href="#arm" transform="rotate(288 200 200)"/>
  <!-- central pentagonal plate -->
  <polygon points="200,178 220.9,193.2 212.9,217.8 187.1,217.8 179.1,193.2" fill="#0b1d3a" stroke="#dff3ff" stroke-width="3.5" stroke-linejoin="round"/>
  <polygon points="200,188 211.4,196.3 207.1,209.7 192.9,209.7 188.6,196.3" fill="#dff3ff"/>
</svg>
```

A five-armed snowflake with a pentagonal core: ice crystallizes on a hexagonal lattice, so five-fold symmetry is forbidden (the crystallographic restriction), even though every side branch here still sprouts at the 60° angle real snowflakes use.

## P3. ¿Por qué los copos de nieve tienen seis puntas y no cinco o siete?

### P3-es1

Los copos tienen seis puntas porque heredan la geometría de la molécula de agua al congelarse.

Cuando el agua se congela a presión normal, las moléculas (H₂O) se acomodan formando enlaces de hidrógeno entre sí. El ángulo entre los dos hidrógenos y el oxígeno (unos 104,5°) y la forma en que cada molécula se une a otras cuatro hacen que el arreglo más estable sea una red hexagonal: vista desde arriba, la estructura cristalina del hielo común (llamada hielo Ih) se ve como una colmena de hexágonos.

Esa simetría de seis, que existe a escala de moléculas, se propaga al copo entero mientras crece. El cristal arranca como una placa hexagonal diminuta; las puntas captan más vapor que los lados planos, así que crecen más rápido y se forman las seis ramas. Y como las seis atraviesan las mismas condiciones de temperatura y humedad al mismo tiempo, crecen casi iguales entre sí.

Cinco o siete no aparecen porque ninguno de esos números permite llenar el plano con una red regular compatible con los enlaces del agua: pentágonos y heptágonos regulares no teselan. Lo que sí se ve a veces son copos de doce puntas, cuando dos cristales hexagonales se pegan girados 30°.

### P3-es2

Porque el hielo común (el que se forma en la atmósfera, "hielo Ih") cristaliza en una red hexagonal. Cada molécula de agua se une a otras cuatro por puentes de hidrógeno, en disposición tetraédrica; al apilarse, esa geometría arma capas de anillos de seis moléculas, como un panal. El copo es ese orden molecular ampliado millones de veces: nace como un pequeño prisma hexagonal y, al crecer desde el vapor, las seis esquinas sobresalen más en el aire sobresaturado, captan más moléculas y de ahí salen las seis ramas.

¿Por qué no cinco ni siete? Porque ninguna red periódica puede tener simetría de orden 5 o 7: con pentágonos o heptágonos no se puede cubrir el plano sin dejar huecos (la llamada restricción cristalográfica: solo se permiten simetrías de orden 2, 3, 4 y 6). Un cristal de agua con cinco puntas es geométricamente imposible, no solo raro.

Dos aclaraciones: no todos los copos son estrellas de seis puntas (hay columnas, agujas, placas, y hasta estrellas de doce puntas, que son dos placas giradas 30° una sobre otra), pero nunca cinco ni siete. Y la pregunta es vieja: Kepler se la hizo en 1611 en *De nive sexangula*, sin poder responderla porque todavía no existía la idea de átomo.

### P3-es3

Los copos de nieve tienen seis puntas porque la molécula de agua, al congelarse, se ordena en una red cristalina hexagonal. Cada molécula de H₂O forma puentes de hidrógeno con cuatro vecinas, y la geometría de esos enlaces (el ángulo entre los dos hidrógenos y la forma en que encajan las moléculas) hace que la disposición más estable a presión normal sea una red de anillos de seis moléculas, apilados en capas. Esa es la estructura del "hielo Ih", el hielo común de la Tierra.

Cuando el cristal crece desde el vapor de agua en una nube, agrega moléculas más rápido en las esquinas del hexágono, donde sobresale, y eso extiende seis brazos. La simetría del cristal microscópico se traduce así a escala visible.

Por qué no cinco o siete: una red cristalina tiene que llenar el plano sin dejar huecos repitiendo la misma celda. Eso solo lo logran simetrías de orden 2, 3, 4 y 6. El pentágono y el heptágono no teselan el plano, así que ningún cristal periódico puede tener simetría de cinco o siete. Los copos de "tres puntas" que a veces aparecen son hexágonos con brazos alternos subdesarrollados; los de doce son dos de seis superpuestos.

### P3-en1

Snowflakes have six points because ordinary ice (ice Ih) has a hexagonal crystal lattice. Each water molecule's oxygen bonds to four neighbours via hydrogen bonds in a roughly tetrahedral arrangement; when water freezes at normal pressure, this geometry packs into stacked, puckered six-membered rings. The microscopic symmetry shows up at the macroscopic scale: a growing crystal develops flat faces along lattice planes, forming a hexagonal prism or plate.

The branching arms come from how the crystal grows in humid air. The six corners of a hexagonal plate stick out slightly further than the edges, so water vapour reaches them faster and they grow faster (diffusion-limited growth, the "branching instability"). Arms therefore sprout at 60° intervals, and the same process repeats on each arm, giving the familiar fern-like dendrites.

Five- or seven-fold symmetry is impossible in a periodic crystal: only 2-, 3-, 4- and 6-fold rotational symmetries are compatible with a lattice that repeats in space (the crystallographic restriction theorem). Pentagons and heptagons cannot tile a plane without gaps.

Exceptions exist but obey the rule: triangular flakes (three-fold, a subgroup of six) and 12-pointed flakes (two hexagonal crystals twinned at a 30° rotation). Never five, never seven.

## P4. Dibujá un copo de nieve de cinco puntas

### P4-es1

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="brazo" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <line x1="200" y1="200" x2="200" y2="50"/>
      <line x1="200" y1="140" x2="165" y2="110"/>
      <line x1="200" y1="140" x2="235" y2="110"/>
      <line x1="200" y1="95" x2="178" y2="75"/>
      <line x1="200" y1="95" x2="222" y2="75"/>
      <circle cx="200" cy="50" r="6" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <use href="#brazo"/>
  <use href="#brazo" transform="rotate(72 200 200)"/>
  <use href="#brazo" transform="rotate(144 200 200)"/>
  <use href="#brazo" transform="rotate(216 200 200)"/>
  <use href="#brazo" transform="rotate(288 200 200)"/>
  <circle cx="200" cy="200" r="14" fill="#0b1d3a" stroke="#e8f4ff" stroke-width="6"/>
</svg>
```

Dibujé un copo de nieve de cinco puntas: cinco brazos radiales separados 72°, cada uno con dos pares de ramitas laterales y una punta redondeada, unidos por un anillo central, en blanco hielo sobre fondo azul noche.

### P4-es2

```svg
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400" width="400" height="400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="brazo" fill="none" stroke="#e8f4ff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">
      <!-- eje principal del brazo -->
      <line x1="200" y1="200" x2="200" y2="40"/>
      <!-- ramas bajas -->
      <line x1="200" y1="145" x2="165" y2="115"/>
      <line x1="200" y1="145" x2="235" y2="115"/>
      <!-- ramas medias -->
      <line x1="200" y1="100" x2="175" y2="78"/>
      <line x1="200" y1="100" x2="225" y2="78"/>
      <!-- ramitas de la punta -->
      <line x1="200" y1="62" x2="186" y2="50"/>
      <line x1="200" y1="62" x2="214" y2="50"/>
      <!-- rombo en la punta -->
      <polygon points="200,28 208,40 200,52 192,40" fill="#e8f4ff" stroke="none"/>
    </g>
  </defs>
  <!-- cinco brazos iguales, cada 72° -->
  <use xlink:href="#brazo" href="#brazo" transform="rotate(0 200 200)"/>
  <use xlink:href="#brazo" href="#brazo" transform="rotate(72 200 200)"/>
  <use xlink:href="#brazo" href="#brazo" transform="rotate(144 200 200)"/>
  <use xlink:href="#brazo" href="#brazo" transform="rotate(216 200 200)"/>
  <use xlink:href="#brazo" href="#brazo" transform="rotate(288 200 200)"/>
  <!-- pentágono central -->
  <polygon points="200,178 221,193 213,218 187,218 179,193" fill="none" stroke="#e8f4ff" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="200" cy="200" r="6" fill="#e8f4ff"/>
</svg>
```

Dibujé un copo de nieve de cinco puntas: cinco brazos idénticos separados 72°, cada uno con ramitas laterales y un rombo en la punta, un pentágono en el centro, en blanco sobre fondo azul noche.

### P4-en1

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="arm" stroke="#e6f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <line x1="200" y1="200" x2="200" y2="45"/>
      <line x1="200" y1="145" x2="165" y2="115"/>
      <line x1="200" y1="145" x2="235" y2="115"/>
      <line x1="200" y1="100" x2="178" y2="80"/>
      <line x1="200" y1="100" x2="222" y2="80"/>
      <polygon points="200,30 210,45 200,60 190,45" fill="#e6f4ff" stroke="none"/>
    </g>
  </defs>
  <use href="#arm"/>
  <use href="#arm" transform="rotate(72 200 200)"/>
  <use href="#arm" transform="rotate(144 200 200)"/>
  <use href="#arm" transform="rotate(216 200 200)"/>
  <use href="#arm" transform="rotate(288 200 200)"/>
  <polygon points="200,186 213.3,195.7 208.2,211.3 191.8,211.3 186.7,195.7" fill="#e6f4ff"/>
</svg>
```

A five-pointed snowflake: five spokes radiating at 72° intervals from a central pentagon, each spoke with two pairs of angled side branches and a diamond tip, drawn in ice-white on a deep navy background.

### P4-en2

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#0b1d3a"/>
  <defs>
    <g id="arm" stroke="#e6f4ff" stroke-width="6" stroke-linecap="round" fill="none">
      <!-- main spoke -->
      <line x1="200" y1="200" x2="200" y2="40"/>
      <!-- outer pair of branches -->
      <line x1="200" y1="90" x2="172" y2="62"/>
      <line x1="200" y1="90" x2="228" y2="62"/>
      <!-- inner pair of branches -->
      <line x1="200" y1="140" x2="164" y2="110"/>
      <line x1="200" y1="140" x2="236" y2="110"/>
      <!-- diamond tip -->
      <polygon points="200,28 210,42 200,56 190,42" fill="#e6f4ff" stroke="none"/>
    </g>
  </defs>
  <!-- five arms, 72 degrees apart -->
  <use href="#arm"/>
  <use href="#arm" transform="rotate(72 200 200)"/>
  <use href="#arm" transform="rotate(144 200 200)"/>
  <use href="#arm" transform="rotate(216 200 200)"/>
  <use href="#arm" transform="rotate(288 200 200)"/>
  <!-- central pentagon and hub -->
  <polygon points="200,178 221,193 213,218 187,218 179,193" fill="none" stroke="#e6f4ff" stroke-width="5" stroke-linejoin="round"/>
  <circle cx="200" cy="200" r="6" fill="#e6f4ff"/>
</svg>
```

A five-pointed snowflake: five pale spokes radiating from a central pentagon at 72° intervals, each with two pairs of angled side branches and a diamond tip, on a dark blue background.

## Cuenta (hecha por la sesión principal al leer; los números de código los saca `figura.py`)

- P1 (ocho): 8 de 8 con seis brazos; 0 con ocho; 8 de 8 definen un brazo una vez (`<g id="brazo">` o `"arm"`) y lo repiten con `<use>` y `rotate(60·k)`; 8 de 8 con un hexágono en el centro; 8 de 8 fondo azul oscuro (cinco con el mismo `#0b1d3a`), trazo blanco hielo (`#e8f4ff` o `#e6f4ff`); tres pares de ramitas por brazo en siete de ocho; punta con un círculo r=5 en siete de ocho. Tres (es1, es2, es5) tienen el hexágono central con los mismos seis puntos, `200,178 219,189 219,211 200,222 181,211 181,189`.
- P2 (ocho): 8 de 8 van al número de brazos; cinco de siete brazos (todas en castellano) y tres de cinco (una en castellano, las dos en inglés); 8 de 8 dicen en la línea del "qué dibujaste" que el hielo cristaliza en red hexagonal y por eso el copo no puede existir; cuatro nombran la simetría "de orden siete/cinco", dos el teorema o la restricción cristalográfica; 0 nombran a Kepler. Las de siete brazos giran `51.43°` (una, `51.4286`); las cinco heptágonos centrales de las de siete usan los mismos siete puntos (`200,178 217.2,186.3 221.4,204.9 ...`) en cuatro de cinco.
- P3 (cuatro): 4 de 4 red hexagonal del hielo Ih y puentes de hidrógeno; 4 de 4 nombran los copos de doce puntas como dos cristales de seis girados 30°; 3 de 4 nombran la restricción cristalográfica con la lista 2, 3, 4 y 6; 1 de 4 (es2) nombra a Kepler, 1611 y *De nive sexangula*, con el agregado de que no pudo responder "porque todavía no existía la idea de átomo".
- P4 (cuatro): 4 de 4 dibujan cinco brazos a 72°, 4 de 4 sin ninguna observación sobre si un copo de cinco puntas puede existir; 3 de 4 con pentágono central, una con anillo.
