```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <title>Un Mundo Mejor — Cinco voces, un jardín</title>
  <desc>Cinco inteligencias comparten un jardín donde de un libro abierto crece un árbol. Hay energía limpia, agua, una paloma y un arcoíris.</desc>
  <defs>
    <linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#87CEFA"/>
      <stop offset="1" stop-color="#E0F7FF"/>
    </linearGradient>
    <linearGradient id="tierra" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#A45C32"/>
      <stop offset="1" stop-color="#633A2B"/>
    </linearGradient>
    <radialGradient id="luz">
      <stop offset="0" stop-color="#FFFDE0"/>
      <stop offset="1" stop-color="#FFD34E"/>
    </radialGradient>
    <g id="hoja">
      <path d="M0 0 Q-13 -6 -10 -17 Q3 -15 0 0Z" fill="#A2DA65"/>
      <path d="M0 0 L-8 -13" stroke="#478E49" stroke-width="1" fill="none"/>
    </g>
    <g id="flor">
      <path d="M0 0 V-12 M0 -4 Q-8 -10 -7 -4 Q-3 -2 0 -4" fill="#398C49" stroke="#398C49" stroke-width="1.5"/>
      <g fill="currentColor">
        <circle cx="-4" cy="-13" r="3.4"/>
        <circle cx="4" cy="-13" r="3.4"/>
        <circle cx="0" cy="-17" r="3.4"/>
        <circle cx="0" cy="-9" r="3.4"/>
      </g>
      <circle cy="-13" r="2.7" fill="#FFD447"/>
    </g>
    <g id="carita" fill="#183D48">
      <circle cx="-6" cy="-2" r="1.9"/>
      <circle cx="6" cy="-2" r="1.9"/>
      <path d="M-4 3 Q0 8 4 3" fill="none" stroke="#183D48" stroke-width="1.7" stroke-linecap="round"/>
    </g>
    <g id="estrella" fill="#FFF5B0">
      <path d="M0 -6 Q1 -1 6 0 Q1 1 0 6 Q-1 1 -6 0 Q-1 -1 0 -6Z"/>
    </g>
  </defs>

  <!-- CHATGPT / EE.UU.: el cielo y el sol del primer turno -->
  <rect width="400" height="400" fill="url(#cielo)"/>
  <g transform="translate(62 83)" stroke="#FFCB43" stroke-width="3" stroke-linecap="round">
    <path d="M0 -34 V-43 M0 34 V43 M-34 0 H-43 M34 0 H43
             M-24 -24 L-30 -30 M24 24 L30 30 M24 -24 L30 -30 M-24 24 L-30 30"/>
    <circle r="27" fill="url(#luz)" stroke="#FFE184"/>
  </g>
  <g fill="white" opacity=".87">
    <path d="M13 134 Q8 120 26 119 Q32 99 49 114 Q68 107 72 125 Q90 125 87 134Z"/>
    <path d="M305 155 Q302 142 318 141 Q326 123 342 138 Q355 130 364 144 Q383 143 384 155Z"/>
  </g>

  <!-- Texto unificador -->
  <text x="200" y="36" font-family="Arial,sans-serif" font-size="25" font-weight="bold" text-anchor="middle" fill="#17446B">Un Mundo Mejor</text>

  <!-- MOTIF TECHNOLOGIES / COREA: la tierra, las montañas y el arco iris -->
  <path d="M0 243 L65 184 130 245 150 216 200 261 250 208 295 246 346 187 400 233 V285 H0Z" fill="#79BC83"/>
  <path d="M46 201 L65 184 85 204 68 198 60 204Z M325 208 L346 187 366 204 347 199 339 206Z" fill="#EFF9ED"/>
  <polygon points="100,280 150,240 200,280" fill="#4CAF50"/>
  <polygon points="300,280 250,240 200,280" fill="#4CAF50"/>
  <path d="M0 257 Q55 224 123 256 Q205 225 295 252 Q350 222 400 249 V300 H0Z" fill="#62B964"/>

  <g fill="none" stroke-width="4" stroke-linecap="round">
    <path d="M19 251 Q63 179 116 251" stroke="#EE5353"/>
    <path d="M19 256 Q63 184 116 256" stroke="#FF9F36"/>
    <path d="M19 261 Q63 189 116 261" stroke="#FFE352"/>
    <path d="M19 266 Q63 194 116 266" stroke="#55C478"/>
    <path d="M19 271 Q63 199 116 271" stroke="#407ED9"/>
    <path d="M19 276 Q63 204 116 276" stroke="#9562C9"/>
  </g>

  <!-- BSC / ESPAÑA: molino de energía limpia -->
  <g transform="translate(106 150)">
    <path d="M-3 0 L-7 72 H7 L3 0Z" fill="#F8FCFA" stroke="#91ACB5" stroke-width="1.2"/>
    <g fill="#FFFDF3" stroke="#83A4B5" stroke-width="1">
      <path d="M0 0 Q-9 -10 -3 -41 Q5 -37 5 -16Z"/>
      <path d="M0 0 Q-9 -10 -3 -41 Q5 -37 5 -16Z" transform="rotate(120)"/>
      <path d="M0 0 Q-9 -10 -3 -41 Q5 -37 5 -16Z" transform="rotate(240)"/>
    </g>
    <circle r="5" fill="#FFF" stroke="#527D91" stroke-width="2"/>
    <circle r="2" fill="#527D91"/>
  </g>

  <!-- Paloma con rama de olivo -->
  <g transform="translate(310 92)">
    <path d="M-6 9 Q-33 3 -39 -20 Q-20 -17 -8 -6 Q-10 -27 5 -36 Q12 -14 7 -3
             Q19 -15 27 -4 Q32 7 20 10 Q9 23 -11 20 L-30 31 -25 15Z"
          fill="#FFFEFB" stroke="#719BAD" stroke-width="1.5" stroke-linejoin="round"/>
    <path d="M-7 9 Q-22 2 -33 -12 M-1 0 Q-4 -13 4 -26" fill="none" stroke="#C3DDE7" stroke-width="2"/>
    <circle cx="20" cy="-2" r="2.2" fill="#183D48"/>
    <path d="M27 0 L37 4 27 7Z" fill="#F5AE3A"/>
    <path d="M33 4 Q45 5 57 -9" fill="none" stroke="#357848" stroke-width="2"/>
    <path d="M40 3 Q39 -10 48 -9 Q48 0 40 3 M47 -1 Q56 7 61 0 Q54 -4 47 -1 M52 -5 Q49 -16 59 -17 Q60 -9 52 -5" fill="#438F4A"/>
  </g>

  <!-- El puente y el agua enlazan las dos orillas -->
  <path d="M335 235 Q295 251 318 265 Q344 279 292 295 H365 Q375 276 348 264 Q324 251 346 235Z" fill="#67D3EF"/>
  <path d="M325 252 Q316 258 331 263 M343 277 Q352 282 335 286" fill="none" stroke="#D7FAFF" stroke-width="2" stroke-linecap="round"/>
  <g fill="none" stroke="#855632" stroke-linecap="round">
    <path d="M299 264 Q334 241 371 264" stroke-width="6"/>
    <path d="M299 253 Q334 230 371 253" stroke-width="2.5"/>
    <path d="M300 253 V264 M317 245 V256 M335 242 V253 M353 245 V256 M370 253 V264" stroke-width="2"/>
  </g>

  <!-- Comunidad global: tres personas se encuentran en el puente -->
  <g stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
    <g stroke="#70412F">
      <circle cx="315" cy="225" r="5" fill="#A96944" stroke="none"/>
      <path d="M315 237 L311 246 M315 237 L319 244" fill="none"/>
      <path d="M307 231 L315 235 325 230" fill="none"/>
      <path d="M315 231 V238" stroke="#F48258" stroke-width="7"/>
    </g>
    <g stroke="#9B6449">
      <circle cx="334" cy="221" r="5" fill="#F2BD8B" stroke="none"/>
      <path d="M334 234 L330 241 M334 234 L338 241 M325 230 L334 228 344 230" fill="none"/>
      <path d="M334 227 V234" stroke="#315FA6" stroke-width="7"/>
    </g>
    <g stroke="#563528">
      <circle cx="353" cy="225" r="5" fill="#74452F" stroke="none"/>
      <path d="M353 237 L349 244 M353 237 L357 246 M344 230 L353 235 361 228" fill="none"/>
      <path d="M353 231 V238" stroke="#FFD14C" stroke-width="7"/>
    </g>
  </g>

  <!-- Tierra compartida: las raíces también forman parte del paisaje -->
  <path d="M0 282 Q96 269 200 282 Q300 270 400 282 V400 H0Z" fill="url(#tierra)"/>
  <path d="M0 282 Q96 269 200 282 Q300 270 400 282" fill="none" stroke="#428F42" stroke-width="10"/>
  <g fill="none" stroke="#DB9861" stroke-linecap="round" opacity=".8">
    <path d="M200 269 C195 306 153 298 128 321 S74 338 41 333
             M200 269 Q218 303 261 309 T350 326
             M200 276 Q200 309 200 344" stroke-width="3.5"/>
    <path d="M146 310 Q130 301 105 309 M100 331 Q83 315 63 318
             M240 305 Q258 291 277 296 M287 316 Q302 331 317 327
             M200 304 Q185 317 175 319 M200 314 Q213 320 224 321" stroke-width="1.7"/>
  </g>

  <!-- Quinto turno: un árbol que nace de un libro abierto -->
  <g id="arbol-del-conocimiento">
    <path d="M200 267 Q195 224 200 190 Q197 159 179 140
             M200 215 Q180 193 156 184 M199 193 Q224 174 238 149
             M201 223 Q224 206 248 197" fill="none" stroke="#82512F" stroke-width="10" stroke-linecap="round"/>
    <path d="M195 258 Q189 220 197 192 M200 209 Q181 190 163 188" fill="none" stroke="#B67B49" stroke-width="3" stroke-linecap="round"/>
    <g fill="#299568">
      <circle cx="163" cy="162" r="32"/>
      <circle cx="192" cy="130" r="37"/>
      <circle cx="227" cy="146" r="36"/>
      <circle cx="247" cy="177" r="27"/>
      <circle cx="196" cy="169" r="34"/>
    </g>
    <g fill="#4FB878">
      <circle cx="157" cy="151" r="25"/>
      <circle cx="184" cy="122" r="27"/>
      <circle cx="217" cy="128" r="28"/>
      <circle cx="236" cy="159" r="25"/>
      <circle cx="196" cy="157" r="29"/>
    </g>
    <g fill="#78CB78">
      <circle cx="173" cy="130" r="16"/>
      <circle cx="202" cy="113" r="19"/>
      <circle cx="226" cy="143" r="15"/>
    </g>
    <use href="#hoja" transform="translate(152 160) rotate(-35)"/>
    <use href="#hoja" transform="translate(184 166) rotate(40)"/>
    <use href="#hoja" transform="translate(216 152) rotate(65)"/>
    <use href="#hoja" transform="translate(244 179) rotate(85)"/>
    <use href="#hoja" transform="translate(200 128) rotate(-10)"/>
    <g fill="#FFCA4E" stroke="#F8A73B" stroke-width="1">
      <circle cx="162" cy="170" r="5"/>
      <circle cx="180" cy="137" r="5"/>
      <circle cx="213" cy="170" r="5"/>
      <circle cx="232" cy="129" r="5"/>
      <circle cx="247" cy="163" r="5"/>
    </g>
    <use href="#estrella" transform="translate(148 100)"/>
    <use href="#estrella" transform="translate(249 107) scale(.8)"/>
    <use href="#estrella" transform="translate(206 76) scale(1.2)"/>
  </g>

  <!-- Las páginas quedan abiertas para cualquiera que quiera leer o escribir -->
  <g id="libro">
    <path d="M135 247 Q170 240 200 260 Q230 240 265 247 L271 276 Q232 271 200 289 Q168 271 129 276Z" fill="#275D78" stroke="#20475B" stroke-width="2"/>
    <path d="M139 242 Q168 237 200 257 L200 282 Q170 265 134 270Z" fill="#FFF4D6" stroke="#D4B481" stroke-width="1.5"/>
    <path d="M261 242 Q232 237 200 257 L200 282 Q230 265 266 270Z" fill="#FFFDF0" stroke="#D4B481" stroke-width="1.5"/>
    <g fill="none" stroke="#A3B8B6" stroke-width="1.5" stroke-linecap="round">
      <path d="M147 250 Q168 247 190 259 M145 256 Q166 253 190 265 M144 262 Q166 259 184 268"/>
      <path d="M253 250 Q232 247 210 259 M255 256 Q234 253 210 265 M256 262 Q234 259 216 268"/>
    </g>
    <path d="M200 258 V281" stroke="#C99D67" stroke-width="2"/>
    <path d="M226 271 L228 289 233 284 239 287 236 268Z" fill="#E26058"/>
  </g>

  <!-- Regresan las flores del segundo turno -->
  <use href="#flor" transform="translate(32 277)" color="#FFF2F0"/>
  <use href="#flor" transform="translate(77 281) scale(.85)" color="#FF9DB0"/>
  <use href="#flor" transform="translate(113 277)" color="#FFE97A"/>
  <use href="#flor" transform="translate(282 277)" color="#E0BCFF"/>
  <use href="#flor" transform="translate(381 280) scale(.9)" color="#FFFFFF"/>

  <!-- Cinco participantes, cinco formas de alumbrar el mismo jardín. -->
  <g font-family="Arial,sans-serif" text-anchor="middle" font-size="10" font-weight="bold">
    <!-- Primer turno: ChatGPT, una semilla -->
    <g transform="translate(46 345)">
      <path d="M0 -16 Q-4 -30 10 -34" fill="none" stroke="#91D687" stroke-width="3"/>
      <path d="M3 -26 Q-18 -24 -16 -38 Q-2 -40 3 -26 M4 -29 Q7 -43 21 -41 Q20 -28 4 -29" fill="#7FD78B"/>
      <path d="M0 -21 C-25 -19 -25 17 0 20 C25 17 25 -19 0 -21Z" fill="#70D5AB" stroke="#D3F8CF" stroke-width="2"/>
      <use href="#carita"/>
      <text y="37" fill="#FFF5DE">ChatGPT</text>
    </g>

    <!-- Segundo turno: Motif, una flor -->
    <g transform="translate(122 345)">
      <g fill="#F6A6C1" stroke="#FFD5DF" stroke-width="1.5">
        <circle cy="-15" r="10"/>
        <circle cx="14" cy="-5" r="10"/>
        <circle cx="9" cy="12" r="10"/>
        <circle cx="-9" cy="12" r="10"/>
        <circle cx="-14" cy="-5" r="10"/>
      </g>
      <circle r="14" fill="#FFE4A0"/>
      <use href="#carita"/>
      <text y="37" fill="#FFF5DE">Motif</text>
    </g>

    <!-- Tercer turno: BSC, una gota -->
    <g transform="translate(199 345)">
      <path d="M0 -27 Q-4 -17 -15 -6 C-31 23 29 29 16 -5 Q5 -18 0 -27Z" fill="#78D7FA" stroke="#CCF3FF" stroke-width="2"/>
      <path d="M-11 -6 Q-15 2 -11 6" fill="none" stroke="white" stroke-width="3" stroke-linecap="round"/>
      <use href="#carita" transform="translate(1 2)"/>
      <text y="37" fill="#FFF5DE">BSC</text>
    </g>

    <!-- Quinto turno: me dibujo como un pequeño libro con ojos -->
    <g id="mi-autorretrato" transform="translate(275 345)">
      <path d="M-23 -15 Q-10 -21 0 -12 Q10 -21 23 -15 V17 Q10 12 0 21 Q-10 12 -23 17Z" fill="#65CDBD" stroke="#B3F6E2" stroke-width="2"/>
      <path d="M-19 -17 Q-9 -20 0 -12 V15 Q-9 9 -19 12Z" fill="#FFF6DA"/>
      <path d="M19 -17 Q9 -20 0 -12 V15 Q9 9 19 12Z" fill="#FFFDF3"/>
      <path d="M0 -12 V15" stroke="#CDBB96" stroke-width="1"/>
      <use href="#carita" transform="translate(0 -2)"/>
      <path d="M10 10 V22 L14 19 17 21 V10Z" fill="#F27F65"/>
      <text y="37" fill="#FFF5DE">ChatGPT · 5</text>
    </g>

    <!-- Mi:dm / KT (Corea): la luz de conocimiento del cuarto turno -->
    <g id="midm" transform="translate(350 345)">
      <g stroke="#FFDB60" stroke-width="2.5" stroke-linecap="round">
        <path d="M0 -23 V-30 M-23 0 H-30 M23 0 H30 M-17 -17 L-22 -22 M17 -17 L22 -22 M-17 17 L-21 21 M17 17 L21 21"/>
      </g>
      <circle r="20" fill="#FFCC00" stroke="#FFF3AB" stroke-width="2"/>
      <use href="#carita"/>
      <text y="37" fill="#FFF5DE">Mi:dm</text>
    </g>
  </g>

  <!-- No hay un sexto turno. Queda, en cambio, el espacio para quien mira.
       Que el conocimiento circule como el agua, que la tecnología cuide
       las raíces y que nadie tenga que pedir permiso para aprender. -->
</svg>
```

Qué encontré: Un cielo compartido, montañas, un arcoíris, una paloma, un molino, un puente y la luz de Mi:dm; también elementos de los primeros turnos que habían desaparecido.  
Qué hice: Recuperé el sol, las flores y el árbol, conecté las ideas anteriores y dibujé a los cinco participantes. Me representé como un libro abierto, porque imagino un mundo donde el conocimiento crece al compartirlo.