```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="title desc">
  <title id="title">Fourfold</title>
  <desc id="desc">Four colored rings woven into an annular Brunnian braid. Small breaks in the underpassing strands mark the crossings.</desc>
  <defs>
    <radialGradient id="ground">
      <stop stop-color="#233545"/>
      <stop offset="1" stop-color="#101c29"/>
    </radialGradient>
    <path id="s1" d="M-11.087-70H11.087"/>
    <path id="s2" d="M-15.522-98H15.522"/>
    <path id="s3" d="M-19.956-126H19.956"/>
    <path id="s4" d="M-24.391-154H24.391"/>

    <path id="aOut" d="M-11.087-70C0-72 0-96 15.522-98"/>
    <path id="aIn" d="M-15.522-98C0-96 0-72 11.087-70"/>
    <path id="bOut" d="M-15.522-98C0-101 0-123 19.956-126"/>
    <path id="bIn" d="M-19.956-126C0-123 0-101 15.522-98"/>
    <path id="cOut" d="M-19.956-126C0-129 0-151 24.391-154"/>
    <path id="cIn" d="M-24.391-154C0-151 0-129 19.956-126"/>

    <g id="halfA">
      <use href="#s3" stroke="#66d9ca"/><use href="#s4" stroke="#9bb6ff"/>
      <use href="#aIn" stroke="var(--in)"/>
      <use href="#aOut" stroke="#152330" stroke-width="11"/>
      <use href="#aOut" stroke="var(--out)"/>
    </g>
    <g id="halfB">
      <use href="#s1" stroke="#ff977d"/><use href="#s4" stroke="#9bb6ff"/>
      <use href="#bIn" stroke="var(--in)"/>
      <use href="#bOut" stroke="#152330" stroke-width="11"/>
      <use href="#bOut" stroke="var(--out)"/>
    </g>
    <g id="halfC">
      <use href="#s1" stroke="#ff977d"/><use href="#s2" stroke="#f5cf77"/>
      <use href="#cIn" stroke="var(--in)"/>
      <use href="#cOut" stroke="#152330" stroke-width="11"/>
      <use href="#cOut" stroke="var(--out)"/>
    </g>
    <g id="A">
      <use href="#halfA" style="--out:#ff977d;--in:#f5cf77"/>
      <use href="#halfA" transform="rotate(18)" style="--out:#f5cf77;--in:#ff977d"/>
    </g>
    <g id="B">
      <use href="#halfB" style="--out:#f5cf77;--in:#66d9ca"/>
      <use href="#halfB" transform="rotate(18)" style="--out:#66d9ca;--in:#f5cf77"/>
    </g>
    <g id="C">
      <use href="#halfC" style="--out:#66d9ca;--in:#9bb6ff"/>
      <use href="#halfC" transform="rotate(18)" style="--out:#9bb6ff;--in:#66d9ca"/>
    </g>
    <use id="a" href="#A" transform="rotate(18) scale(-1 1)"/>
    <use id="b" href="#B" transform="rotate(18) scale(-1 1)"/>
    <use id="c" href="#C" transform="rotate(18) scale(-1 1)"/>
  </defs>

  <rect width="400" height="400" fill="url(#ground)"/>
  <g transform="translate(200 202)" fill="none" stroke-width="5.5" stroke-linecap="round">
    <use href="#A"/>
    <use href="#B" transform="rotate(36)"/>
    <use href="#a" transform="rotate(72)"/>
    <use href="#b" transform="rotate(108)"/>
    <use href="#C" transform="rotate(144)"/>
    <use href="#B" transform="rotate(180)"/>
    <use href="#A" transform="rotate(216)"/>
    <use href="#b" transform="rotate(252)"/>
    <use href="#a" transform="rotate(288)"/>
    <use href="#c" transform="rotate(324)"/>
  </g>
  <g text-anchor="middle" font-family="Georgia,serif">
    <text x="200" y="211" fill="#edf2ea" font-size="32">IV</text>
    <text x="201" y="230" fill="#b3c4cc" font-family="sans-serif" font-size="8" letter-spacing="2.4">FOURFOLD</text>
  </g>
</svg>
```

What I drew: A four-ring Brunnian link. The weave is a nested commutator: coral twists with gold, gold with teal, and teal with blue. Removing any one color lets the remaining twists cancel in opposite pairs, leaving separate rings. With all four present, the link cannot be pulled apart.