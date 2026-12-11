<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
  <linearGradient id="a" x1="0" y1="0" x2=".7" y2="1">
    <stop stop-color="#ff7151"/>
    <stop offset="1" stop-color="#e74631"/>
  </linearGradient>
  <linearGradient id="b" x1="0" y1="0" x2=".8" y2="1">
    <stop stop-color="#392339"/>
    <stop offset="1" stop-color="#211b2c"/>
  </linearGradient>
  <linearGradient id="c" x1=".2" y1="0" x2=".8" y2="1">
    <stop stop-color="#ffe9b6"/>
    <stop offset="1" stop-color="#f8bf70"/>
  </linearGradient>
  <filter id="grain" x="0" y="0" width="100%" height="100%">
    <feTurbulence type="fractalNoise" baseFrequency=".78" numOctaves="3" stitchTiles="stitch"/>
    <feColorMatrix type="saturate" values="0"/>
  </filter>
</defs>
<path fill="#f5eedf" d="M0 0H400V400H0Z"/>
<g transform="translate(40 14) scale(.8)" stroke="#251d2b" stroke-width="3.2" stroke-linejoin="round">
  <path fill="url(#a)" d="M181 42H219L85 274H277L296 307H66L5 413-14 380Z"/>
  <path fill="url(#b)" d="M219 42 414 380 395 413 219 108 123 274H85Z"/>
  <path fill="url(#c)" d="M5 413 66 307H296L200 141 219 108 395 413H357L315 340H85L43 413Z"/>
</g>
<path fill="#312331" filter="url(#grain)" opacity=".075" style="mix-blend-mode:multiply" d="M0 0H400V400H0Z"/>
</svg>