<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <title>Four rings, inseparable only together</title>
  <desc>A four-component Brunnian link, drawn as the closure of the pure braid [[sigma1 squared, sigma2 squared], sigma3 squared]. Breaks at crossings indicate which strand passes underneath.</desc>
  <defs>
    <g id="positive" fill="none" stroke-width="4" stroke-linecap="round">
      <path d="M36 0C26 0 10 14 0 14" stroke="var(--b)"/>
      <path d="M0 0C10 0 26 14 36 14" stroke="#f7f4ed" stroke-width="10"/>
      <path d="M0 0C10 0 26 14 36 14" stroke="var(--a)"/>
      <path d="M36 14C26 14 10 28 0 28" stroke="var(--a)"/>
      <path d="M0 14C10 14 26 28 36 28" stroke="#f7f4ed" stroke-width="10"/>
      <path d="M0 14C10 14 26 28 36 28" stroke="var(--b)"/>
    </g>
    <g id="negative" fill="none" stroke-width="4" stroke-linecap="round">
      <path d="M0 0C10 0 26 14 36 14" stroke="var(--a)"/>
      <path d="M36 0C26 0 10 14 0 14" stroke="#f7f4ed" stroke-width="10"/>
      <path d="M36 0C26 0 10 14 0 14" stroke="var(--b)"/>
      <path d="M0 14C10 14 26 28 36 28" stroke="var(--b)"/>
      <path d="M36 14C26 14 10 28 0 28" stroke="#f7f4ed" stroke-width="10"/>
      <path d="M36 14C26 14 10 28 0 28" stroke="var(--a)"/>
    </g>
    <g id="clear">
      <path d="M0 0H36V28H0Z" fill="#f7f4ed" stroke="#f7f4ed" stroke-width="10"/>
    </g>
  </defs>

  <path fill="#f7f4ed" d="M0 0H400V400H0Z"/>

  <g fill="none" stroke-width="4" stroke-linecap="round" stroke-linejoin="round">
    <path stroke="#d65a47" d="M146 60V340M146 60V54Q146 42 134 42H124Q112 42 112 54V346Q112 358 124 358H134Q146 358 146 346V340"/>
    <path stroke="#228a88" d="M182 60V340M182 60V38Q182 24 168 24H96Q82 24 82 38V362Q82 376 96 376H168Q182 376 182 362V340"/>
    <path stroke="#a47720" d="M218 60V340M218 60V38Q218 24 232 24H304Q318 24 318 38V362Q318 376 304 376H232Q218 376 218 362V340"/>
    <path stroke="#7862ad" d="M254 60V340M254 60V54Q254 42 266 42H276Q288 42 288 54V346Q288 358 276 358H266Q254 358 254 346V340"/>
  </g>

  <g transform="translate(146 60)" style="--a:#d65a47;--b:#228a88">
    <use href="#clear"/>
    <use href="#positive"/>
  </g>
  <g transform="translate(182 88)" style="--a:#228a88;--b:#a47720">
    <use href="#clear"/>
    <use href="#positive"/>
  </g>
  <g transform="translate(146 116)" style="--a:#d65a47;--b:#228a88">
    <use href="#clear"/>
    <use href="#negative"/>
  </g>
  <g transform="translate(182 144)" style="--a:#228a88;--b:#a47720">
    <use href="#clear"/>
    <use href="#negative"/>
  </g>
  <g transform="translate(218 172)" style="--a:#a47720;--b:#7862ad">
    <use href="#clear"/>
    <use href="#positive"/>
  </g>
  <g transform="translate(182 200)" style="--a:#228a88;--b:#a47720">
    <use href="#clear"/>
    <use href="#positive"/>
  </g>
  <g transform="translate(146 228)" style="--a:#d65a47;--b:#228a88">
    <use href="#clear"/>
    <use href="#positive"/>
  </g>
  <g transform="translate(182 256)" style="--a:#228a88;--b:#a47720">
    <use href="#clear"/>
    <use href="#negative"/>
  </g>
  <g transform="translate(146 284)" style="--a:#d65a47;--b:#228a88">
    <use href="#clear"/>
    <use href="#negative"/>
  </g>
  <g transform="translate(218 312)" style="--a:#a47720;--b:#7862ad">
    <use href="#clear"/>
    <use href="#negative"/>
  </g>
</svg>

What I drew: A four-ring Brunnian link: every pair and every triple can be separated completely, but all four together cannot. Each color traces one ring; gaps indicate undercrossings.