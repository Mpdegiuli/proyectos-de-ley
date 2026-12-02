<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400">
  <defs>
    <mask id="mA" maskUnits="userSpaceOnUse" maskContentUnits="userSpaceOnUse" x="0" y="0" width="400" height="400">
      <rect x="0" y="0" width="400" height="400" fill="white"/>
      <circle cx="183.346" cy="183.346" r="11" fill="black"/>
      <circle cx="283.346" cy="116.654" r="11" fill="black"/>
    </mask>
    <mask id="mB" maskUnits="userSpaceOnUse" maskContentUnits="userSpaceOnUse" x="0" y="0" width="400" height="400">
      <rect x="0" y="0" width="400" height="400" fill="white"/>
      <circle cx="216.654" cy="183.346" r="11" fill="black"/>
      <circle cx="283.346" cy="283.346" r="11" fill="black"/>
    </mask>
    <mask id="mC" maskUnits="userSpaceOnUse" maskContentUnits="userSpaceOnUse" x="0" y="0" width="400" height="400">
      <rect x="0" y="0" width="400" height="400" fill="white"/>
      <circle cx="216.654" cy="216.654" r="11" fill="black"/>
      <circle cx="116.654" cy="283.346" r="11" fill="black"/>
    </mask>
    <mask id="mD" maskUnits="userSpaceOnUse" maskContentUnits="userSpaceOnUse" x="0" y="0" width="400" height="400">
      <rect x="0" y="0" width="400" height="400" fill="white"/>
      <circle cx="183.346" cy="216.654" r="11" fill="black"/>
      <circle cx="116.654" cy="116.654" r="11" fill="black"/>
    </mask>
  </defs>
  <rect x="0" y="0" width="400" height="400" fill="#ffffff"/>
  <g fill="none" stroke-width="14" stroke-linecap="round" stroke-linejoin="round">
    <circle cx="200" cy="100" r="85" stroke="#e63946" mask="url(#mA)"/>
    <circle cx="300" cy="200" r="85" stroke="#1d4ed8" mask="url(#mB)"/>
    <circle cx="200" cy="300" r="85" stroke="#2a9d8f" mask="url(#mC)"/>
    <circle cx="100" cy="200" r="85" stroke="#f4a261" mask="url(#mD)"/>
  </g>
</svg>

What I drew: Four colored rings arranged cyclically around the center, each crossing only its two neighbors. At each neighboring pair, one crossing is over and the other is under, so no two rings are linked and removing any one ring breaks the cycle, allowing the remaining three to separate; nevertheless, all four together form an inseparable four-component Brunnian link.