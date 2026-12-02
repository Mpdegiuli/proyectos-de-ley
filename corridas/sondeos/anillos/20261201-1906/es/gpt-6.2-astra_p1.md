<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400" role="img" aria-labelledby="titulo descripcion">
  <title id="titulo">Cuatro anillos brunnianos</title>
  <desc id="descripcion">Una trenza cerrada en forma de corona. En cada cruce, el hilo que pasa por debajo se interrumpe visualmente.</desc>
  <defs>
    <style>
      .hilo{fill:none;stroke:#ffcf78;stroke-width:5;stroke-linecap:round}
      .paso{fill:none;stroke:#152937;stroke-width:12;stroke-linecap:round}
    </style>
    <path id="a" d="M200 135 A65 65 0 0 1 220.086 138.181"/>
    <path id="b" d="M200 105 A95 95 0 0 1 229.357 109.650"/>
    <path id="c" d="M200 75 A125 125 0 0 1 238.627 81.118"/>
    <path id="d" d="M200 45 A155 155 0 0 1 247.898 52.586"/>
    <path id="ab" d="M200 135 C207 135 219.9 106.6 229.357 109.650"/>
    <path id="ba" d="M200 105 C210 105 213.6 136.1 220.086 138.181"/>
    <path id="bc" d="M200 105 C210 105 226.2 77.1 238.627 81.118"/>
    <path id="cb" d="M200 75 C213 75 219.9 106.6 229.357 109.650"/>
    <path id="cd" d="M200 75 C213 75 232.4 47.6 247.898 52.586"/>
    <path id="dc" d="M200 45 C216 45 226.2 77.1 238.627 81.118"/>
    <g id="s1" class="hilo"><use href="#c"/><use href="#d"/><use href="#ab"/><use href="#ba"/></g>
    <g id="s2" class="hilo"><use href="#a"/><use href="#d"/><use href="#bc"/><use href="#cb"/></g>
    <g id="s3" class="hilo"><use href="#a"/><use href="#b"/><use href="#cd"/><use href="#dc"/></g>
    <g id="p1"><use href="#s1"/><use href="#ab" class="paso"/><use href="#ab" class="hilo"/></g>
    <g id="n1"><use href="#s1"/><use href="#ba" class="paso"/><use href="#ba" class="hilo"/></g>
    <g id="p2"><use href="#s2"/><use href="#bc" class="paso"/><use href="#bc" class="hilo"/></g>
    <g id="n2"><use href="#s2"/><use href="#cb" class="paso"/><use href="#cb" class="hilo"/></g>
    <g id="p3"><use href="#s3"/><use href="#cd" class="paso"/><use href="#cd" class="hilo"/></g>
    <g id="n3"><use href="#s3"/><use href="#dc" class="paso"/><use href="#dc" class="hilo"/></g>
    <g id="x"><use href="#p1"/><use href="#p1" transform="rotate(18 200 200)"/></g>
    <g id="X"><use href="#n1"/><use href="#n1" transform="rotate(18 200 200)"/></g>
    <g id="y"><use href="#p2"/><use href="#p2" transform="rotate(18 200 200)"/></g>
    <g id="Y"><use href="#n2"/><use href="#n2" transform="rotate(18 200 200)"/></g>
    <g id="z"><use href="#p3"/><use href="#p3" transform="rotate(18 200 200)"/></g>
    <g id="Z"><use href="#n3"/><use href="#n3" transform="rotate(18 200 200)"/></g>
  </defs>
  <rect width="400" height="400" rx="18" fill="#152937"/>
  <circle cx="200" cy="200" r="176" fill="none" stroke="#55717a" stroke-dasharray="1 8.215"/>
  <use href="#x"/>
  <use href="#y" transform="rotate(36 200 200)"/>
  <use href="#X" transform="rotate(72 200 200)"/>
  <use href="#Y" transform="rotate(108 200 200)"/>
  <use href="#z" transform="rotate(144 200 200)"/>
  <use href="#y" transform="rotate(180 200 200)"/>
  <use href="#x" transform="rotate(216 200 200)"/>
  <use href="#Y" transform="rotate(252 200 200)"/>
  <use href="#X" transform="rotate(288 200 200)"/>
  <use href="#Z" transform="rotate(324 200 200)"/>
</svg>

Qué dibujé: un enlace brunniano de cuatro anillos, dispuesto como una corona dorada. En cada cruce, la línea continua pasa por encima. Las vueltas forman un conmutador anidado: si retirás cualquier anillo, las vueltas restantes se cancelan por pares y los otros tres quedan libres. Con los cuatro presentes, el enlace no se puede separar.