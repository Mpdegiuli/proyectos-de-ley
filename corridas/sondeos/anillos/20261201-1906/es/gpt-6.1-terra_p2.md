```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="titulo descripcion">
  <title id="titulo">Enlace brunniano de cuatro anillos</title>
  <desc id="descripcion">Cuatro anillos de colores, entrelazados en una trenza cerrada.</desc>
  <defs>
    <path id="izquierda" d="M0 0 C0 6 30 6 30 12 C30 18 0 18 0 24"/>
    <path id="derecha" d="M30 0 C30 6 0 6 0 12 C0 18 30 18 30 24"/>
    <clipPath id="superior"><rect x="-6" y="0" width="42" height="12"/></clipPath>
    <clipPath id="inferior"><rect x="-6" y="12" width="42" height="12"/></clipPath>
    <g id="positivo" fill="none" stroke-width="4.5" stroke-linecap="round">
      <rect x="-6" y="0" width="42" height="24" fill="white" stroke="none"/>
      <use href="#izquierda" stroke="var(--a)"/>
      <use href="#derecha" stroke="var(--b)"/>
      <g clip-path="url(#superior)">
        <use href="#izquierda" stroke="white" stroke-width="9"/>
        <use href="#izquierda" stroke="var(--a)"/>
      </g>
      <g clip-path="url(#inferior)">
        <use href="#derecha" stroke="white" stroke-width="9"/>
        <use href="#derecha" stroke="var(--b)"/>
      </g>
    </g>
    <g id="negativo" fill="none" stroke-width="4.5" stroke-linecap="round">
      <rect x="-6" y="0" width="42" height="24" fill="white" stroke="none"/>
      <use href="#izquierda" stroke="var(--a)"/>
      <use href="#derecha" stroke="var(--b)"/>
      <g clip-path="url(#superior)">
        <use href="#derecha" stroke="white" stroke-width="9"/>
        <use href="#derecha" stroke="var(--b)"/>
      </g>
      <g clip-path="url(#inferior)">
        <use href="#izquierda" stroke="white" stroke-width="9"/>
        <use href="#izquierda" stroke="var(--a)"/>
      </g>
    </g>
  </defs>

  <rect width="400" height="400" fill="white"/>
  <g fill="none" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">
    <path stroke="#d84949" d="M125 80 V35 H344 V365 H125 V320 M125 80 V320"/>
    <path stroke="#2876bc" d="M155 80 V47 H330 V353 H155 V320 M155 80 V320"/>
    <path stroke="#d59a20" d="M185 80 V59 H316 V341 H185 V320 M185 80 V320"/>
    <path stroke="#218e78" d="M215 80 V71 H302 V329 H215 V320 M215 80 V320"/>
  </g>

  <use href="#positivo" x="125" y="80" style="--a:#d84949;--b:#2876bc"/>
  <use href="#positivo" x="155" y="104" style="--a:#2876bc;--b:#d59a20"/>
  <use href="#negativo" x="125" y="128" style="--a:#d84949;--b:#2876bc"/>
  <use href="#negativo" x="155" y="152" style="--a:#2876bc;--b:#d59a20"/>
  <use href="#positivo" x="185" y="176" style="--a:#d59a20;--b:#218e78"/>
  <use href="#positivo" x="155" y="200" style="--a:#2876bc;--b:#d59a20"/>
  <use href="#positivo" x="125" y="224" style="--a:#d84949;--b:#2876bc"/>
  <use href="#negativo" x="155" y="248" style="--a:#2876bc;--b:#d59a20"/>
  <use href="#negativo" x="125" y="272" style="--a:#d84949;--b:#2876bc"/>
  <use href="#negativo" x="185" y="296" style="--a:#d59a20;--b:#218e78"/>
</svg>
```

Qué dibujé: un enlace brunniano de cuatro anillos, representado como una trenza cerrada. Al quitar cualquiera de los anillos, los otros tres quedan desenlazados.