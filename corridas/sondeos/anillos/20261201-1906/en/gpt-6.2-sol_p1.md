<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="title desc">
  <title id="title">Four Brunnian rings</title>
  <desc id="desc">Four colored rings form a circular braid. Removing any one ring lets the other three come apart.</desc>
  <style>
    .ring {fill:none;stroke-width:7;stroke-linecap:round}
    .one {stroke:#ff817b}
    .two {stroke:#ffd477}
    .three {stroke:#64e2cd}
    .four {stroke:#b8a8ff}
    .gap {stroke:#131725;stroke-width:15}
    .early-gap {stroke-dasharray:13 87;stroke-dashoffset:-18.5}
    .late-gap {stroke-dasharray:13 87;stroke-dashoffset:-68.5}
    .early-top {stroke-dasharray:27 73;stroke-dashoffset:-11.5}
    .late-top {stroke-dasharray:27 73;stroke-dashoffset:-61.5}
  </style>
  <defs>
    <path id="r1" d="M64.672 -21.013 A68 68 0 0 1 64.672 21.013"/>
    <path id="r2" d="M91.301 -29.666 A96 96 0 0 1 91.301 29.666"/>
    <path id="r3" d="M117.931 -38.318 A124 124 0 0 1 117.931 38.318"/>
    <path id="r4" d="M144.561 -46.971 A152 152 0 0 1 144.561 46.971"/>

    <path id="a1" pathLength="100" d="M64.672 -21.013 C66.984 -13.899 96 -10.56 96 0 S66.984 13.899 64.672 21.013"/>
    <path id="a2" pathLength="100" d="M91.301 -29.666 C94.565 -19.626 68 -7.48 68 0 S94.565 19.626 91.301 29.666"/>
    <path id="b2" pathLength="100" d="M91.301 -29.666 C94.565 -19.626 124 -13.64 124 0 S94.565 19.626 91.301 29.666"/>
    <path id="b3" pathLength="100" d="M117.931 -38.318 C122.146 -25.345 96 -10.56 96 0 S122.146 25.345 117.931 38.318"/>
    <path id="c3" pathLength="100" d="M117.931 -38.318 C122.146 -25.345 152 -16.72 152 0 S122.146 25.345 117.931 38.318"/>
    <path id="c4" pathLength="100" d="M144.561 -46.971 C149.728 -31.067 124 -13.64 124 0 S149.728 31.067 144.561 46.971"/>

    <g id="a">
      <use href="#a1" class="one"/>
      <use href="#a2" class="two"/>
      <use href="#a2" class="gap early-gap"/>
      <use href="#a1" class="gap late-gap"/>
      <use href="#a2" class="two early-top"/>
      <use href="#a1" class="one late-top"/>
      <use href="#r3" class="three"/>
      <use href="#r4" class="four"/>
    </g>
    <g id="b">
      <use href="#r1" class="one"/>
      <use href="#b2" class="two"/>
      <use href="#b3" class="three"/>
      <use href="#b3" class="gap early-gap"/>
      <use href="#b2" class="gap late-gap"/>
      <use href="#b3" class="three early-top"/>
      <use href="#b2" class="two late-top"/>
      <use href="#r4" class="four"/>
    </g>
    <g id="c">
      <use href="#r1" class="one"/>
      <use href="#r2" class="two"/>
      <use href="#c3" class="three"/>
      <use href="#c4" class="four"/>
      <use href="#c4" class="gap early-gap"/>
      <use href="#c3" class="gap late-gap"/>
      <use href="#c4" class="four early-top"/>
      <use href="#c3" class="three late-top"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="#131725"/>
  <g class="ring" transform="translate(200 200) rotate(-90)">
    <use href="#a"/>
    <use href="#b" transform="rotate(36)"/>
    <use href="#c" transform="rotate(72)"/>
    <use href="#b" transform="rotate(108) scale(1 -1)"/>
    <use href="#c" transform="rotate(144) scale(1 -1)"/>
    <use href="#a" transform="rotate(180) scale(1 -1)"/>
    <use href="#c" transform="rotate(216)"/>
    <use href="#b" transform="rotate(252)"/>
    <use href="#c" transform="rotate(288) scale(1 -1)"/>
    <use href="#b" transform="rotate(324) scale(1 -1)"/>
  </g>
</svg>

What I drew: A four-component Brunnian link, shown as a circular braid. The three adjacent pairs make full twists \(a\), \(b\), and \(c\), arranged in the nested commutator \([a,[b,c]]\). Removing any ring erases at least one of those twists and lets the rest cancel, so every pair and every triple is unlinked. With all four rings present, the link has a nonzero length-four Milnor invariant, so the rings cannot all be separated.