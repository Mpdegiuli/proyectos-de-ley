<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#0f2340"/><stop offset=".55" stop-color="#274b73"/><stop offset="1" stop-color="#6b8fae"/>
</linearGradient>
<linearGradient id="body" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#7be0b8"/><stop offset=".5" stop-color="#2fb68f"/><stop offset="1" stop-color="#177a68"/>
</linearGradient>
<linearGradient id="belly" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#eafff2"/><stop offset="1" stop-color="#b7ecd0"/>
</linearGradient>
<radialGradient id="orb" cx=".35" cy=".35" r=".8">
<stop offset="0" stop-color="#fffbe6"/><stop offset=".45" stop-color="#ffe66d"/><stop offset="1" stop-color="#ff9d2e"/>
</radialGradient>
<linearGradient id="crystal" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#e8fbff"/><stop offset=".5" stop-color="#7ee7ff"/><stop offset="1" stop-color="#3aa0ff"/>
</linearGradient>
<linearGradient id="wing" x1="0" y1="0" x2="0" y2="1">
<stop offset="0" stop-color="#c9f6ff" stop-opacity=".95"/><stop offset="1" stop-color="#7fc8ff" stop-opacity=".55"/>
</linearGradient>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
<feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
</defs>

<rect width="400" height="400" fill="url(#sky)"/>
<g fill="#ffffff">
<circle cx="42" cy="48" r="2.2"/><circle cx="92" cy="28" r="1.5" opacity=".7"/><circle cx="148" cy="52" r="2" opacity=".8"/><circle cx="232" cy="32" r="1.6"/><circle cx="282" cy="52" r="2.2" opacity=".8"/><circle cx="368" cy="118" r="1.6"/><circle cx="28" cy="122" r="1.4" opacity=".7"/><circle cx="356" cy="28" r="1.4"/><circle cx="185" cy="18" r="1.4" opacity=".8"/>
<path d="M72 92 l2 5 5 2-5 2-2 5-2-5-5-2 5-2z" opacity=".9"/><path d="M318 96 l1.6 4 4 1.6-4 1.6-1.6 4-1.6-4-4-1.6 4-1.6z" opacity=".8"/>
</g>
<circle cx="334" cy="62" r="30" fill="#ffeeb0"/>
<circle cx="334" cy="62" r="30" fill="none" stroke="#fff3b0" stroke-opacity=".4" stroke-width="8"/>
<circle cx="324" cy="54" r="5" fill="#e8d58a"/><circle cx="344" cy="70" r="4" fill="#e8d58a"/>

<ellipse cx="200" cy="356" rx="145" ry="20" fill="#123a2e" opacity=".35"/>
<ellipse cx="200" cy="352" rx="138" ry="16" fill="#2e6b4f"/>
<ellipse cx="200" cy="350" rx="100" ry="11" fill="#4aa874"/>

<!-- WINGS -->
<path d="M202 188 C132 122 86 128 48 52 C84 62 104 74 126 58 C132 96 150 128 192 162 Z" fill="url(#wing)" stroke="#dff7ff" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M126 58 C118 96 140 128 178 156" fill="none" stroke="#eafcff" stroke-width="2" opacity=".7"/>
<path d="M198 188 C268 122 314 128 352 52 C316 62 296 74 274 58 C268 96 250 128 208 162 Z" fill="url(#wing)" stroke="#dff7ff" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M274 58 C282 96 260 128 222 156" fill="none" stroke="#eafcff" stroke-width="2" opacity=".7"/>

<!-- TAIL -->
<path d="M268 232 C308 228 332 206 330 176 C356 188 360 224 336 240 C312 255 286 254 268 240" fill="#2fb68f" stroke="#177a68" stroke-width="2.5" stroke-linejoin="round"/>
<path d="M330 176 L358 156 L344 184 L356 196 L332 188 Z" fill="#7ee7ff" stroke="#2a8bc2" stroke-width="2" stroke-linejoin="round"/>
<path d="M286 232 C292 246 288 258 278 266" fill="none" stroke="#c8f6dd" stroke-width="3" stroke-linecap="round"/>

<!-- LEGS -->
<g stroke="#177a68" stroke-width="15" stroke-linecap="round" fill="none">
<path d="M158 276 C150 306 144 324 142 342"/><path d="M192 288 C190 314 190 328 191 344"/><path d="M232 288 C234 314 236 328 237 344"/><path d="M258 264 C268 292 274 320 278 338"/>
</g>
<g fill="#0f5a4a">
<path d="M128 342 L156 342 L150 352 L136 352 L132 354 L130 347 Z"/><path d="M177 344 L205 344 L199 353 L186 353 L182 355 L180 348 Z"/><path d="M223 344 L251 344 L245 353 L232 353 L228 355 L226 348 Z"/><path d="M264 338 L292 338 L286 347 L273 347 L269 349 L267 342 Z"/>
</g>

<!-- NECK -->
<path d="M168 196 C146 164 142 140 124 118" fill="none" stroke="#177a68" stroke-width="31" stroke-linecap="round"/>
<path d="M168 196 C146 164 142 140 124 118" fill="none" stroke="#2fb68f" stroke-width="23" stroke-linecap="round"/>
<path d="M158 172 C168 178 170 188 166 196 M150 150 C160 154 163 162 161 170" fill="none" stroke="#c8f6dd" stroke-width="3" stroke-linecap="round"/>

