<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400">
  <title>Four-ring Brunnian link</title>
  <desc>An annular closure of the pure four-strand braid [[σ₁²,σ₂²],σ₃²], with a dark clearance at each undercrossing.</desc>
  <defs>
    <radialGradient id="ground">
      <stop stop-color="#23343d"/>
      <stop offset="1" stop-color="#101b24"/>
    </radialGradient>
    <path id="a" d="M66 0 C66 12 87.4 15.8 83.693 27.193"/>
    <path id="b" d="M88 0 C88 12 66.5 9 62.770 20.395"/>
    <path id="d" d="M88 0 C88 14 109 20.5 104.616 33.992"/>
    <path id="e" d="M110 0 C110 14 88 13.9 83.693 27.193"/>
    <path id="f" d="M110 0 C110 17 130.8 24.6 125.539 40.790"/>
    <path id="g" d="M132 0 C132 17 109.9 17.8 104.616 33.992"/>
    <path id="r1" d="M66 0 A66 66 0 0 1 53.395 38.794"/>
    <path id="r2" d="M88 0 A88 88 0 0 1 71.193 51.725"/>
    <path id="r3" d="M110 0 A110 110 0 0 1 88.992 64.656"/>
    <path id="r4" d="M132 0 A132 132 0 0 1 106.790 77.588"/>
    <g id="A">
      <use xlink:href="#r3" class="mint"/>
      <use xlink:href="#r4" class="blue"/>
      <use xlink:href="#b" class="gold"/>
      <use xlink:href="#a" class="cut"/>
      <use xlink:href="#a" class="rose"/>
      <g transform="rotate(36) scale(1 -1)">
        <use xlink:href="#a" class="rose"/>
        <use xlink:href="#b" class="cut"/>
        <use xlink:href="#b" class="gold"/>
      </g>
    </g>
    <g id="B">
      <use xlink:href="#r1" class="rose"/>
      <use xlink:href="#r4" class="blue"/>
      <use xlink:href="#e" class="mint"/>
      <use xlink:href="#d" class="cut"/>
      <use xlink:href="#d" class="gold"/>
      <g transform="rotate(36) scale(1 -1)">
        <use xlink:href="#d" class="gold"/>
        <use xlink:href="#e" class="cut"/>
        <use xlink:href="#e" class="mint"/>
      </g>
    </g>
    <g id="C">
      <use xlink:href="#r1" class="rose"/>
      <use xlink:href="#r2" class="gold"/>
      <use xlink:href="#g" class="blue"/>
      <use xlink:href="#f" class="cut"/>
      <use xlink:href="#f" class="mint"/>
      <g transform="rotate(36) scale(1 -1)">
        <use xlink:href="#f" class="mint"/>
        <use xlink:href="#g" class="cut"/>
        <use xlink:href="#g" class="blue"/>
      </g>
    </g>
    <style>
      .rose{stroke:#ff857e}.gold{stroke:#ffd075}.mint{stroke:#6ddfc5}.blue{stroke:#88b7ff}
      .cut{stroke:#17252d;stroke-width:10.5}
    </style>
  </defs>
  <rect width="400" height="400" fill="url(#ground)"/>
  <g transform="translate(200 200) rotate(-90) scale(1.26)" fill="none" stroke-width="5.8" stroke-linecap="round">
    <use xlink:href="#A"/>
    <use xlink:href="#B" transform="rotate(36)"/>
    <use xlink:href="#A" transform="rotate(108) scale(1 -1)"/>
    <use xlink:href="#B" transform="rotate(144) scale(1 -1)"/>
    <use xlink:href="#C" transform="rotate(144)"/>
    <use xlink:href="#B" transform="rotate(180)"/>
    <use xlink:href="#A" transform="rotate(216)"/>
    <use xlink:href="#B" transform="rotate(288) scale(1 -1)"/>
    <use xlink:href="#A" transform="rotate(324) scale(1 -1)"/>
    <use xlink:href="#C" transform="rotate(360) scale(1 -1)"/>
  </g>
</svg>

What I drew: A four-ring Brunnian link in coral, gold, mint, and blue. The four rings are linked as a whole, but removing any one lets the other three come apart.