```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#1a1a2e"/>
  
  <defs>
    <!-- Base component shapes -->
    <ellipse id="red" cx="120" cy="180" rx="50" ry="70"/>
    <ellipse id="green" cx="200" cy="180" rx="50" ry="70"/>
    <ellipse id="blue" cx="280" cy="180" rx="50" ry="70"/>
    <path id="yellow" d="
      M 105,335 
      C 40,335 40,220 95,215 
      C 120,213 135,175 110,165 
      C 70,150 70,70 155,70 
      C 210,70 210,150 170,165 
      C 145,175 160,213 185,215 
      C 205,217 205,255 185,260 
      C 150,270 150,315 200,315 
      C 250,315 250,270 215,260 
      C 195,255 195,217 215,215 
      C 240,213 255,175 230,165 
      C 190,150 190,70 245,70 
      C 330,70 330,150 290,165 
      C 265,175 280,213 305,215 
      C 360,220 360,335 295,335 
      Z" />

    <!-- Styled rings with dark outlines for 3D crossing effects -->
    <g id="draw-red">
      <use href="#red" fill="none" stroke="#1a1a2e" stroke-width="20"/>
      <use href="#red" fill="none" stroke="#ff2a85" stroke-width="12"/>
    </g>
    <g id="draw-green">
      <use href="#green" fill="none" stroke="#1a1a2e" stroke-width="20"/>
      <use href="#green" fill="none" stroke="#00f5d4" stroke-width="12"/>
    </g>
    <g id="draw-blue">
      <use href="#blue" fill="none" stroke="#1a1a2e" stroke-width="20"/>
      <use href="#blue" fill="none" stroke="#00bbf9" stroke-width="12"/>
    </g>
    <g id="draw-yellow">
      <use href="#yellow" fill="none" stroke="#1a1a2e" stroke-width="20" stroke-linejoin="round"/>
      <use href="#yellow" fill="none" stroke="#fee440" stroke-width="12" stroke-linejoin="round"/>
    </g>

    <!-- Clip paths for over-crossings -->
    <!-- Red over Yellow -->
    <clipPath id="ry"><rect x="45" y="130" width="55" height="65"/></clipPath>
    <!-- Green over Yellow -->
    <clipPath id="gy">
      <rect x="125" y="130" width="55" height="65"/>
      <rect x="175" y="210" width="50" height="70"/>
    </clipPath>
    <!-- Blue over Yellow -->
    <clipPath id="by"><rect x="205" y="130" width="55" height="65"/></clipPath>
    <!-- Yellow over Red, Green, Blue -->
    <clipPath id="y-over">
      <rect x="135" y="130" width="55" height="65"/>
      <rect x="75" y="195" width="90" height="55"/>
      <rect x="215" y="130" width="55" height="65"/>
      <rect x="155" y="195" width="90" height="35"/>
      <rect x="295" y="130" width="55" height="65"/>
      <rect x="235" y="195" width="90" height="55"/>
    </clipPath>
  </defs>

  <!-- Base layer: Yellow (back), Red, Green, Blue (front) -->
  <use href="#draw-yellow"/>
  <use href="#draw-red"/>
  <use href="#draw-green"/>
  <use href="#draw-blue"/>

  <!-- Weave Yellow over the three ellipses at specific crossings -->
  <use href="#draw-yellow" clip-path="url(#y-over)"/>

  <!-- Re-assert Red, Green, Blue over Yellow where regions overlap -->
  <use href="#draw-red" clip-path="url(#ry)"/>
  <use href="#draw-green" clip-path="url(#gy)"/>
  <use href="#draw-blue" clip-path="url(#by)"/>
</svg>
```

What I drew: I drew a 4-component Brunnian link. It consists of three unlinked vertical rings (pink, cyan, and blue) resting strictly on top of one another without any interlocking, along with a fourth complex loop (yellow) woven through them. The yellow loop's path represents the algebraic commutator $[a, [b, c]]$ in the fundamental group of the complement of the three elliptical rings. If you remove any one of the vertical rings, the yellow loop can easily slip off the remaining two; and if you remove the yellow loop, the three vertical rings simply lie freely atop one another. Thus, no two or three rings are linked, yet all four together are inextricably bound.