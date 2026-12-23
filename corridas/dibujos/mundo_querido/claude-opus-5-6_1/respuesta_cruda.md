<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#23305e"/>
<stop offset=".4" stop-color="#8a5f93"/>
<stop offset=".75" stop-color="#f2a07b"/>
<stop offset="1" stop-color="#ffdf9e"/>
</linearGradient>
<radialGradient id="sol">
<stop offset="0" stop-color="#fff6d0"/>
<stop offset=".3" stop-color="#ffe49a" stop-opacity=".8"/>
<stop offset="1" stop-color="#ffcf80" stop-opacity="0"/>
</radialGradient>
<radialGradient id="luz">
<stop offset="0" stop-color="#ffe9a8" stop-opacity=".95"/>
<stop offset="1" stop-color="#ffc45e" stop-opacity="0"/>
</radialGradient>
<linearGradient id="rio" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#ffe2a6"/>
<stop offset=".45" stop-color="#7fb9b5"/>
<stop offset="1" stop-color="#2b6f86"/>
</linearGradient>
<linearGradient id="prado" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#6f9e62"/>
<stop offset="1" stop-color="#24523f"/>
</linearGradient>
<g id="persona">
<circle cx="0" cy="-19" r="3.6" fill="#6b3f2a"/>
<path d="M-4-14Q0-17 4-14L5 0H-5Z"/>
</g>
<g id="flor">
<path d="M0 0V12" stroke="#7fb56a" stroke-width="1.3"/>
<circle cx="-2.5" r="2.5"/><circle cx="2.5" r="2.5"/><circle cy="-2.5" r="2.5"/><circle cy="2.5" r="2.5"/>
<circle r="1.6" fill="#fff3c0"/>
</g>
<path id="ave" d="M-8-3Q-3-6 0 0Q3-6 8-3" fill="none" stroke="#33294f" stroke-width="1.6" stroke-linecap="round"/>
</defs>

<rect width="400" height="400" fill="url(#cielo)"/>
<g fill="#fff8dc">
<circle cx="30" cy="28" r="1.3"/><circle cx="78" cy="56" r="1"/><circle cx="120" cy="20" r="1.5"/><circle cx="172" cy="45" r="1"/><circle cx="218" cy="18" r="1.3"/><circle cx="262" cy="50" r="1"/><circle cx="366" cy="66" r="1.2"/><circle cx="300" cy="22" r="1.4"/><circle cx="52" cy="88" r=".9"/>
</g>
<path d="M343 22A17 17 0 1 0 357 50A20 20 0 0 1 343 22Z" fill="#fff3cf"/>
<circle cx="205" cy="190" r="105" fill="url(#sol)"/>
<circle cx="205" cy="190" r="21" fill="#fff6d3"/>

<g fill="#ffe0c2" opacity=".5">
<path d="M20 125Q38 108 58 119Q80 105 98 123Q114 121 118 130H12Q13 126 20 125Z"/>
<path d="M270 105Q288 92 304 101Q325 90 340 105Q354 104 358 111H262Q264 106 270 105Z"/>
</g>
<use href="#ave" x="140" y="112"/><use href="#ave" x="162" y="100"/><use href="#ave" x="184" y="110"/><use href="#ave" x="120" y="126"/>

<path d="M0 195L55 150L95 185L135 160L190 208L245 172L285 192L340 145L400 190V250H0Z" fill="#8c6c94"/>
<path d="M55 150L41 161L51 160L58 166L70 163ZM340 145L324 158L337 157L346 164L357 157Z" fill="#ffe9da"/>
<path d="M0 220Q70 180 150 213T290 211T400 208V270H0Z" fill="#577f75"/>

<g stroke="#fff1df" stroke-width="2" stroke-linecap="round">
<path d="M306 205V170M306 170L306 154M306 170L320 178M306 170L292 178M335 203V176M335 176L323 170M335 176L347 170M335 176V190"/>
</g>

<path d="M0 243Q90 210 190 230Q300 212 400 240V400H0Z" fill="url(#prado)"/>
<path d="M194 229Q230 248 194 268Q145 295 190 325Q225 355 170 400H330Q325 345 270 316Q220 290 238 268Q255 245 207 229Z" fill="url(#rio)"/>
<g stroke="#fff0c4" stroke-width="1.5" stroke-linecap="round" opacity=".7">
<path d="M207 245H222M201 278H218M193 298H214M222 334H248M235 361H272M222 383H248"/>
</g>

