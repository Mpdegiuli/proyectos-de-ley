<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <defs>
    <!-- Path Definitions for the 4 components (unions of unknotted curves) -->
    <!-- Red Component (Top-Left) -->
    <path id="pathR" d="M 110 155 C 50 155, 50 65, 110 65 C 175 65, 225 145, 290 145 C 330 145, 330 85, 290 85 C 225 85, 175 155, 110 155 Z" />
    <!-- Blue Component (Top-Right) -->
    <path id="pathB" d="M 245 110 C 245 50, 335 50, 335 110 C 335 175, 255 225, 255 290 C 255 330, 315 330, 315 290 C 315 225, 245 175, 245 110 Z" />
    <!-- Green Component (Bottom-Right) -->
    <path id="pathG" d="M 290 245 C 350 245, 350 335, 290 335 C 225 335, 175 255, 110 255 C 70 255, 70 315, 110 315 C 175 315, 225 245, 290 245 Z" />
    <!-- Yellow Component (Bottom-Left) -->
    <path id="pathY" d="M 155 290 C 155 350, 65 350, 65 290 C 65 225, 145 175, 145 110 C 145 70, 85 70, 85 110 C 85 175, 155 225, 155 290 Z" />

    <!-- Clipping Paths for Over-Crossings -->
    <!-- Red over Blue -->
    <clipPath id="R_over_B">
      <circle cx="248" cy="133" r="18" />
      <circle cx="320" cy="115" r="18" />
    </clipPath>
    <!-- Red over Yellow -->
    <clipPath id="R_over_Y">
      <circle cx="144" cy="147" r="18" />
      <circle cx="88" cy="70" r="18" />
    </clipPath>
    <!-- Blue over Green -->
    <clipPath id="B_over_G">
      <circle cx="267" cy="248" r="18" />
      <circle cx="285" cy="320" r="18" />
    </clipPath>
    <!-- Blue over Red -->
    <clipPath id="B_over_R">
      <circle cx="253" cy="144" r="18" />
      <circle cx="330" cy="88" r="18" />
    </clipPath>
    <!-- Green over Yellow -->
    <clipPath id="G_over_Y">
      <circle cx="152" cy="267" r="18" />
      <circle cx="80" cy="285" r="18" />
    </clipPath>
    <!-- Green over Blue -->
    <clipPath id="G_over_B">
      <circle cx="256" cy="253" r="18" />
      <circle cx="312" cy="330" r="18" />
    </clipPath>
    <!-- Yellow over Red -->
    <clipPath id="Y_over_R">
      <circle cx="133" cy="152" r="18" />
      <circle cx="115" cy="80" r="18" />
    </clipPath>
    <!-- Yellow over Green -->
    <clipPath id="Y_over_G">
      <circle cx="147" cy="256" r="18" />
      <circle cx="70" cy="312" r="18" />
    </clipPath>

    <!-- Styled Rope Elements (Dark border + Main color + Inner highlight) -->
    <g id="drawR" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <use href="#pathR" stroke="#181c20" stroke-width="18" />
      <use href="#pathR" stroke="#ff3b56" stroke-width="12" />
      <use href="#pathR" stroke="#ff99a8" stroke-width="3" />
    </g>
    <g id="drawB" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <use href="#pathB" stroke="#181c20" stroke-width="18" />
      <use href="#pathB" stroke="#0084ff" stroke-width="12" />
      <use href="#pathB" stroke="#80c2ff" stroke-width="3" />
    </g>
    <g id="drawG" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <use href="#pathG" stroke="#181c20" stroke-width="18" />
      <use href="#pathG" stroke="#00c853" stroke-width="12" />
      <use href="#pathG" stroke="#85f7b3" stroke-width="3" />
    </g>
    <g id="drawY" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <use href="#pathY" stroke="#181c20" stroke-width="18" />
      <use href="#pathY" stroke="#ffab00" stroke-width="12" />
      <use href="#pathY" stroke="#ffe082" stroke-width="3" />
    </g>

    <radialGradient id="bgGrad" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#2c3540" />
      <stop offset="100%" stop-color="#181c20" />
    </radialGradient>
  </defs>

  <!-- Background -->
  <rect width="400" height="400" fill="url(#bgGrad)" />

  <!-- Subtle background grid/rings for topological aesthetic -->
  <circle cx="200" cy="200" r="160" fill="none" stroke="#ffffff" stroke-opacity="0.03" stroke-width="2" />
  <circle cx="200" cy="200" r="105" fill="none" stroke="#ffffff" stroke-opacity="0.03" stroke-width="2" />
  <circle cx="200" cy="200" r="50" fill="none" stroke="#ffffff" stroke-opacity="0.03" stroke-width="2" />

  <!-- Base Layer: Full Rings (Stacked Y -> G -> B -> R) -->
  <use href="#drawY" />
  <use href="#drawG" />
  <use href="#drawB" />
  <use href="#drawR" />

  <!-- Over-Crossings to establish the Brunnian link topology -->
  <!-- Since R is on top of B, we only need B's over-crossings on R -->
  <use href="#drawB" clip-path="url(#B_over_R)" />

  <!-- Since B is on top of G, we only need G's over-crossings on B -->
  <use href="#drawG" clip-path="url(#G_over_B)" />

  <!-- Since G is on top of Y, we only need Y's over-crossings on G -->
  <use href="#drawY" clip-path="url(#Y_over_G)" />

  <!-- Since R is on top of Y, we only need Y's over-crossings on R -->
  <use href="#drawY" clip-path="url(#Y_over_R)" />
</svg>

What I drew: I drew a four-component Brunnian link arranged with 4-fold rotational symmetry. Each of the four colored rings (red, blue, green, and yellow) is topologically an unknotted loop stretched into a bulb at one end and a narrower hook at the other. Each ring reaches clockwise to clasp its neighbor's base in a mutual, non-alternating embrace without linking to any single ring directly; as a result, the entire structure is inextricably locked together, yet cutting or removing any single ring causes the remaining three to fall completely apart into separate, unlinked loops.