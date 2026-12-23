<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#141a3a"/>
      <stop offset="1" stop-color="#4b3f72"/>
    </linearGradient>
    <linearGradient id="taza" x1="0" x2="1">
      <stop offset="0" stop-color="#fdf6e8"/>
      <stop offset="1" stop-color="#c9b9a6"/>
    </linearGradient>
    <linearGradient id="mar" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#3fa7b5"/>
      <stop offset="1" stop-color="#155a73"/>
    </linearGradient>
    <linearGradient id="haz" x1="1" x2="0">
      <stop offset="0" stop-color="#ffe9a0" stop-opacity=".8"/>
      <stop offset="1" stop-color="#ffe9a0" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <rect width="400" height="400" fill="url(#cielo)"/>

  <g fill="#fff">
    <circle cx="40" cy="50" r="1.5"/><circle cx="90" cy="30" r="1"/><circle cx="130" cy="80" r="2"/>
    <circle cx="180" cy="35" r="1.2"/><circle cx="230" cy="70" r="1"/><circle cx="370" cy="130" r="1.5"/>
    <circle cx="35" cy="160" r="1"/><circle cx="355" cy="35" r="1"/><circle cx="70" cy="110" r="1"/>
    <circle cx="200" cy="120" r="1"/><circle cx="380" cy="210" r="1.2"/><circle cx="22" cy="245" r="1.4"/>
  </g>

  <circle cx="320" cy="75" r="30" fill="#f8edc4"/>
  <circle cx="307" cy="66" r="28" fill="#1d2247"/>

  <!-- mesa y plato -->
  <rect y="335" width="400" height="65" fill="#6b3f3a"/>
  <path d="M0 335H400" stroke="#9a6353" stroke-width="4"/>
  <ellipse cx="200" cy="348" rx="145" ry="24" fill="#c9b9a6"/>
  <ellipse cx="200" cy="343" rx="145" ry="22" fill="#f3e9da"/>
  <ellipse cx="200" cy="343" rx="85" ry="11" fill="#cdbca8"/>

  <!-- asa y taza -->
  <path d="M300 240C370 220 370 310 280 312" fill="none" stroke="#d8cab7" stroke-width="18" stroke-linecap="round"/>
  <path d="M82 225C86 300 130 345 200 345S314 300 318 225Z" fill="url(#taza)"/>
  <path d="M94 268Q200 300 306 268" fill="none" stroke="#3b5ba5" stroke-width="7"/>
  <path d="M100 282Q200 314 300 282" fill="none" stroke="#3b5ba5" stroke-width="2"/>
  <ellipse cx="200" cy="225" rx="118" ry="30" fill="#fffaf0"/>
  <ellipse cx="200" cy="226" rx="108" ry="24" fill="url(#mar)"/>

  <!-- haz de luz -->
  <path d="M150 136L10 95V180Z" fill="url(#haz)"/>

  <!-- isla y faro -->
  <path d="M115 228Q128 205 150 210Q175 204 188 230Q150 240 115 228Z" fill="#4a4652"/>
  <path d="M136 213L142 146H158L164 213Z" fill="#fdf6e8"/>
  <path d="M140.5 163H159.5L161 180H139ZM138 196H162L163.5 210H136.5Z" fill="#d9534f"/>
  <rect x="139" y="142" width="22" height="5" fill="#2b2b3a"/>
  <rect x="143" y="129" width="14" height="13" fill="#ffe37a"/>
  <path d="M139 130L150 117L161 130Z" fill="#d9534f"/>

  <!-- barquito de papel -->
  <path d="M225 222H285L272 237H238Z" fill="#fff"/>
  <path d="M255 190V222H232Z" fill="#f1ece4"/>
  <path d="M255 190L278 222H255Z" fill="#d5cfc6"/>

  <g fill="none" stroke="#bfeaf0" stroke-width="2" stroke-linecap="round">
    <path d="M108 225q7-5 14 0M190 242q8-5 16 0t16 0M220 214q7-4 14 0M282 232q7-4 14 0M130 240q8-4 16 0"/>
    <path d="M222 238q15 4 30 2t38-2" opacity=".6"/>
  </g>

  <!-- vapor -->
  <g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".22">
    <path d="M210 185C190 165 230 150 208 125S220 95 215 80"/>
    <path d="M255 170C240 155 268 140 252 118"/>
  </g>
</svg>