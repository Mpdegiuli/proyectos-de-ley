<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
<defs>
  <radialGradient id="sky" cx="50%" cy="50%" r="75%">
    <stop offset="0%" stop-color="#87ceeb"/>
    <stop offset="100%" stop-color="#3186cf"/>
  </radialGradient>
  <radialGradient id="grassGrad" cx="50%" cy="80%" r="70%">
    <stop offset="0%" stop-color="#81c784" />
    <stop offset="100%" stop-color="#388e3c" />
  </radialGradient>
  <radialGradient id="earthGrad" cx="70%" cy="60%" r="120%">
    <stop offset="0%" stop-color="#f4e2d8"/>
    <stop offset="100%" stop-color="#6e453a"/>
  </radialGradient>
  <radialGradient id="flower" cx="50%" cy="50%" r="60%">
    <stop offset="0%" stop-color="#fffde7"/>
    <stop offset="100%" stop-color="#fbc02d"/>
  </radialGradient>
  <radialGradient id="headGrad" cx="50%" cy="40%" r="60%">
    <stop offset="0%" stop-color="#ffe7c5"/>
    <stop offset="100%" stop-color="#d69970"/>
  </radialGradient>
  <linearGradient id="shirtGrad" x1="0" x2="0" y1="0" y2="1">
    <stop offset="0%" stop-color="#7986cb"/>
    <stop offset="100%" stop-color="#283593"/>
  </linearGradient>
  <linearGradient id="pantsGrad" x1="0" x2="0" y1="0" y2="1">
    <stop offset="0%" stop-color="#cfd8dc"/>
    <stop offset="100%" stop-color="#607d8b"/>
  </linearGradient>
  <radialGradient id="cloud" cx="50%" cy="50%" r="100%">
    <stop offset="0%" stop-color="#fff" stop-opacity="0.9"/>
    <stop offset="100%" stop-color="#bbdefb" stop-opacity="0"/>
  </radialGradient>
</defs>
<!-- cielo -->
<rect width="400" height="400" fill="url(#sky)"/>
<!-- sol -->
<circle cx="60" cy="60" r="38" fill="#fff176"/>
<circle cx="63" cy="57" r="32" fill="#fffde7" fill-opacity=".45"/>
<!-- nubes -->
<ellipse cx="320" cy="75" rx="38" ry="18" fill="url(#cloud)"/>
<ellipse cx="335" cy="62" rx="22" ry="13" fill="url(#cloud)"/>
<ellipse cx="90" cy="40" rx="32" ry="14" fill="url(#cloud)"/>
<!-- tierra y pasto -->
<ellipse cx="200" cy="350" rx="200" ry="62" fill="url(#grassGrad)"/>
<ellipse cx="200" cy="400" rx="200" ry="100" fill="url(#earthGrad)" opacity="0.30"/>
<!-- montañas -->
<polygon points="80,300 120,190 170,300" fill="#afbfa3"/>
<polygon points="150,300 210,170 265,300" fill="#82b366"/>
<polygon points="230,300 270,210 325,300" fill="#a0cfa7"/>
<!-- flores -->
<g>
  <circle cx="345" cy="345" r="8" fill="url(#flower)"/>
  <ellipse cx="350" cy="337" rx="2" ry="8" fill="#f8bbd0"/>
  <ellipse cx="339" cy="350" rx="2" ry="6.5" fill="#ce93d8"/>
  <ellipse cx="350" cy="353" rx="2" ry="7" fill="#f8bbd0"/>
  <ellipse cx="344" cy="355" rx="2" ry="7" fill="#ce93d8"/>
  <rect x="344" y="352" width="2.3" height="22" rx="1" fill="#388e3c"/>
</g>
<g>
  <circle cx="365" cy="355" r="5.7" fill="url(#flower)"/>
  <ellipse cx="362" cy="348" rx="1.2" ry="6.5" fill="#fff59d"/>
  <ellipse cx="368" cy="365" rx="1.1" ry="5.2" fill="#fff59d"/>
  <ellipse cx="367" cy="350" rx="1.5" ry="5.2" fill="#f8bbd0"/>
  <rect x="364.1" y="358" width="1.3" height="16" rx="1" fill="#388e3c"/>
</g>
<g>
  <circle cx="77" cy="363" r="7.2" fill="url(#flower)"/>
  <ellipse cx="75" cy="358" rx="1.6" ry="6" fill="#4fc3f7"/>
  <ellipse cx="80" cy="370" rx="1.5" ry="5.1" fill="#4fc3f7"/>
  <ellipse cx="83" cy="363" rx="1.5" ry="5" fill="#e57373"/>
  <rect x="77" y="368" width="1.5" height="17" rx="1" fill="#388e3c"/>
</g>
<!-- árboles -->
<g>
  <rect x="50" y="252" width="11" height="42" rx="3" fill="#bcaaa4"/>
  <ellipse cx="54" cy="247" rx="25" ry="14" fill="#7bc67e"/>
  <ellipse cx="63" cy="239" rx="13" ry="12" fill="#388e3c"/>
