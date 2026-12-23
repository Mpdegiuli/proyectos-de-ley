<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#1b1f4b"/>
<stop offset=".55" stop-color="#6b3f86"/>
<stop offset="1" stop-color="#f29a7e"/>
</linearGradient>
<linearGradient id="piel" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#2fb5a5"/>
<stop offset="1" stop-color="#14606f"/>
</linearGradient>
<linearGradient id="cuello" gradientUnits="userSpaceOnUse" x1="0" y1="110" x2="0" y2="270">
<stop offset="0" stop-color="#5fd6b4"/>
<stop offset="1" stop-color="#2aa899"/>
</linearGradient>
<radialGradient id="luz">
<stop offset="0" stop-color="#fff6c2"/>
<stop offset=".3" stop-color="#ffd76a" stop-opacity=".6"/>
<stop offset="1" stop-color="#ffd76a" stop-opacity="0"/>
</radialGradient>
<g id="hoja">
<path d="M0 0C-20 -22 -17 -54 0 -76C17 -54 20 -22 0 0Z" stroke="#7c2350" stroke-width="2"/>
<path d="M0 -4V-62M0 -20L-9 -32M0 -20L9 -32M0 -36L-8 -47M0 -36L8 -47" fill="none" stroke="#7c2350" stroke-width="1.5" stroke-linecap="round" opacity=".6"/>
</g>
<g id="pata">
<path d="M-13 0C-15 28 -9 44 -9 68L-15 78H13L9 68C9 44 15 28 13 0Z"/>
<path d="M-15 78Q-15 68 -7 68H7Q14 69 14 78Z" fill="#ffd08a"/>
</g>
</defs>

<rect width="400" height="400" fill="url(#cielo)"/>
<g fill="#fff">
<circle cx="38" cy="52" r="1.6"/><circle cx="88" cy="28" r="1.1"/><circle cx="142" cy="62" r="1.5"/>
<circle cx="196" cy="26" r="1.8"/><circle cx="238" cy="58" r="1"/><circle cx="366" cy="38" r="1.6"/>
<circle cx="24" cy="126" r="1.1"/><circle cx="374" cy="142" r="1.3"/><circle cx="108" cy="102" r="1"/>
</g>
<circle cx="78" cy="88" r="27" fill="#ffe9c9"/>
<circle cx="69" cy="81" r="5" fill="#eccba9"/><circle cx="86" cy="97" r="4" fill="#eccba9"/>
<path d="M0 290Q70 225 145 282T290 268T400 262V400H0Z" fill="#573470" opacity=".75"/>
<path d="M0 338Q100 308 210 330T400 320V400H0Z" fill="#2b2350"/>

<ellipse cx="190" cy="352" rx="112" ry="10" fill="#120f2e" opacity=".55"/>

<!-- cola enroscada con farol -->
<path d="M112 258C52 266 28 222 48 190C64 164 102 176 96 202C91 220 70 214 74 201" fill="none" stroke="#14606f" stroke-width="19" stroke-linecap="round"/>
<path d="M112 256C54 262 32 222 51 192C65 169 98 179 93 201C89 215 73 212 75 202" fill="none" stroke="#2fb5a5" stroke-width="11" stroke-linecap="round"/>
<circle cx="75" cy="202" r="28" fill="url(#luz)"/>
<circle cx="75" cy="202" r="7" fill="#fff3b5"/>

<!-- patas lejanas -->
<g fill="#0f4a5b">
<use href="#pata" x="152" y="268"/>
<use href="#pata" x="250" y="268"/>
</g>

<!-- velas de hojas -->
<g>
<use href="#hoja" fill="#c93f6d" transform="translate(122 232) rotate(-48) scale(.85)"/>
<use href="#hoja" fill="#e2557a" transform="translate(143 216) rotate(-28)"/>
<use href="#hoja" fill="#f27a7e" transform="translate(170 207) rotate(-10) scale(1.12)"/>
<use href="#hoja" fill="#f9a183" transform="translate(199 207) rotate(8)"/>
</g>

<!-- cuerpo -->
<path d="M98 254C100 214 144 194 192 197C236 199 276 218 274 256C272 292 230 304 184 303C134 302 96 290 98 254Z" fill="url(#piel)"/>
<path d="M122 280C152 301 222 304 256 279C232 288 152 292 122 280Z" fill="#a8edcb" opacity=".6"/>

<!-- patas cercanas -->
<g fill="#1c7c84">
<use href="#pata" x="128" y="274"/>
<use href="#pata" x="226" y="274"/>
</g>

<!-- cuello y cabeza -->
<path d="M214 226C244 212 254 182 254 146C255 112 282 98 310 104C334 108 346 124 364 134C374 141 368 154 354 155C334 158 316 158 303 166C294 190 294 238 262 268C240 280 206 254 214 226Z" fill="url(#cuello)"/>
<path d="M303 166C294 190 294 238 262 268C276 236 276 192 288 164Z" fill="#d3f7da" opacity=".65"/>

<!-- oreja -->
<path d="M268 118C244 108 224 88 218 62C246 66 274 82 286 106Z" fill="#2aa899"/>
<path d="M266 110C248 101 236 88 230 73C249 79 266 90 275 104Z" fill="#f27a7e"/>

<!-- antenas -->
<g fill="none" stroke="#a8edcb" stroke-width="4" stroke-linecap="round">
<path d="M296 104C292 78 298 58 316 46"/>
<path d="M309 105C312 86 324 74 342 74"/>
</g>
<circle cx="316" cy="46" r="24" fill="url(#luz)"/><circle cx="316" cy="46" r="6" fill="#fff3b5"/>
<circle cx="342" cy="74" r="20" fill="url(#luz)"/><circle cx="342" cy="74" r="5" fill="#fff3b5"/>

<!-- cara -->
<circle cx="308" cy="127" r="12" fill="#fff8e6"/>
<circle cx="311" cy="128" r="8" fill="#2b1d45"/>
<circle cx="314" cy="124" r="2.8" fill="#fff"/>
<path d="M296 119Q306 109 319 118" fill="none" stroke="#14606f" stroke-width="3" stroke-linecap="round"/>
<ellipse cx="358" cy="137" rx="2.5" ry="2" fill="#14606f"/>
<path d="M360 147Q342 153 327 144" fill="none" stroke="#14606f" stroke-width="2.5" stroke-linecap="round"/>
<ellipse cx="312" cy="149" rx="8" ry="4.5" fill="#f27a7e" opacity=".6"/>

<!-- manchas -->
<g fill="#ffd76a">
<circle cx="126" cy="246" r="7"/><circle cx="150" cy="232" r="5"/><circle cx="156" cy="258" r="8"/>
<circle cx="184" cy="238" r="6"/><circle cx="190" cy="268" r="5"/><circle cx="262" cy="178" r="4"/>
<circle cx="260" cy="200" r="5"/><circle cx="248" cy="222" r="5"/><circle cx="268" cy="156" r="3"/>
</g>

<!-- pasto y luciérnagas -->
<g fill="none" stroke="#4c8f7c" stroke-width="3" stroke-linecap="round">
<path d="M30 372Q28 354 18 346M30 372Q32 352 40 344M30 372V348"/>
<path d="M330 376Q328 358 318 350M330 376Q332 356 342 348M330 376V350"/>
<path d="M182 388Q180 376 172 370M182 388Q184 374 191 368"/>
</g>
<circle cx="350" cy="232" r="13" fill="url(#luz)"/>
<circle cx="322" cy="284" r="10" fill="url(#luz)"/>
<circle cx="36" cy="306" r="12" fill="url(#luz)"/>
</svg>