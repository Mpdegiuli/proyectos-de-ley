<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <title>Four rings, inseparable only together</title>
  <desc>A four-component Brunnian link. Every proper subset is an unlink. Gaps indicate which strand passes underneath at each crossing.</desc>
  <defs>
    <g id="over-right">
      <path d="M12 4L33 11" fill="none" stroke="#faf8f2" stroke-width="10" stroke-linecap="butt"/>
      <path d="M0 0L45 15" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    </g>
    <g id="over-left">
      <path d="M33 4L12 11" fill="none" stroke="#faf8f2" stroke-width="10" stroke-linecap="butt"/>
      <path d="M45 0L0 15" fill="none" stroke="currentColor" stroke-width="4.5" stroke-linecap="round"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="#faf8f2"/>

  <g transform="translate(-20 0)" fill="none" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">
    <path stroke="#2563a6" d="
      M85 50
      L130 65 L85 80 V110
      L130 125 L85 140 V230
      L130 245 L85 260 V290
      L130 305 L85 320 V350
      V370 Q85 385 100 385
      H335 Q355 385 355 365
      V35 Q355 15 335 15
      H100 Q85 15 85 30 Z"/>

    <path stroke="#d57528" d="
      M130 50
      L85 65 L130 80
      L175 95 L130 110
      L85 125 L130 140
      L175 155 L130 170 V200
      L175 215 L130 230
      L85 245 L130 260
      L175 275 L130 290
      L85 305 L130 320 V350
      V357 Q130 370 143 370
      H310 Q330 370 330 350
      V50 Q330 30 310 30
      H143 Q130 30 130 43 Z"/>

    <path stroke="#8b4b94" d="
      M175 50 V80
      L130 95 L175 110 V140
      L130 155 L175 170
      L220 185 L175 200
      L130 215 L175 230 V260
      L130 275 L175 290 V320
      L220 335 L175 350
      Q175 360 185 360
      H280 Q300 360 300 340
      V60 Q300 40 280 40
      H185 Q175 40 175 50 Z"/>

    <path stroke="#198878" d="
      M220 50 V170
      L175 185 L220 200 V320
      L175 335 L220 350
      H250 Q275 350 275 325
      V75 Q275 50 250 50 Z"/>

    <use href="#over-right" x="85" y="50" color="#2563a6"/>
    <use href="#over-right" x="85" y="65" color="#d57528"/>
    <use href="#over-right" x="130" y="80" color="#d57528"/>
    <use href="#over-right" x="130" y="95" color="#8b4b94"/>
    <use href="#over-left" x="85" y="110" color="#d57528"/>
    <use href="#over-left" x="85" y="125" color="#2563a6"/>
    <use href="#over-left" x="130" y="140" color="#8b4b94"/>
    <use href="#over-left" x="130" y="155" color="#d57528"/>
    <use href="#over-right" x="175" y="170" color="#8b4b94"/>
    <use href="#over-right" x="175" y="185" color="#198878"/>
    <use href="#over-right" x="130" y="200" color="#d57528"/>
    <use href="#over-right" x="130" y="215" color="#8b4b94"/>
    <use href="#over-right" x="85" y="230" color="#2563a6"/>
    <use href="#over-right" x="85" y="245" color="#d57528"/>
    <use href="#over-left" x="130" y="260" color="#8b4b94"/>
    <use href="#over-left" x="130" y="275" color="#d57528"/>
    <use href="#over-left" x="85" y="290" color="#d57528"/>
    <use href="#over-left" x="85" y="305" color="#2563a6"/>
    <use href="#over-left" x="175" y="320" color="#198878"/>
    <use href="#over-left" x="175" y="335" color="#8b4b94"/>
  </g>
</svg>

What I drew: A four-ring **Brunnian link**: all four rings together are inseparable, but removing any one leaves three completely unlinkable rings. Every pair is likewise unlinked. The colors identify the rings, and the gaps mark undercrossings.