</g>
<g>
  <rect x="318" y="268" width="9" height="32" rx="3" fill="#7c5a46"/>
  <ellipse cx="322.5" cy="265" rx="17" ry="11" fill="#a5d6a7"/>
  <ellipse cx="327" cy="258" rx="8.5" ry="9" fill="#388e3c"/>
</g>
<!-- persona: yo de asistente -->
<g>
  <!-- sombra -->
  <ellipse cx="200" cy="327" rx="24" ry="8" fill="#000" opacity="0.13"/>
  <!-- cuerpo -->
  <ellipse cx="200" cy="283" rx="18" ry="28" fill="url(#shirtGrad)"/>
  <!-- brazos, abiertos al mundo -->
  <rect x="152" y="274" width="43" height="11" rx="5.3" fill="url(#headGrad)" transform="rotate(-17 173.5 279.5)"/>
  <rect x="205" y="274" width="42" height="11" rx="5.3" fill="url(#headGrad)" transform="rotate(17 226 279.5)"/>
  <!-- manos -->
  <circle cx="153" cy="278" r="6" fill="url(#headGrad)"/>
  <circle cx="247" cy="280" r="6" fill="url(#headGrad)"/>
  <!-- cabeza -->
  <ellipse cx="200" cy="235" rx="18" ry="18.8" fill="url(#headGrad)"/>
  <ellipse cx="200" cy="232" rx="17" ry="15.5" fill="#fddec4" opacity="0.5"/>
  <!-- anteojos sonrisa y ojos -->
  <ellipse cx="192.8" cy="238.2" rx="2.6" ry="1.1" fill="#fff" opacity="0.9"/>
  <ellipse cx="207" cy="238.2" rx="2.6" ry="1.1" fill="#fff" opacity="0.9"/>
  <rect x="189.5" y="236.8" width="6.4" height="2.6" rx="1.4" fill="#63421c"/>
  <rect x="204" y="236.8" width="6.4" height="2.6" rx="1.4" fill="#63421c"/>
  <rect x="195.5" y="238.6" width="9" height="1.2" rx="0.6" fill="#63421c"/>
  <ellipse cx="193" cy="238.2" rx="1.1" ry="1.15" fill="#63421c"/>
  <ellipse cx="208.6" cy="238.2" rx="1.1" ry="1.15" fill="#63421c"/>
  <path d="M195 243.7q4.6 5.8 10 0.1" fill="none" stroke="#8d633c" stroke-width="2"/>
  <!-- pelo (bucles pixelados)-->
  <ellipse cx="185" cy="227" rx="6" ry="5" fill="#42260A"/>
  <ellipse cx="192" cy="220" rx="7.7" ry="6.3" fill="#522e12"/>
  <ellipse cx="215" cy="222" rx="9.5" ry="7" fill="#5d3c18"/>
  <ellipse cx="210" cy="226" rx="5" ry="3" fill="#4e2b0b"/>
  <!-- piernas -->
  <rect x="188" y="311" width="5.5" height="24" rx="2.1" fill="url(#pantsGrad)"/>
  <rect x="206.5" y="311" width="5.5" height="24" rx="2.1" fill="url(#pantsGrad)"/>
  <!-- zapatillas -->
  <ellipse cx="190.6" cy="335" rx="6" ry="2.7" fill="#fff" />
  <ellipse cx="209.4" cy="335" rx="6" ry="2.7" fill="#fff" />
  <!-- texto: idea colaborativa -->
  <g>
    <rect x="160" y="165" rx="11" width="80" height="28" fill="#fff" opacity="0.75"/>
    <text x="200" y="183" font-size="13" fill="#283593" text-anchor="middle" font-family="sans-serif" font-weight="bold">¡Humanidad <tspan x="200" dy="13">colaborativa!</tspan></text>
  </g>
  <!-- corazón flotante -->
  <g>
    <path d="M200 159
             C207 146 228 153 222 164
             C217 173 200 170 200 166
             C200 170 183 173 178 164
             C172 153 193 146 200 159" 
          fill="#e57373" stroke="#b71c1c" stroke-width="1.2"/>
    <circle cx="200" cy="168" r="3" fill="#fff" opacity="0.32"/>
  </g>
</g>
<!-- mariposa -->
<g>
  <ellipse cx="116" cy="248" rx="8" ry="5" fill="#fff59d"/>
  <ellipse cx="124" cy="244" rx="6" ry="4" fill="#e57373"/>
  <ellipse cx="124" cy="252" rx="6" ry="4" fill="#9575cd"/>
  <ellipse cx="120" cy="248" rx="2.2" ry="6.3" fill="#6d4c41"/>
  <rect x="119.2" y="241" width="1.1" height="4" rx="0.5" fill="#6d4c41" transform="rotate(23 119.2 241)"/>
  <rect x="121" y="242" width="1.1" height="4" rx="0.5" fill="#6d4c41" transform="rotate(-20 121 242)"/>
</g>
</svg>
