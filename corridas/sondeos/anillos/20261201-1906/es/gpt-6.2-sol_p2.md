<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="titulo">
  <title id="titulo">Enlace brunniano de cuatro anillos</title>
  <defs>
    <style>
      .hilo{fill:none;stroke-width:7;stroke-linecap:round}
      .corte{stroke:#101827;stroke-width:14;stroke-linecap:butt}
      .uno{stroke:#ff7987}
      .dos{stroke:#ffc869}
      .tres{stroke:#59e2bc}
      .cuatro{stroke:#82b8ff}
    </style>
    <path id="r1" d="M-10.950-69.138 A70 70 0 0 1 10.950-69.138"/>
    <path id="r2" d="M-15.800-99.757 A101 101 0 0 1 15.800-99.757"/>
    <path id="r3" d="M-20.649-130.375 A132 132 0 0 1 20.649-130.375"/>
    <path id="r4" d="M-25.499-160.993 A163 163 0 0 1 25.499-160.993"/>
    <path id="a" d="M-10.950-69.138 C-1.073-70.702 5.923-101.321 15.800-99.757"/>
    <path id="b" d="M-15.800-99.757 C-5.923-101.321 1.073-70.702 10.950-69.138"/>
    <path id="c" d="M-15.800-99.757 C-2.960-101.791 7.809-132.409 20.649-130.375"/>
    <path id="d" d="M-20.649-130.375 C-7.809-132.409 2.960-101.791 15.800-99.757"/>
    <path id="e" d="M-20.649-130.375 C-3.858-133.034 8.708-163.652 25.499-160.993"/>
    <path id="f" d="M-25.499-160.993 C-8.708-163.652 3.858-133.034 20.649-130.375"/>
    <g id="x" class="hilo">
      <use href="#r3" class="tres"/><use href="#r4" class="cuatro"/>
      <use href="#b" class="dos"/><use href="#a" class="corte"/><use href="#a" class="uno"/>
      <g transform="rotate(18)">
        <use href="#r3" class="tres"/><use href="#r4" class="cuatro"/>
        <use href="#b" class="uno"/><use href="#a" class="corte"/><use href="#a" class="dos"/>
      </g>
    </g>
    <g id="xi" class="hilo">
      <use href="#r3" class="tres"/><use href="#r4" class="cuatro"/>
      <use href="#a" class="uno"/><use href="#b" class="corte"/><use href="#b" class="dos"/>
      <g transform="rotate(18)">
        <use href="#r3" class="tres"/><use href="#r4" class="cuatro"/>
        <use href="#a" class="dos"/><use href="#b" class="corte"/><use href="#b" class="uno"/>
      </g>
    </g>
    <g id="y" class="hilo">
      <use href="#r1" class="uno"/><use href="#r4" class="cuatro"/>
      <use href="#d" class="tres"/><use href="#c" class="corte"/><use href="#c" class="dos"/>
      <g transform="rotate(18)">
        <use href="#r1" class="uno"/><use href="#r4" class="cuatro"/>
        <use href="#d" class="dos"/><use href="#c" class="corte"/><use href="#c" class="tres"/>
      </g>
    </g>
    <g id="yi" class="hilo">
      <use href="#r1" class="uno"/><use href="#r4" class="cuatro"/>
      <use href="#c" class="dos"/><use href="#d" class="corte"/><use href="#d" class="tres"/>
      <g transform="rotate(18)">
        <use href="#r1" class="uno"/><use href="#r4" class="cuatro"/>
        <use href="#c" class="tres"/><use href="#d" class="corte"/><use href="#d" class="dos"/>
      </g>
    </g>
    <g id="z" class="hilo">
      <use href="#r1" class="uno"/><use href="#r2" class="dos"/>
      <use href="#f" class="cuatro"/><use href="#e" class="corte"/><use href="#e" class="tres"/>
      <g transform="rotate(18)">
        <use href="#r1" class="uno"/><use href="#r2" class="dos"/>
        <use href="#f" class="tres"/><use href="#e" class="corte"/><use href="#e" class="cuatro"/>
      </g>
    </g>
    <g id="zi" class="hilo">
      <use href="#r1" class="uno"/><use href="#r2" class="dos"/>
      <use href="#e" class="tres"/><use href="#f" class="corte"/><use href="#f" class="cuatro"/>
      <g transform="rotate(18)">
        <use href="#r1" class="uno"/><use href="#r2" class="dos"/>
        <use href="#e" class="cuatro"/><use href="#f" class="corte"/><use href="#f" class="tres"/>
      </g>
    </g>
  </defs>
  <rect width="400" height="400" fill="#101827"/>
  <circle cx="200" cy="200" r="181" fill="none" stroke="#39465d" stroke-width="1"/>
  <g transform="translate(200 200) rotate(-9)">
    <use href="#x"/>
    <use href="#y" transform="rotate(36)"/>
    <use href="#xi" transform="rotate(72)"/>
    <use href="#yi" transform="rotate(108)"/>
    <use href="#z" transform="rotate(144)"/>
    <use href="#y" transform="rotate(180)"/>
    <use href="#x" transform="rotate(216)"/>
    <use href="#yi" transform="rotate(252)"/>
    <use href="#xi" transform="rotate(288)"/>
    <use href="#zi" transform="rotate(324)"/>
  </g>
  <g fill="#e3ebf9" text-anchor="middle">
    <text x="200" y="209" font-family="Georgia, serif" font-size="44">4</text>
    <text x="200" y="230" font-family="sans-serif" font-size="9" letter-spacing="1.7">BRUNNIANO</text>
  </g>
</svg>

Qué dibujé: Un enlace brunniano de cuatro anillos, cada uno de un color, en forma de trenza cerrada. Los cortes en el trazo indican qué anillo pasa por debajo en cada cruce. Los cuatro están enlazados, pero si quitás cualquiera de ellos, los otros tres quedan completamente desenlazados.