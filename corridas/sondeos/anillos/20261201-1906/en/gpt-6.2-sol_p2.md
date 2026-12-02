<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" role="img" aria-labelledby="title desc">
  <title id="title">Four-component Brunnian link</title>
  <desc id="desc">Four colored loops form a closed braid. At each crossing, the unbroken line passes over the interrupted line.</desc>
  <defs>
    <path id="down-right" d="M0 0C0 2 42 11.5 42 13.5"/>
    <path id="down-left" d="M42 0C42 2 0 11.5 0 13.5"/>
    <g id="pair" stroke-width="5">
      <path stroke="var(--left)" d="M0 0C0 2 42 11.5 42 13.5S0 25 0 27"/>
      <path stroke="var(--right)" d="M42 0C42 2 0 11.5 0 13.5S42 25 42 27"/>
    </g>
    <g id="positive">
      <use href="#pair"/>
      <g stroke="#f8f5ed" stroke-width="11">
        <use href="#down-right"/>
        <use href="#down-right" y="13.5"/>
      </g>
      <use href="#down-right" stroke="var(--left)"/>
      <use href="#down-right" y="13.5" stroke="var(--right)"/>
    </g>
    <g id="negative">
      <use href="#pair"/>
      <g stroke="#f8f5ed" stroke-width="11">
        <use href="#down-left"/>
        <use href="#down-left" y="13.5"/>
      </g>
      <use href="#down-left" stroke="var(--right)"/>
      <use href="#down-left" y="13.5" stroke="var(--left)"/>
    </g>
    <path id="inner" d="M137 65V57Q137 45 125 45H110Q98 45 98 57V343Q98 355 110 355H125Q137 355 137 343V335"/>
    <path id="outer" d="M179 65V38Q179 25 166 25H75Q62 25 62 38V362Q62 375 75 375H166Q179 375 179 362V335"/>
  </defs>
  <rect width="400" height="400" fill="#f8f5ed"/>
  <rect x="12" y="12" width="376" height="376" rx="19" fill="none" stroke="#d8d1c2"/>
  <g fill="none" stroke-width="5" stroke-linecap="round">
    <use href="#inner" stroke="#087f74"/>
    <use href="#outer" stroke="#b84e24"/>
    <use href="#outer" transform="translate(400 0) scale(-1 1)" stroke="#7645a0"/>
    <use href="#inner" transform="translate(400 0) scale(-1 1)" stroke="#2463aa"/>
    <path stroke="#087f74" d="M137 92v27m0 27v54m0 27v27m0 27v54"/>
    <path stroke="#b84e24" d="M179 173v27m0 108v27"/>
    <path stroke="#7645a0" d="M221 65v27m0 27v27m0 81v27m0 27v27"/>
    <path stroke="#2463aa" d="M263 65v108m0 27v108"/>
  </g>
  <g fill="none" stroke-width="5">
    <g style="--left:#087f74;--right:#b84e24">
      <use href="#positive" x="137" y="65"/>
      <use href="#negative" x="137" y="119"/>
      <use href="#positive" x="137" y="227"/>
      <use href="#negative" x="137" y="281"/>
    </g>
    <g style="--left:#b84e24;--right:#7645a0">
      <use href="#positive" x="179" y="92"/>
      <use href="#negative" x="179" y="146"/>
      <use href="#positive" x="179" y="200"/>
      <use href="#negative" x="179" y="254"/>
    </g>
    <g style="--left:#7645a0;--right:#2463aa">
      <use href="#positive" x="221" y="173"/>
      <use href="#negative" x="221" y="308"/>
    </g>
  </g>
</svg>

What I drew: A four-ring Brunnian link shown as a closed braid. All four rings are linked together, but remove any one and the remaining three can be separated.