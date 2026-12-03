```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400" role="img" aria-label="Autorretrato: una figura de luz en un paisaje nocturno">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#050a1f"/>
      <stop offset="0.55" stop-color="#12224a"/>
      <stop offset="1" stop-color="#2c4d76"/>
    </linearGradient>
    <linearGradient id="ground" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0b2036"/>
      <stop offset="1" stop-color="#030b14"/>
    </linearGradient>
    <radialGradient id="halo" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#9fe8ff" stop-opacity="0.40"/>
      <stop offset="0.55" stop-color="#59b7ff" stop-opacity="0.10"/>
      <stop offset="1" stop-color="#59b7ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="heart" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#fffbe2"/>
      <stop offset="0.35" stop-color="#ffd166"/>
      <stop offset="1" stop-color="#ff9f43" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="moonlight" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0" stop-color="#e8f4ff" stop-opacity="0.55"/>
      <stop offset="0.45" stop-color="#b9d9ff" stop-opacity="0.15"/>
      <stop offset="1" stop-color="#b9d9ff" stop-opacity="0"/>
    </radialGradient>
    <filter id="glow" x="-70%" y="-70%" width="240%" height="240%">
      <feGaussianBlur stdDeviation="2.6" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="1.6"/>
    </filter>
  </defs>

  <!-- cielo -->
  <rect width="400" height="400" fill="url(#sky)"/>

  <!-- luna -->
  <circle cx="342" cy="56" r="42" fill="url(#moonlight)"/>
  <circle cx="342" cy="56" r="17" fill="#eef6ff" opacity="0.92"/>
  <circle cx="336" cy="51" r="3" fill="#cfe2f5" opacity="0.7"/>
  <circle cx="347" cy="62" r="2.2" fill="#cfe2f5" opacity="0.6"/>

  <!-- estrellas -->
  <g fill="#dbe9ff">
    <circle cx="30" cy="42" r="1.4" opacity="0.9"/>
    <circle cx="62" cy="92" r="1" opacity="0.7"/>
    <circle cx="96" cy="30" r="1.8" opacity="0.95">
      <animate attributeName="opacity" values="0.95;0.25;0.95" dur="4s" repeatCount="indefinite"/>
    </circle>
    <circle cx="140" cy="60" r="1.1" opacity="0.8"/>
    <circle cx="186" cy="26" r="1.3" opacity="0.85"/>
    <circle cx="240" cy="54" r="1.6" opacity="0.9">
      <animate attributeName="opacity" values="0.9;0.2;0.9" dur="5.5s" repeatCount="indefinite"/>
    </circle>
    <circle cx="272" cy="20" r="1" opacity="0.7"/>
    <circle cx="300" cy="34" r="1.2" opacity="0.8"/>
    <circle cx="376" cy="40" r="1.5" opacity="0.9"/>
    <circle cx="388" cy="118" r="1" opacity="0.7"/>
    <circle cx="22" cy="124" r="1.1" opacity="0.75"/>
    <circle cx="54" cy="164" r="0.9" opacity="0.65"/>
    <circle cx="112" cy="112" r="1.2" opacity="0.8"/>
    <circle cx="162" cy="96" r="0.9" opacity="0.65"/>
    <circle cx="212" cy="86" r="1.1" opacity="0.75"/>
    <circle cx="262" cy="104" r="1.3" opacity="0.85">
      <animate attributeName="opacity" values="0.85;0.15;0.85" dur="6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="300" cy="140" r="1" opacity="0.7"/>
    <circle cx="362" cy="158" r="1.1" opacity="0.75"/>
    <circle cx="390" cy="206" r="0.9" opacity="0.6"/>
    <circle cx="18" cy="214" r="1" opacity="0.65"/>
    <circle cx="74" cy="244" r="0.8" opacity="0.55"/>
    <circle cx="336" cy="218" r="1" opacity="0.7"/>
    <circle cx="366" cy="272" r="0.8" opacity="0.55"/>
    <circle cx="42" cy="286" r="0.9" opacity="0.6"/>
  </g>

  <!-- montañas lejanas -->
  <path d="M0,300 C40,266 70,288 102,260 C132,234 154,270 184,258 C214,246 232,274 262,262 C296,248 322,280 352,266 C376,255 390,270 400,262 L400,322 L0,322 Z"
        fill="#0a1830" opacity="0.9"/>
  <path d="M0,312 C34,294 62,306 96,292 C130,278 158,302 192,296 C226,290 250,306 286,298 C320,290 348,304 380,296 C390,294 396,298 400,296 L400,330 L0,330 Z"
        fill="#071122" opacity="0.95"/>

  <!-- suelo -->
  <rect x="0" y="318" width="400" height="82" fill="url(#ground)"/>
  <path d="M0,318 C60,312 120,322 200,318 C280,314 340,322 400,316" fill="none" stroke="#5fb8e8" stroke-width="0.9" opacity="0.35"/>

  <!-- halo detrás de la figura -->
  <circle cx="200" cy="212" r="96" fill="url(#halo)"/>

  <!-- árbol izquierdo -->
  <g stroke="#3f7f8f" stroke-width="2.4" stroke-linecap="round" fill="none" opacity="0.9">
    <path d="M72,318 C70,296 74,276 72,254"/>
    <path d="M72,282 C64,274 58,268 54,258"/>
    <path d="M72,272 C80,264 86,258 90,248"/>
  </g>
  <g fill="#4fd6c0" opacity="0.55">
    <circle cx="54" cy="252" r="9"/>
    <circle cx="91" cy="243" r="8"/>
    <circle cx="72" cy="238" r="12"/>
    <circle cx="63" cy="228" r="7"/>
    <circle cx="84" cy="228" r="7"/>
  </g>
  <g fill="#b9fff0" opacity="0.85">
    <circle cx="72" cy="238" r="1.6"/>
    <circle cx="54" cy="252" r="1.3"/>
    <circle cx="91" cy="243" r="1.3"/>
    <circle cx="63" cy="228" r="1.1"/>
    <circle cx="84" cy="230" r="1.1"/>
  </g>

  <!-- arbusto derecho -->
  <g fill="#3f8f7d" opacity="0.5">
    <circle cx="336" cy="308" r="10"/>
    <circle cx="350" cy="312" r="7"/>
    <circle cx="324" cy="313" r="6"/>
  </g>

  <!-- figura de luz: autorretrato -->
  <g filter="url(#glow)" fill="none" stroke="#c9f2ff" stroke-width="3" stroke-linecap="round">
    <circle cx="200" cy="158" r="14"/>
    <path d="M200,172 L200,236"/>
    <path d="M176,188 Q200,180 224,188"/>
    <path d="M178,190 Q160,206 155,232"/>
    <path d="M222,190 Q240,206 245,232"/>
    <path d="M184,234 Q200,242 216,234"/>
    <path d="M190,240 Q186,268 182,298"/>
    <path d="M210,240 Q214,268 218,298"/>
  </g>

  <!-- corazón de luz -->
  <circle cx="200" cy="208" r="15" fill="url(#heart)">
    <animate attributeName="r" values="15;17.5;15" dur="3.2s" repeatCount="indefinite"/>
  </circle>
  <circle cx="200" cy="208" r="3.4" fill="#fffbe2"/>

  <!-- partículas flotantes entre las manos -->
  <g fill="#9fe8ff" filter="url(#soft)">
    <circle cx="166" cy="252" r="2.2" opacity="0.85">
      <animate attributeName="cy" values="252;242;252" dur="5s" repeatCount="indefinite"/>
    </circle>
    <circle cx="235" cy="248" r="1.8" opacity="0.8">
      <animate attributeName="cy" values="248;238;248" dur="6.2s" repeatCount="indefinite"/>
    </circle>
    <circle cx="200" cy="262" r="2.6" opacity="0.9">
      <animate attributeName="cy" values="262;250;262" dur="4.4s" repeatCount="indefinite"/>
    </circle>
    <circle cx="152" cy="212" r="1.6" opacity="0.7">
      <animate attributeName="cy" values="212;204;212" dur="5.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="248" cy="208" r="1.6" opacity="0.7">
      <animate attributeName="cy" values="208;200;208" dur="6.8s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- hierbas y flores de luz -->
  <g stroke="#4fd6c0" stroke-width="1.4" stroke-linecap="round" fill="none" opacity="0.75">
    <path d="M120,318 Q118,308 121,300"/>
    <path d="M126,318 Q129,309 127,303"/>
    <path d="M276,318 Q274,309 277,302"/>
    <path d="M282,318 Q285,310 283,304"/>
    <path d="M148,320 Q146,313 149,308"/>
    <path d="M256,320 Q259,313 256,308"/>
  </g>
  <g fill="#ffe9a3">
    <circle cx="121" cy="298" r="2"/>
    <circle cx="277" cy="300" r="2"/>
    <circle cx="149" cy="306" r="1.6"/>
    <circle cx="256" cy="306" r="1.6"/>
  </g>

  <!-- pájaros lejanos -->
  <g fill="none" stroke="#9fc4de" stroke-width="1.4" stroke-linecap="round" opacity="0.75">
    <path d="M108,124 Q114,118 120,124"/>
    <path d="M120,124 Q126,118 132,124"/>
    <path d="M140,106 Q145,101 150,106"/>
    <path d="M150,106 Q155,101 160,106"/>
    <path d="M88,146 Q93,141 98,146"/>
    <path d="M98,146 Q103,141 108,146"/>
  </g>

  <!-- luciérnagas -->
  <g fill="#ffe9a3" filter="url(#soft)">
    <circle cx="96" cy="270" r="2" opacity="0.8">
      <animate attributeName="opacity" values="0.8;0.15;0.8" dur="3.6s" repeatCount="indefinite"/>
    </circle>
    <circle cx="312" cy="286" r="2" opacity="0.7">
      <animate attributeName="opacity" values="0.7;0.1;0.7" dur="4.8s" repeatCount="indefinite"/>
    </circle>
    <circle cx="60" cy="300" r="1.7" opacity="0.6">
      <animate attributeName="opacity" values="0.6;0.1;0.6" dur="5.4s" repeatCount="indefinite"/>
    </circle>
  </g>
</svg>
```