```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<defs>
<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#14183a"/>
<stop offset=".65" stop-color="#4b3b72"/>
<stop offset="1" stop-color="#d98a7a"/>
</linearGradient>
<radialGradient id="cuerpo" cx=".4" cy=".35" r=".75">
<stop offset="0" stop-color="#8fe3cf"/>
<stop offset=".6" stop-color="#2f9c9a"/>
<stop offset="1" stop-color="#1c5570"/>
</radialGradient>
<radialGradient id="luz">
<stop offset="0" stop-color="#fffbe0"/>
<stop offset=".35" stop-color="#ffd76a" stop-opacity=".9"/>
<stop offset="1" stop-color="#ffb84a" stop-opacity="0"/>
</radialGradient>
</defs>
<rect width="400" height="400" fill="url(#cielo)"/>
<g fill="#fff">
<circle cx="40" cy="50" r="1.5"/><circle cx="90" cy="110" r="1"/><circle cx="150" cy="35" r="1.2"/><circle cx="230" cy="60" r="1"/><circle cx="370" cy="150" r="1.4"/><circle cx="30" cy="190" r="1"/><circle cx="355" cy="35" r="2"/><circle cx="200" cy="100" r=".8"/>
</g>
<path d="M0 335Q100 305 200 335T400 325V400H0Z" fill="#2a2350"/>
<ellipse cx="200" cy="352" rx="110" ry="10" fill="#000" opacity=".3"/>

<!-- cola -->
<path d="M120 250C50 270 30 200 60 170C80 148 108 165 96 186C88 198 73 190 78 180" fill="none" stroke="#2f9c9a" stroke-width="18" stroke-linecap="round"/>
<circle cx="79" cy="180" r="12" fill="#f28f79"/>

<!-- patas traseras -->
<g stroke="#1c5570" stroke-width="13" fill="none" stroke-linecap="round">
<path d="M155 280Q140 315 152 345"/>
<path d="M250 280Q268 315 255 345"/>
</g>

<!-- aletas del lomo -->
<g fill="#f28f79" stroke="#c9606a" stroke-width="2">
<path d="M130 205Q115 150 150 140Q165 165 165 190Z"/>
<path d="M165 188Q165 120 205 112Q212 150 205 180Z"/>
<path d="M208 180Q225 135 255 142Q250 170 240 188Z"/>
</g>

<ellipse cx="195" cy="245" rx="95" ry="70" fill="url(#cuerpo)"/>
<ellipse cx="205" cy="280" rx="58" ry="27" fill="#c9f2dc" opacity=".55"/>
<g fill="#f6d77a" opacity=".8">
<circle cx="140" cy="225" r="9"/><circle cx="162" cy="250" r="5"/><circle cx="135" cy="255" r="4"/><circle cx="175" cy="215" r="6"/>
</g>

<!-- patas delanteras -->
<g stroke="#2f9c9a" stroke-width="15" fill="none" stroke-linecap="round">
<path d="M180 300Q172 325 180 350h12"/>
<path d="M225 300Q235 325 227 350h12"/>
</g>

<!-- orejas -->
<path d="M232 165Q190 130 196 90Q240 110 263 148Z" fill="#2f9c9a"/>
<path d="M232 153Q208 130 208 108Q236 124 250 147Z" fill="#f28f79"/>
<path d="M320 158Q360 140 382 105Q340 105 302 140Z" fill="#2f9c9a"/>

<!-- cabeza -->
<circle cx="277" cy="200" r="62" fill="url(#cuerpo)"/>

<!-- antena con farol -->
<path d="M280 140C275 80 340 55 355 95" fill="none" stroke="#8fe3cf" stroke-width="4" stroke-linecap="round"/>
<circle cx="355" cy="105" r="36" fill="url(#luz)"/>
<circle cx="355" cy="103" r="10" fill="#fff3b0"/>

<!-- ojos -->
<g fill="#fff">
<ellipse cx="260" cy="190" rx="18" ry="21"/>
<ellipse cx="306" cy="190" rx="15" ry="19"/>
<circle cx="283" cy="160" r="9"/>
</g>
<g fill="#1a1433">
<circle cx="265" cy="193" r="12"/><circle cx="309" cy="193" r="10"/><circle cx="285" cy="161" r="5"/>
</g>
<g fill="#fff">
<circle cx="269" cy="187" r="4"/><circle cx="312" cy="187" r="3.5"/><circle cx="287" cy="159" r="1.8"/>
</g>

<!-- hocico y boca -->
<ellipse cx="292" cy="228" rx="30" ry="20" fill="#c9f2dc"/>
<path d="M285 218q7-5 14 0q-7 9-14 0Z" fill="#1c5570"/>
<path d="M276 231q8 10 16 0q8 10 16 0" fill="none" stroke="#1c5570" stroke-width="2.5" stroke-linecap="round"/>
<g fill="#f28f79" opacity=".6">
<ellipse cx="244" cy="221" rx="11" ry="7"/><ellipse cx="329" cy="217" rx="7" ry="6"/>
</g>
</svg>
```