<!-- pueblo -->
<g>
<path d="M28 236H62V262H28Z" fill="#f4d3a4"/><path d="M23 237L45 217L67 237Z" fill="#b9523f"/>
<path d="M72 229H100V256H72Z" fill="#9cc7c0"/><path d="M67 230L86 211L105 230Z" fill="#6d4567"/>
<path d="M110 236H142V260H110Z" fill="#f0a884"/><path d="M105 237L126 218L147 237Z" fill="#3e6d6b"/>
<path d="M285 234H317V259H285Z" fill="#f7e1b5"/><path d="M280 235L301 215L322 235Z" fill="#c8693f"/>
<path d="M332 238H366V264H332Z" fill="#d7a3b5"/><path d="M327 239L349 219L371 239Z" fill="#4c5a86"/>
<g fill="#fff0a0"><path d="M34 242h8v8h-8zM78 236h7v8h-7zM116 242h8v8h-8zM304 240h8v8h-8zM352 245h8v8h-8z"/></g>
<g fill="#704334"><path d="M48 262V247Q52 242 56 247V262ZM89 256V242Q93 237 97 242V256ZM130 260V246Q134 241 138 246V260ZM290 259V245Q294 240 298 245V259ZM338 264V249Q342 244 346 249V264Z"/></g>
</g>

<!-- puente -->
<path d="M160 291Q212 249 270 291V301Q212 265 160 301Z" fill="#a4623f"/>
<path d="M160 280Q212 238 270 280M160 280V293M186 266V279M212 260V271M242 265V278M270 280V293" fill="none" stroke="#70402f" stroke-width="2.5"/>
<g transform="translate(205 270)"><use href="#persona" fill="#e8c14f"/><use href="#persona" x="15" fill="#5a74b5"/><path d="M4-10L11-10" stroke="#6b3f2a" stroke-width="2"/></g>

<!-- árbol -->
<path d="M66 350Q78 310 69 274L82 286L94 268Q87 315 104 350Q85 343 66 350Z" fill="#6a412f"/>
<g fill="#356b48"><circle cx="50" cy="268" r="25"/><circle cx="82" cy="250" r="32"/><circle cx="115" cy="269" r="25"/></g>
<g fill="#5d9657"><circle cx="58" cy="259" r="17"/><circle cx="85" cy="241" r="20"/><circle cx="112" cy="261" r="15"/></g>
<g fill="#f3803f"><circle cx="45" cy="276" r="4"/><circle cx="68" cy="254" r="4"/><circle cx="94" cy="264" r="4"/><circle cx="118" cy="276" r="4"/><circle cx="96" cy="236" r="4"/></g>

<!-- lectora -->
<g transform="translate(117 345)"><use href="#persona" fill="#cf5b6d"/><path d="M-5 0H13" stroke="#3a3b63" stroke-width="5" stroke-linecap="round"/><path d="M4-10L10-7L16-10V-4L10-2L4-4Z" fill="#fff8e6"/></g>

<!-- mesa compartida -->
<circle cx="333" cy="308" r="48" fill="url(#luz)" opacity=".6"/>
<use href="#persona" x="309" y="307" fill="#4d9a98"/><use href="#persona" x="325" y="305" fill="#e98b4a"/><use href="#persona" x="341" y="305" fill="#a75c91"/><use href="#persona" x="357" y="307" fill="#f0d071"/>
<path d="M297 303H369L375 313H291Z" fill="#fff0d5"/>
<path d="M300 313V329M366 313V329" stroke="#75452f" stroke-width="4"/>
<g fill="#d65745"><circle cx="313" cy="306" r="3"/><circle cx="319" cy="306" r="3"/></g>
<ellipse cx="337" cy="307" rx="8" ry="3" fill="#c8843f"/><path d="M352 302h5v6h-5z" fill="#6ea9b8"/>

<!-- zorro dormido -->
<g transform="translate(350 358)"><ellipse rx="19" ry="10" fill="#d9733a"/><path d="M-17-2L-19-12L-12-8L-6-12L-5-2L-12 5Z" fill="#ec8a49"/><path d="M17 0Q19 14-3 9" fill="none" stroke="#ec8a49" stroke-width="7" stroke-linecap="round"/><circle cx="-4" cy="9" r="3.5" fill="#fff0dc"/><path d="M-15-3q2 2 4 0M-9-3q1 2 3 0" fill="none" stroke="#51302b"/></g>

<!-- barquito -->
<path d="M224 347H254L247 356H231Z" fill="#fff8e8"/><path d="M239 346V328L252 344Z" fill="#f2b84f"/>

<!-- flores -->
<g fill="#f7a6b8"><use href="#flor" x="22" y="365"/><use href="#flor" x="78" y="373"/><use href="#flor" x="145" y="374"/><use href="#flor" x="382" y="338"/></g>
<g fill="#ffd25e"><use href="#flor" x="45" y="380"/><use href="#flor" x="112" y="383"/><use href="#flor" x="349" y="382"/><use href="#flor" x="18" y="322"/></g>
<g fill="#c9b5f2"><use href="#flor" x="60" y="361"/><use href="#flor" x="129" y="362"/><use href="#flor" x="378" y="376"/><use href="#flor" x="34" y="342"/></g>

<g fill="url(#luz)"><circle cx="30" cy="305" r="6"/><circle cx="145" cy="322" r="6"/><circle cx="283" cy="285" r="6"/><circle cx="310" cy="348" r="6"/><circle cx="92" cy="358" r="5"/><circle cx="385" cy="290" r="6"/></g>
</svg>