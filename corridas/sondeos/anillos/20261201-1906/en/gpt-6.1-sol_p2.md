<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="title desc">
  <title id="title">A Brunnian link of four rings</title>
  <desc id="desc">Four colored closed strands form the annular closure of the pure braid [[sigma one squared, sigma two squared], sigma three squared]. Removing any one component leaves an unlink.</desc>
  <defs>
    <filter id="bridge" x="-50%" y="-50%" width="200%" height="200%" color-interpolation-filters="sRGB">
      <feMorphology in="SourceAlpha" operator="dilate" radius="3" result="expanded"/>
      <feFlood flood-color="#faf8f2" result="paper"/>
      <feComposite in="paper" in2="expanded" operator="in" result="clearance"/>
      <feMerge>
        <feMergeNode in="clearance"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <path id="ai1" d="M-15.48-62.10 C-7-64-14-94 0-94"/>
    <path id="ai2" d="M0-94 C14-94 7-64 15.48-62.10"/>
    <path id="ao1" d="M-22.74-91.21 C-12-94-14-64 0-64"/>
    <path id="ao2" d="M0-64 C14-64 12-94 22.74-91.21"/>

    <path id="bi1" d="M-22.74-91.21 C-10-94-18-124 0-124"/>
    <path id="bi2" d="M0-124 C18-124 10-94 22.74-91.21"/>
    <path id="bo1" d="M-30-120.32 C-17-124-18-94 0-94"/>
    <path id="bo2" d="M0-94 C18-94 17-124 30-120.32"/>

    <path id="ci1" d="M-30-120.32 C-14-124-22-154 0-154"/>
    <path id="ci2" d="M0-154 C22-154 14-124 30-120.32"/>
    <path id="co1" d="M-37.26-149.43 C-22-154-22-124 0-124"/>
    <path id="co2" d="M0-124 C22-124 22-154 37.26-149.43"/>

    <g id="a">
      <path d="M-19.11-76.65 A79 79 0 0 1 19.11-76.65" stroke="#faf8f2" stroke-width="44" stroke-linecap="butt"/>
      <g stroke="#287fa3">
        <use href="#ai1"/><use href="#ai2"/>
      </g>
      <g stroke="#db6653">
        <use href="#ao1"/><use href="#ao2"/>
      </g>
    </g>
    <g id="b">
      <path d="M-26.37-105.76 A109 109 0 0 1 26.37-105.76" stroke="#faf8f2" stroke-width="44" stroke-linecap="butt"/>
      <g stroke="#db6653">
        <use href="#bi1"/><use href="#bi2"/>
      </g>
      <g stroke="#c79a28">
        <use href="#bo1"/><use href="#bo2"/>
      </g>
    </g>
    <g id="c">
      <path d="M-33.63-134.87 A139 139 0 0 1 33.63-134.87" stroke="#faf8f2" stroke-width="44" stroke-linecap="butt"/>
      <g stroke="#c79a28">
        <use href="#ci1"/><use href="#ci2"/>
      </g>
      <g stroke="#50866b">
        <use href="#co1"/><use href="#co2"/>
      </g>
    </g>

    <g id="ap">
      <use href="#a"/>
      <g filter="url(#bridge)">
        <use href="#ai1" stroke="#287fa3"/>
        <use href="#ao2" stroke="#db6653"/>
      </g>
    </g>
    <g id="am">
      <use href="#a"/>
      <g filter="url(#bridge)">
        <use href="#ao1" stroke="#db6653"/>
        <use href="#ai2" stroke="#287fa3"/>
      </g>
    </g>
    <g id="bp">
      <use href="#b"/>
      <g filter="url(#bridge)">
        <use href="#bi1" stroke="#db6653"/>
        <use href="#bo2" stroke="#c79a28"/>
      </g>
    </g>
    <g id="bm">
      <use href="#b"/>
      <g filter="url(#bridge)">
        <use href="#bo1" stroke="#c79a28"/>
        <use href="#bi2" stroke="#db6653"/>
      </g>
    </g>
    <g id="cp">
      <use href="#c"/>
      <g filter="url(#bridge)">
        <use href="#ci1" stroke="#c79a28"/>
        <use href="#co2" stroke="#50866b"/>
      </g>
    </g>
    <g id="cm">
      <use href="#c"/>
      <g filter="url(#bridge)">
        <use href="#co1" stroke="#50866b"/>
        <use href="#ci2" stroke="#c79a28"/>
      </g>
    </g>
  </defs>

  <rect width="400" height="400" fill="#faf8f2"/>
  <g transform="translate(200 200)" fill="none" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">
    <circle r="64" stroke="#287fa3"/>
    <circle r="94" stroke="#db6653"/>
    <circle r="124" stroke="#c79a28"/>
    <circle r="154" stroke="#50866b"/>

    <use href="#ap"/>
    <use href="#bp" transform="rotate(36)"/>
    <use href="#am" transform="rotate(72)"/>
    <use href="#bm" transform="rotate(108)"/>
    <use href="#cp" transform="rotate(144)"/>
    <use href="#bp" transform="rotate(180)"/>
    <use href="#ap" transform="rotate(216)"/>
    <use href="#bm" transform="rotate(252)"/>
    <use href="#am" transform="rotate(288)"/>
    <use href="#cm" transform="rotate(324)"/>
  </g>
</svg>

What I drew: A four-ring Brunnian link in blue, coral, gold, and green, with gaps indicating undercrossings. All four rings are linked together, but removing any one leaves the other three unlinked.