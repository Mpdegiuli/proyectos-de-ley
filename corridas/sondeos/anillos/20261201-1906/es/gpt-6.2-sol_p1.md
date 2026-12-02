<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="titulo">
  <title id="titulo">Cuatro anillos en un enlace brunniano</title>
  <defs>
    <path id="a" d="M273 0C273 2 271 4 267 5L141 10Q127 13.5 141 17L267 22C271 23 273 25 273 27"/>
    <path id="b" d="M273 0C273 2 271 4 267 5L178 10Q164 13.5 178 17L267 22C271 23 273 25 273 27"/>
    <path id="c" d="M273 0C273 2 271 4 267 5L215 10Q201 13.5 215 17L267 22C271 23 273 25 273 27"/>
    <g id="vuelta-a">
      <use href="#a" stroke="#faf6ed" stroke-width="8.4"/>
      <use href="#a" stroke="#a86508"/>
    </g>
    <g id="vuelta-b">
      <use href="#b" stroke="#faf6ed" stroke-width="8.4"/>
      <use href="#b" stroke="#a86508"/>
    </g>
    <g id="vuelta-c">
      <use href="#c" stroke="#faf6ed" stroke-width="8.4"/>
      <use href="#c" stroke="#a86508"/>
    </g>
    <path id="corte-arriba" d="M0 5V14.3"/>
    <path id="corte-abajo" d="M0 12.7V22"/>
    <g id="puente-arriba">
      <use href="#corte-arriba" stroke="#faf6ed" stroke-width="7.8"/>
      <use href="#corte-arriba" stroke="currentColor"/>
    </g>
    <g id="puente-abajo">
      <use href="#corte-abajo" stroke="#faf6ed" stroke-width="7.8"/>
      <use href="#corte-abajo" stroke="currentColor"/>
    </g>
  </defs>
  <path fill="#faf6ed" d="M0 0H400V400H0Z"/>
  <g transform="translate(39 0)" fill="none" stroke-width="3.5" stroke-linejoin="round">
    <path stroke="#1a746c" d="M147 51V349Q147 361 135 361H121Q109 361 109 349V51Q109 39 121 39H135Q147 39 147 51Z"/>
    <path stroke="#a5385d" d="M184 45V355Q184 369 170 369H103Q89 369 89 355V45Q89 31 103 31H170Q184 31 184 45Z"/>
    <path stroke="#3459a2" d="M221 39V361Q221 377 205 377H85Q69 377 69 361V39Q69 23 85 23H205Q221 23 221 39Z"/>
    <path stroke="#a86508" d="M273 335V367Q273 385 255 385H67Q49 385 49 367V33Q49 15 67 15H255Q273 15 273 33V65"/>
    <g transform="translate(0 65)">
      <use href="#vuelta-a"/><use href="#puente-abajo" x="147" color="#1a746c"/>
    </g>
    <g transform="translate(0 92)">
      <use href="#vuelta-b"/><use href="#puente-abajo" x="184" color="#a5385d"/>
    </g>
    <g transform="translate(0 119)">
      <use href="#vuelta-a"/><use href="#puente-arriba" x="147" color="#1a746c"/>
    </g>
    <g transform="translate(0 146)">
      <use href="#vuelta-b"/><use href="#puente-arriba" x="184" color="#a5385d"/>
    </g>
    <g transform="translate(0 173)">
      <use href="#vuelta-c"/><use href="#puente-abajo" x="221" color="#3459a2"/>
    </g>
    <g transform="translate(0 200)">
      <use href="#vuelta-b"/><use href="#puente-abajo" x="184" color="#a5385d"/>
    </g>
    <g transform="translate(0 227)">
      <use href="#vuelta-a"/><use href="#puente-abajo" x="147" color="#1a746c"/>
    </g>
    <g transform="translate(0 254)">
      <use href="#vuelta-b"/><use href="#puente-arriba" x="184" color="#a5385d"/>
    </g>
    <g transform="translate(0 281)">
      <use href="#vuelta-a"/><use href="#puente-arriba" x="147" color="#1a746c"/>
    </g>
    <g transform="translate(0 308)">
      <use href="#vuelta-c"/><use href="#puente-arriba" x="221" color="#3459a2"/>
    </g>
  </g>
</svg>

Qué dibujé: Un enlace brunniano de cuatro anillos. El dorado da vueltas alrededor del verde, el rosa y el azul siguiendo el conmutador iterado \([[a,b],c]\), donde \(a,b,c\) representan una vuelta alrededor de cada uno, respectivamente. Si quitás cualquiera de esos tres anillos, las vueltas restantes se cancelan; si quitás el dorado, los otros tres ya están desenlazados. Por eso tampoco queda enlazado ningún par. Con los cuatro presentes, la palabra no se reduce a la identidad, así que el dorado no puede separarse de los otros tres.