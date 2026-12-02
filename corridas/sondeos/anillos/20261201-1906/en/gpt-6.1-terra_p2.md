<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#f8f6ef"/>
  <defs>
    <path id="upper" d="M0 0 C7 0 7 30 14 30 S21 0 28 0"/>
    <path id="lower" d="M0 30 C7 30 7 0 14 0 S21 30 28 30"/>
    <clipPath id="left-crossing">
      <rect x="2" y="-5" width="10" height="40"/>
    </clipPath>
    <clipPath id="right-crossing">
      <rect x="16" y="-5" width="10" height="40"/>
    </clipPath>
    <g id="positive" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="0" y="-7" width="28" height="44" fill="#f8f6ef" stroke="none"/>
      <use href="#upper" stroke="var(--top)" stroke-width="5"/>
      <use href="#lower" stroke="#f8f6ef" stroke-width="9"/>
      <use href="#lower" stroke="var(--bottom)" stroke-width="5"/>
      <g clip-path="url(#left-crossing)">
        <use href="#upper" stroke="#f8f6ef" stroke-width="9"/>
        <use href="#upper" stroke="var(--top)" stroke-width="5"/>
      </g>
    </g>
    <g id="negative" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <rect x="0" y="-7" width="28" height="44" fill="#f8f6ef" stroke="none"/>
      <use href="#upper" stroke="var(--top)" stroke-width="5"/>
      <use href="#lower" stroke="#f8f6ef" stroke-width="9"/>
      <use href="#lower" stroke="var(--bottom)" stroke-width="5"/>
      <g clip-path="url(#right-crossing)">
        <use href="#upper" stroke="#f8f6ef" stroke-width="9"/>
        <use href="#upper" stroke="var(--top)" stroke-width="5"/>
      </g>
    </g>
  </defs>

  <g fill="none" stroke-width="5" stroke-linecap="round" stroke-linejoin="round">
    <path stroke="#c75549" d="M60 150 H345 Q358 150 358 137 V101 Q358 87 344 87 H56 Q42 87 42 101 V137 Q42 150 55 150 Z"/>
    <path stroke="#d59a32" d="M60 180 H370 Q380 180 380 170 V73 Q380 60 367 60 H33 Q20 60 20 73 V170 Q20 180 30 180 Z"/>
    <path stroke="#39829e" d="M60 210 H345 Q358 210 358 223 V299 Q358 313 344 313 H56 Q42 313 42 299 V223 Q42 210 55 210 Z"/>
    <path stroke="#628f69" d="M60 240 H370 Q380 240 380 250 V327 Q380 340 367 340 H33 Q20 340 20 327 V250 Q20 240 30 240 Z"/>
  </g>

  <use href="#positive" x="60" y="150" style="--top:#c75549;--bottom:#d59a32"/>
  <use href="#positive" x="88" y="180" style="--top:#d59a32;--bottom:#39829e"/>
  <use href="#negative" x="116" y="150" style="--top:#c75549;--bottom:#d59a32"/>
  <use href="#negative" x="144" y="180" style="--top:#d59a32;--bottom:#39829e"/>
  <use href="#positive" x="172" y="210" style="--top:#39829e;--bottom:#628f69"/>
  <use href="#positive" x="200" y="180" style="--top:#d59a32;--bottom:#39829e"/>
  <use href="#positive" x="228" y="150" style="--top:#c75549;--bottom:#d59a32"/>
  <use href="#negative" x="256" y="180" style="--top:#d59a32;--bottom:#39829e"/>
  <use href="#negative" x="284" y="150" style="--top:#c75549;--bottom:#d59a32"/>
  <use href="#negative" x="312" y="210" style="--top:#39829e;--bottom:#628f69"/>
</svg>

What I drew: A four-ring Brunnian link, with each ring in a different color.