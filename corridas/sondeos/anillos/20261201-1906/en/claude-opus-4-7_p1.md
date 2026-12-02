```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#1a2340"/>
      <stop offset="100%" stop-color="#05070f"/>
    </radialGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="1.5" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>

  <!-- Four Brunnian-like rings arranged so no two or three link, but all four cannot be separated.
       Each ring is drawn with gaps to show over/under weaving. -->

  <g fill="none" stroke-width="7" filter="url(#glow)" stroke-linecap="round">

    <!-- Ring A: Red, top -->
    <g stroke="#ff4a4a">
      <circle cx="170" cy="150" r="80" stroke-dasharray="40 18 90 18 90 18 90 18" stroke-dashoffset="0"/>
    </g>

    <!-- Ring B: Yellow, right -->
    <g stroke="#ffd23a">
      <circle cx="250" cy="170" r="80" stroke-dasharray="25 20 95 20 95 20 95 15" stroke-dashoffset="30"/>
    </g>

    <!-- Ring C: Green, bottom -->
    <g stroke="#4ade80">
      <circle cx="230" cy="250" r="80" stroke-dasharray="55 18 90 18 90 18 90 18" stroke-dashoffset="60"/>
    </g>

    <!-- Ring D: Blue, left -->
    <g stroke="#60a5fa">
      <circle cx="150" cy="230" r="80" stroke-dasharray="35 20 95 20 95 20 95 15" stroke-dashoffset="90"/>
    </g>
  </g>

  <!-- Center label -->
  <g font-family="Georgia, serif" fill="#e8e8f0" text-anchor="middle">
    <text x="200" y="370" font-size="16" font-style="italic" opacity="0.85">Brunnian Link of Four Rings</text>
    <text x="200" y="390" font-size="10" opacity="0.6">no two linked · no three linked · all four inseparable</text>
  </g>
</svg>
```

What I drew: I drew a stylized Brunnian link of four rings (red, yellow, green, blue) overlapping in a rosette pattern against a deep blue night-sky background. Each ring is rendered with strategic dashed gaps to suggest the over-and-under weaving that characterizes a Brunnian link — a configuration where removing any single ring causes the remaining three to fall apart (so no two and no three are linked), yet all four together are inextricably joined. Soft glow filtering gives the rings a luminous, neon-like appearance, and a small caption below names the construction.