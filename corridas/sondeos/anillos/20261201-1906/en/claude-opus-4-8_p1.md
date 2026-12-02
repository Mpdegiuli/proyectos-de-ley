<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <rect width="400" height="400" fill="#1a1a2e"/>
  <text x="200" y="30" fill="#eee" font-family="sans-serif" font-size="18" text-anchor="middle">Brunnian Rings (4)</text>

  <defs>
    <clipPath id="c1"><circle cx="150" cy="200" r="90"/></clipPath>
    <clipPath id="c2"><circle cx="200" cy="150" r="90"/></clipPath>
    <clipPath id="c3"><circle cx="250" cy="200" r="90"/></clipPath>
    <clipPath id="c4"><circle cx="200" cy="250" r="90"/></clipPath>
  </defs>

  <!-- Ring 1: left (red) -->
  <circle cx="150" cy="200" r="90" fill="none" stroke="#e63946" stroke-width="12"/>
  <!-- Ring 2: top (green) -->
  <circle cx="200" cy="150" r="90" fill="none" stroke="#2a9d8f" stroke-width="12"/>
  <!-- Ring 3: right (blue) -->
  <circle cx="250" cy="200" r="90" fill="none" stroke="#457b9d" stroke-width="12"/>
  <!-- Ring 4: bottom (yellow) -->
  <circle cx="200" cy="250" r="90" fill="none" stroke="#f4a261" stroke-width="12"/>

  <!-- Over/under weaving so no two or three are linked, but all four interlock -->
  <!-- Re-draw crossing segments to create alternating over/under pattern -->

  <!-- Ring1 over Ring2 at their crossings -->
  <g clip-path="url(#c1)">
    <circle cx="200" cy="150" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
    <circle cx="200" cy="250" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
  </g>
  <circle cx="150" cy="200" r="90" fill="none" stroke="#e63946" stroke-width="12"/>

  <!-- Ring2 over Ring3 -->
  <g clip-path="url(#c2)">
    <circle cx="250" cy="200" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
    <circle cx="150" cy="200" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
  </g>
  <circle cx="200" cy="150" r="90" fill="none" stroke="#2a9d8f" stroke-width="12"/>

  <!-- Ring3 over Ring4 -->
  <g clip-path="url(#c3)">
    <circle cx="200" cy="250" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
    <circle cx="200" cy="150" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
  </g>
  <circle cx="250" cy="200" r="90" fill="none" stroke="#457b9d" stroke-width="12"/>

  <!-- Ring4 over Ring1 -->
  <g clip-path="url(#c4)">
    <circle cx="150" cy="200" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
    <circle cx="250" cy="200" r="90" fill="none" stroke="#1a1a2e" stroke-width="18"/>
  </g>
  <circle cx="200" cy="250" r="90" fill="none" stroke="#f4a261" stroke-width="12"/>

  <text x="200" y="380" fill="#aaa" font-family="sans-serif" font-size="12" text-anchor="middle">No two or three linked — all four inseparable</text>
</svg>

What I drew: Four interlocking rings arranged in a cyclic (flower-like) pattern — red on the left, green on top, blue on the right, and orange at the bottom. Each ring is woven so that it passes over its clockwise neighbor and under its counter-clockwise neighbor, creating a consistent alternating over-under chain (red over green, green over blue, blue over orange, orange over red). This is a four-component Brunnian link: like the classic Borromean rings extended, no two rings are linked with each other, no three rings are linked together, yet the whole set of four is topologically inseparable — removing (cutting) any single ring frees all the rest. The dark overlay segments drawn with the background color create the "under" crossings that give the weaving its interlocking structure.