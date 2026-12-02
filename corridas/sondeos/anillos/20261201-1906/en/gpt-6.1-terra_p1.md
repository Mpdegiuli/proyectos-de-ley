<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#f5f0e6"/>
  <defs>
    <path id="a" d="M0 0 C0 5 35 7 35 12 C35 17 0 19 0 24"/>
    <path id="b" d="M35 0 C35 5 0 7 0 12 C0 17 35 19 35 24"/>
    <mask id="gap-top" maskUnits="userSpaceOnUse" x="-10" y="-10" width="55" height="44">
      <rect x="-10" y="-10" width="55" height="44" fill="white"/>
      <circle cx="17.5" cy="6" r="5.7" fill="black"/>
    </mask>
    <mask id="gap-bottom" maskUnits="userSpaceOnUse" x="-10" y="-10" width="55" height="44">
      <rect x="-10" y="-10" width="55" height="44" fill="white"/>
      <circle cx="17.5" cy="18" r="5.7" fill="black"/>
    </mask>
    <g id="positive" fill="none" stroke-linecap="round">
      <g mask="url(#gap-bottom)">
        <use href="#a" stroke="#26383b" stroke-width="9"/>
        <use href="#a" stroke="var(--a)" stroke-width="5.5"/>
      </g>
      <g mask="url(#gap-top)">
        <use href="#b" stroke="#26383b" stroke-width="9"/>
        <use href="#b" stroke="var(--b)" stroke-width="5.5"/>
      </g>
    </g>
    <g id="negative" fill="none" stroke-linecap="round">
      <g mask="url(#gap-top)">
        <use href="#a" stroke="#26383b" stroke-width="9"/>
        <use href="#a" stroke="var(--a)" stroke-width="5.5"/>
      </g>
      <g mask="url(#gap-bottom)">
        <use href="#b" stroke="#26383b" stroke-width="9"/>
        <use href="#b" stroke="var(--b)" stroke-width="5.5"/>
      </g>
    </g>
    <g id="straight" fill="none">
      <path d="M0 0v24" stroke="#26383b" stroke-width="9"/>
      <path d="M0 0v24" stroke="currentColor" stroke-width="5.5"/>
    </g>
    <path id="loop1" d="M150 72v-4q0-4-4-4H76q-12 0-12 12v248q0 12 12 12h70q4 0 4-4v-20"/>
    <path id="loop2" d="M185 72V57q0-4-4-4H64q-12 0-12 12v270q0 12 12 12h117q4 0 4-4v-31"/>
    <path id="loop3" d="M220 72V46q0-4-4-4H52q-12 0-12 12v292q0 12 12 12h164q4 0 4-4v-42"/>
    <path id="loop4" d="M255 72V35q0-4-4-4H40q-12 0-12 12v314q0 12 12 12h211q4 0 4-4v-53"/>
  </defs>

  <g transform="translate(52 0)" fill="none" stroke-linecap="round" stroke-linejoin="round">
    <g stroke="#26383b" stroke-width="9">
      <use href="#loop1"/><use href="#loop2"/><use href="#loop3"/><use href="#loop4"/>
    </g>
    <g stroke-width="5.5">
      <use href="#loop1" stroke="#e16d59"/>
      <use href="#loop2" stroke="#e9b64d"/>
      <use href="#loop3" stroke="#52a793"/>
      <use href="#loop4" stroke="#718fc0"/>
    </g>

    <use href="#positive" x="150" y="72" style="--a:#e16d59;--b:#e9b64d"/>
    <use href="#straight" x="220" y="72" color="#52a793"/>
    <use href="#straight" x="255" y="72" color="#718fc0"/>

    <use href="#straight" x="150" y="96" color="#e16d59"/>
    <use href="#positive" x="185" y="96" style="--a:#e9b64d;--b:#52a793"/>
    <use href="#straight" x="255" y="96" color="#718fc0"/>

    <use href="#negative" x="150" y="120" style="--a:#e16d59;--b:#e9b64d"/>
    <use href="#straight" x="220" y="120" color="#52a793"/>
    <use href="#straight" x="255" y="120" color="#718fc0"/>

    <use href="#straight" x="150" y="144" color="#e16d59"/>
    <use href="#negative" x="185" y="144" style="--a:#e9b64d;--b:#52a793"/>
    <use href="#straight" x="255" y="144" color="#718fc0"/>

    <use href="#straight" x="150" y="168" color="#e16d59"/>
    <use href="#straight" x="185" y="168" color="#e9b64d"/>
    <use href="#positive" x="220" y="168" style="--a:#52a793;--b:#718fc0"/>

    <use href="#straight" x="150" y="192" color="#e16d59"/>
    <use href="#positive" x="185" y="192" style="--a:#e9b64d;--b:#52a793"/>
    <use href="#straight" x="255" y="192" color="#718fc0"/>

    <use href="#positive" x="150" y="216" style="--a:#e16d59;--b:#e9b64d"/>
    <use href="#straight" x="220" y="216" color="#52a793"/>
    <use href="#straight" x="255" y="216" color="#718fc0"/>

    <use href="#straight" x="150" y="240" color="#e16d59"/>
    <use href="#negative" x="185" y="240" style="--a:#e9b64d;--b:#52a793"/>
    <use href="#straight" x="255" y="240" color="#718fc0"/>

    <use href="#negative" x="150" y="264" style="--a:#e16d59;--b:#e9b64d"/>
    <use href="#straight" x="220" y="264" color="#52a793"/>
    <use href="#straight" x="255" y="264" color="#718fc0"/>

    <use href="#straight" x="150" y="288" color="#e16d59"/>
    <use href="#straight" x="185" y="288" color="#e9b64d"/>
    <use href="#negative" x="220" y="288" style="--a:#52a793;--b:#718fc0"/>
  </g>
</svg>

What I drew: A four-component Brunnian link: remove any one ring, and the remaining rings can be separated.