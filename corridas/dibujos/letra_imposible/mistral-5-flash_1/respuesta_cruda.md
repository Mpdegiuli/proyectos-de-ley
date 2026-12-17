<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <path id="left" d="M200 66L82 330"/>
    <path id="right" d="M200 66L318 330"/>
    <path id="bar" d="M106 250H294"/>
    <clipPath id="leftJoint">
      <circle cx="116" cy="250" r="45"/>
    </clipPath>
    <clipPath id="rightJoint">
      <circle cx="284" cy="250" r="45"/>
    </clipPath>
    <filter id="shadow" x="-30%" y="-30%" width="160%" height="170%">
      <feDropShadow dx="0" dy="7" stdDeviation="6" flood-color="#17242b" flood-opacity=".16"/>
    </filter>
    <style>
      .cut{fill:none;stroke:#f5f1e8;stroke-width:50;stroke-linecap:round;stroke-linejoin:round}
      .ink{fill:none;stroke:#17242b;stroke-width:34;stroke-linecap:round;stroke-linejoin:round}
      .barCut{fill:none;stroke:#f5f1e8;stroke-width:48;stroke-linecap:round}
      .colour{fill:none;stroke:#d95f43;stroke-width:32;stroke-linecap:round}
    </style>
  </defs>
  <rect width="400" height="400" fill="#f5f1e8"/>
  <g filter="url(#shadow)">
    <use href="#right" class="cut"/>
    <use href="#right" class="ink"/>
    <use href="#bar" class="barCut"/>
    <use href="#bar" class="colour"/>
    <use href="#left" class="cut"/>
    <use href="#left" class="ink"/>
    <g clip-path="url(#rightJoint)">
      <use href="#right" class="cut"/>
      <use href="#right" class="ink"/>
    </g>
    <g clip-path="url(#leftJoint)">
      <use href="#bar" class="barCut"/>
      <use href="#bar" class="colour"/>
    </g>
  </g>
</svg>