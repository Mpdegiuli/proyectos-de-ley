```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#f4f1e8"/>
  <text x="200" y="30" font-family="serif" font-size="18" text-anchor="middle" fill="#333">Brunnian Link — 4 Rings</text>

  <defs>
    <clipPath id="c1"><rect x="0" y="0" width="400" height="400"/></clipPath>
  </defs>

  <!-- Each ring is an ellipse. We stagger over/under crossings so that
       no two rings are directly linked, but all four together are locked.
       Over/under is faked by drawing gaps (white strokes) where a ring
       passes under another. -->

  <!-- RING 1 : red, horizontal-ish, left -->
  <!-- RING 2 : blue, vertical, upper -->
  <!-- RING 3 : green, horizontal-ish, right -->
  <!-- RING 4 : orange, vertical, lower -->

  <g stroke-width="10" fill="none">

    <!-- Base full rings (solid colors) -->
    <ellipse cx="160" cy="170" rx="90" ry="45" stroke="#c0392b"/>
    <ellipse cx="200" cy="140" rx="45" ry="90" stroke="#2980b9"/>
    <ellipse cx="240" cy="230" rx="90" ry="45" stroke="#27ae60"/>
    <ellipse cx="200" cy="260" rx="45" ry="90" stroke="#e67e22"/>

    <!-- Now redraw the "over" arcs to create the interlace illusion -->

    <!-- Red over blue (top-left crossing) -->
    <path d="M 95 140 A 90 45 0 0 1 160 125" stroke="#c0392b"/>
    <!-- Blue over green -->
    <path d="M 165 90 A 45 90 0 0 1 200 50" stroke="#2980b9"/>
    <path d="M 200 50 A 45 90 0 0 1 240 110" stroke="#2980b9"/>
    <!-- Green over orange -->
    <path d="M 305 200 A 90 45 0 0 1 330 230" stroke="#27ae60"/>
    <!-- Orange over red (bottom crossing) -->
    <path d="M 160 310 A 45 90 0 0 1 200 350" stroke="#e67e22"/>
    <path d="M 200 350 A 45 90 0 0 1 240 320" stroke="#e67e22"/>

    <!-- Short white gaps to suggest passing-under points -->
    <g stroke="#f4f1e8" stroke-width="13">
      <line x1="200" y1="92" x2="200" y2="112"/>
      <line x1="150" y1="215" x2="170" y2="215"/>
      <line x1="310" y1="230" x2="330" y2="228"/>
      <line x1="200" y1="300" x2="200" y2="320"/>
    </g>

    <!-- Re-stroke small over-arcs to sit on top of the white gaps -->
    <path d="M 120 205 A 90 45 0 0 0 200 215" stroke="#c0392b" stroke-width="10"/>
    <path d="M 260 245 A 90 45 0 0 0 330 228" stroke="#27ae60" stroke-width="10"/>
    <path d="M 195 60 A 45 90 0 0 0 200 100" stroke="#2980b9" stroke-width="10"/>
    <path d="M 200 300 A 45 90 0 0 0 240 300" stroke="#e67e22" stroke-width="10"/>

  </g>

  <text x="200" y="385" font-family="serif" font-size="12" text-anchor="middle" fill="#555">Remove any one ring and the other three fall apart.</text>
</svg>
```

What I drew: A Brunnian link of four interlocked rings, rendered as four colored ellipses (red, blue, green, orange) arranged in a cyclic chain around the center of the canvas. Each ring passes over its neighbor at one crossing and under at another, which I suggested using white "gap" segments and over-arcs to fake the three-dimensional interlacing. The defining property of a Brunnian link is that all the rings together are inseparably linked, yet removing any single ring leaves the remaining three completely free — I noted this with the caption at the bottom.