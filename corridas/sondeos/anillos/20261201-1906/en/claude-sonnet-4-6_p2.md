```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <style>
      .ring { fill: none; stroke-width: 18; }
    </style>
    <!-- Clip paths for each ring to create over/under weaving -->
    <clipPath id="clipR">
      <path d="M200,200 m-80,0 a80,80 0 1,0 160,0 a80,80 0 1,0 -160,0" clip-rule="evenodd"/>
    </clipPath>
    <clipPath id="clipG">
      <path d="M200,200 m0,-80 a80,80 0 1,0 0,160 a80,80 0 1,0 0,-160" clip-rule="evenodd"/>
    </clipPath>
    <clipPath id="clipB">
      <path d="M200,200 m80,0 a80,80 0 1,0 -160,0 a80,80 0 1,0 160,0" clip-rule="evenodd"/>
    </clipPath>
    <clipPath id="clipY">
      <path d="M200,200 m0,80 a80,80 0 1,0 0,-160 a80,80 0 1,0 0,160" clip-rule="evenodd"/>
    </clipPath>
    <!-- Masks for creating gaps (going under) -->
    <mask id="maskR">
      <rect width="400" height="400" fill="white"/>
      <circle cx="120" cy="200" r="80" fill="none" stroke="black" stroke-width="22"/>
    </mask>
    <mask id="maskG">
      <rect width="400" height="400" fill="white"/>
      <circle cx="200" cy="120" r="80" fill="none" stroke="black" stroke-width="22"/>
    </mask>
    <mask id="maskB">
      <rect width="400" height="400" fill="white"/>
      <circle cx="280" cy="200" r="80" fill="none" stroke="black" stroke-width="22"/>
    </mask>
    <mask id="maskY">
      <rect width="400" height="400" fill="white"/>
      <circle cx="200" cy="280" r="80" fill="none" stroke="black" stroke-width="22"/>
    </mask>
  </defs>

  <rect width="400" height="400" fill="#1a1a2e"/>

  <!-- The four rings of a Borromean-like Brunnian link of 4 rings -->
  <!-- Arranged: Left(R), Top(G), Right(B), Bottom(Y) -->
  <!-- Each ring goes over the next and under the previous in a cycle -->

  <!-- Ring 1: Red (Left) cx=120 cy=200 -->
  <!-- Ring 2: Green (Top) cx=200 cy=120 -->
  <!-- Ring 3: Blue (Right) cx=280 cy=200 -->
  <!-- Ring 4: Yellow (Bottom) cx=200 cy=280 -->

  <!-- Draw order with masking for Brunnian: 
       R over Y, under G
       G over R, under B
       B over G, under Y
       Y over B, under R  -->

  <!-- Layer 1: All rings base -->
  <!-- Red ring - masked by Green (goes under Green) -->
  <circle cx="120" cy="200" r="80" class="ring" stroke="#e63946" mask="url(#maskG)"/>
  <!-- Green ring - masked by Blue (goes under Blue) -->
  <circle cx="200" cy="120" r="80" class="ring" stroke="#2dc653" mask="url(#maskB)"/>
  <!-- Blue ring - masked by Yellow (goes under Yellow) -->
  <circle cx="280" cy="200" r="80" class="ring" stroke="#4895ef" mask="url(#maskY)"/>
  <!-- Yellow ring - masked by Red (goes under Red) -->
  <circle cx="200" cy="280" r="80" class="ring" stroke="#ffd60a" mask="url(#maskR)"/>

  <!-- Layer 2: Over segments - each ring drawn on top in its crossing region -->
  <!-- Red over Yellow -->
  <circle cx="120" cy="200" r="80" class="ring" stroke="#e63946" clip-path="url(#clipY)"/>
  <!-- Green over Red -->
  <circle cx="200" cy="120" r="80" class="ring" stroke="#2dc653" clip-path="url(#clipR)"/>
  <!-- Blue over Green -->
  <circle cx="280" cy="200" r="80" class="ring" stroke="#4895ef" clip-path="url(#clipG)"/>
  <!-- Yellow over Blue -->
  <circle cx="200" cy="280" r="80" class="ring" stroke="#ffd60a" clip-path="url(#clipB)"/>

</svg>
```

What I drew: A Brunnian link of four rings arranged in a diamond formation on a dark background — a red ring on the left, green on top, blue on the right, and yellow on the bottom. Each ring is centered 80 pixels from the canvas center, with adjacent rings overlapping. The key Brunnian property is achieved through careful layering: each ring passes over one neighbor and under another in a cyclic pattern (red over yellow, green over red, blue over green, yellow over blue), so that the whole chain is linked, yet removing any single ring would cause all the others to fall apart free.