<!-- BODY -->
<g transform="rotate(-8 200 230)">
<ellipse cx="200" cy="230" rx="80" ry="57" fill="url(#body)" stroke="#0f5a4a" stroke-width="2.5"/>
<ellipse cx="200" cy="246" rx="51" ry="34" fill="url(#belly)" opacity=".95"/>
<path d="M170 255 q8 5 16 0 M196 262 q8 5 16 0 M222 254 q8 5 16 0" fill="none" stroke="#8fd8b8" stroke-width="2.5" stroke-linecap="round"/>
</g>
<g fill="#0f6b58" opacity=".55">
<circle cx="164" cy="206" r="7"/><circle cx="188" cy="192" r="5"/><circle cx="216" cy="204" r="8"/><circle cx="240" cy="218" r="5"/><circle cx="154" cy="228" r="5"/><circle cx="252" cy="238" r="6"/>
</g>
<!-- DORSAL CRYSTALS -->
<path d="M164 182 L176 148 L188 180 Z" fill="url(#crystal)" stroke="#2a8bc2" stroke-width="2" stroke-linejoin="round"/>
<path d="M192 178 L204 138 L216 176 Z" fill="url(#crystal)" stroke="#2a8bc2" stroke-width="2" stroke-linejoin="round"/>
<path d="M220 182 L232 150 L244 184 Z" fill="url(#crystal)" stroke="#2a8bc2" stroke-width="2" stroke-linejoin="round"/>

<!-- FRONT ARMS -->
<path d="M172 222 C144 232 122 252 112 272" fill="none" stroke="#177a68" stroke-width="14" stroke-linecap="round"/>
<path d="M172 222 C144 232 122 252 112 272" fill="none" stroke="#2fb68f" stroke-width="9" stroke-linecap="round"/>
<path d="M226 250 C248 262 262 276 268 292" fill="none" stroke="#177a68" stroke-width="13" stroke-linecap="round"/>
<path d="M226 250 C248 262 262 276 268 292" fill="none" stroke="#2fb68f" stroke-width="8" stroke-linecap="round"/>
<path d="M108 270 l-12 6 10 4 1 8 7-8 8 2-4-12z" fill="#0f5a4a"/>
<path d="M268 292 l12 3-6 8-2 8-7-7-8 1 4-13z" fill="#0f5a4a"/>

<!-- ORB -->
<circle cx="102" cy="282" r="17" fill="url(#orb)" filter="url(#glow)" stroke="#ffcf4d" stroke-width="2"/>
<circle cx="96" cy="276" r="4" fill="#ffffff" opacity=".9"/>
<path d="M102 264 C96 256 102 248 108 240 M102 300 C96 308 102 316 108 324" fill="none" stroke="#ffe66d" stroke-width="2" stroke-linecap="round" opacity=".8"/>

<!-- HEAD -->
<path d="M140 82 C158 70 176 74 184 88 C172 96 152 94 140 82 Z" fill="#7ee7ff" stroke="#2a8bc2" stroke-width="2" stroke-linejoin="round"/>
<ellipse cx="120" cy="112" rx="40" ry="31" transform="rotate(-18 120 112)" fill="#3dd3a6" stroke="#0f5a4a" stroke-width="2.5"/>
<ellipse cx="88" cy="126" rx="24" ry="17" transform="rotate(-18 88 126)" fill="#b7ecd0" stroke="#0f5a4a" stroke-width="2"/>
<path d="M76 130 q10 7 22 3 M78 138 q8 5 18 2" fill="none" stroke="#7bbfa3" stroke-width="2.5" stroke-linecap="round"/>
<path d="M88 126 L72 130 M88 126 L74 122" stroke="#ff9d76" stroke-width="3" stroke-linecap="round"/>
<circle cx="66" cy="130" r="3" fill="#ff8a5c"/>
<!-- crystal antlers -->
<path d="M108 86 L96 52 L104 56 L110 36 L116 58 L128 44 L124 68 L136 62 L126 88 Z" fill="url(#crystal)" stroke="#2a8bc2" stroke-width="2" stroke-linejoin="round"/>
<path d="M134 84 L150 48 L142 56 L152 32 L158 54 L172 42 L166 66 L178 60 L162 86 Z" fill="url(#crystal)" stroke="#2a8bc2" stroke-width="2" stroke-linejoin="round"/>
<!-- three eyes -->
<circle cx="112" cy="106" r="10" fill="#ffffff" stroke="#0f3a2e" stroke-width="2"/>
<circle cx="114" cy="107" r="5.5" fill="#12262b"/><circle cx="116" cy="104" r="2" fill="#ffffff"/>
<circle cx="138" cy="98" r="8" fill="#ffffff" stroke="#0f3a2e" stroke-width="2"/>
<circle cx="139" cy="99" r="4.2" fill="#12262b"/><circle cx="141" cy="97" r="1.6" fill="#ffffff"/>
<circle cx="126" cy="86" r="5" fill="#ffe66d" stroke="#d99a00" stroke-width="1.5" filter="url(#glow)"/>
<path d="M98 122 q8 6 16 2 M130 112 q8 5 15 1" fill="none" stroke="#0f5a4a" stroke-width="2" stroke-linecap="round" opacity=".5"/>

<!-- small sprout / star whiskers -->
<path d="M84 106 C68 98 56 102 48 94 M86 132 C70 138 58 136 50 142" fill="none" stroke="#ffe66d" stroke-width="2" stroke-linecap="round"/>
<circle cx="47" cy="93" r="3" fill="#ffe66d"/><circle cx="49" cy="143" r="3" fill="#ffe66d"/>

<text x="200" y="388" text-anchor="middle" font-family="Georgia, serif" font-size="17" letter-spacing="5" fill="#dff7ff">ZORBLAX</text>
<text x="200" y="400" text-anchor="middle" font-family="sans-serif" font-size="0">invented animal</text>
</svg>