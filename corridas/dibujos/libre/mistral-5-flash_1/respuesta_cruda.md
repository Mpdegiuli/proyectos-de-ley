<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="sky" x2="0" y2="1">
      <stop stop-color="#090d27"/>
      <stop offset=".55" stop-color="#25345d"/>
      <stop offset="1" stop-color="#725477"/>
    </linearGradient>
    <radialGradient id="moon" cx=".35" cy=".3">
      <stop stop-color="#fffde2"/>
      <stop offset=".7" stop-color="#f7e8b0"/>
      <stop offset="1" stop-color="#d9bd83"/>
    </radialGradient>
    <linearGradient id="hill" x2="0" y2="1">
      <stop stop-color="#243b4c"/>
      <stop offset="1" stop-color="#101e2d"/>
    </linearGradient>
    <linearGradient id="path" x2="0" y2="1">
      <stop stop-color="#e7bd79" stop-opacity=".55"/>
      <stop offset="1" stop-color="#b58b69" stop-opacity=".08"/>
    </linearGradient>
    <filter id="glow" x="-200%" y="-200%" width="400%" height="400%">
      <feGaussianBlur stdDeviation="3" result="b"/>
      <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
    </filter>
    <filter id="soft" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="10"/>
    </filter>
  </defs>
  <rect width="400" height="400" fill="url(#sky)"/>
  <ellipse cx="306" cy="91" rx="67" ry="67" fill="#f9e8b0" opacity=".13" filter="url(#soft)"/>
  <g fill="#fff8d8">
    <circle cx="36" cy="49" r="1.4"/><circle cx="75" cy="91" r="1"/>
    <circle cx="125" cy="40" r="1.7"/><circle cx="169" cy="82" r="1.2"/>
    <circle cx="213" cy="35" r="1"/><circle cx="258" cy="122" r="1.5"/>
    <circle cx="354" cy="37" r="1.2"/><circle cx="372" cy="145" r="1.6"/>
    <circle cx="52" cy="151" r="1.2"/><circle cx="196" cy="139" r=".9"/>
    <circle cx="283" cy="27" r="1"/><circle cx="21" cy="111" r=".8"/>
    <circle cx="145" cy="116" r=".8"/><circle cx="338" cy="192" r="1"/>
    <circle cx="91" cy="27" r=".8"/><circle cx="231" cy="94" r="1.3"/>
  </g>
  <g stroke="#fff8d8" stroke-linecap="round">
    <path d="M107 71v10m-5-5h10" opacity=".8"/>
    <path d="M235 156v8m-4-4h8" opacity=".65"/>
    <path d="M38 191v8m-4-4h8" opacity=".55"/>
  </g>
  <circle cx="306" cy="86" r="43" fill="url(#moon)"/>
  <g fill="#bda777" opacity=".2">
    <ellipse cx="291" cy="70" rx="9" ry="6"/>
    <ellipse cx="322" cy="99" rx="12" ry="8"/>
    <circle cx="315" cy="59" r="5"/>
    <circle cx="286" cy="103" r="4"/>
  </g>
  <g fill="none" stroke="#d9d8e4" stroke-linecap="round" opacity=".16">
    <path d="M170 113q30-12 61 0t57-2" stroke-width="5"/>
    <path d="M15 133q25-9 49 0t45-1" stroke-width="4"/>
  </g>
  <path d="M0 245 52 181l29 34 52-79 61 91 43-53 55 65 48-84 60 82v85H0Z" fill="#1c2948"/>
  <path d="m81 215 52-79 22 33-20-9-13 20-11-4Z" fill="#a8afc4" opacity=".22"/>
  <path d="m290 239 50-84 25 35-20-12-11 15-13-5Z" fill="#a8afc4" opacity=".18"/>
  <path d="M0 271q70-42 139-13t133-4q65-35 128-4v150H0Z" fill="url(#hill)"/>
  <path d="M0 315q89-50 176-15t224-19v119H0Z" fill="#122b35"/>
  <g fill="#101d2c">
    <path d="M38 270h7v58h-7z"/><path d="m41 205-28 65h56Z"/>
    <path d="m42 225-23 51h46Z"/>
    <path d="M175 252h6v45h-6z"/><path d="m178 202-25 54h50Z"/>
    <path d="m178 222-19 41h38Z"/>
    <path d="M353 251h7v58h-7z"/><path d="m356 193-30 65h60Z"/>
    <path d="m356 218-23 47h46Z"/>
  </g>
  <path d="M107 311c38 19 62 30 38 47s-4 27 26 42h69c-68-25-82-43-39-58 30-11 12-22-12-31Z" fill="url(#path)"/>
  <ellipse cx="116" cy="306" rx="66" ry="18" fill="#f6bd68" opacity=".09" filter="url(#soft)"/>
  <g>
    <path d="M76 254h76v59H76Z" fill="#182238"/>
    <path d="m62 256 53-40 53 40Z" fill="#0d1529"/>
    <path d="M137 226v-22h12v33Z" fill="#11182a"/>
    <path d="M84 266h8v47h-8zm60 0h8v47h-8z" fill="#243149"/>
    <rect x="105" y="270" width="23" height="25" rx="2" fill="#ffd47d" filter="url(#glow)"/>
    <path d="M116.5 270v25m-11.5-12.5h23" stroke="#8c6244" stroke-width="2"/>
    <rect x="92" y="288" width="16" height="25" rx="7" fill="#0c1425"/>
    <circle cx="104" cy="301" r="1.2" fill="#d9a75f"/>
  </g>
  <g fill="#080f20">
    <path d="M267 355q-5-31 15-43 21 13 16 43Z"/>
    <circle cx="282" cy="305" r="13"/>
    <path d="m270 299 2-17 11 12m9 5-2-17-11 12Z"/>
    <path d="M295 348q31 5 24-19-3-10-12-5" fill="none" stroke="#080f20" stroke-width="8" stroke-linecap="round"/>
  </g>
  <g fill="#f7cf72" filter="url(#glow)">
    <circle cx="275" cy="304" r="1.2"/><circle cx="289" cy="304" r="1.2"/>
  </g>
  <g stroke="#294b45" stroke-width="2" fill="none">
    <path d="M50 400q0-35 8-54m-5 29-12-12m14 3 11-13"/>
    <path d="M337 400q-2-32-12-50m8 26 13-12m-16 3-9-14"/>
    <path d="M210 400q3-20-3-35m2 20 11-9"/>
  </g>
  <g>
    <g transform="translate(58 344)">
      <circle r="6" fill="#e8a1bd"/><circle cy="-8" r="6" fill="#f2bed0"/>
      <circle cx="8" cy="-2" r="6" fill="#f2bed0"/><circle cx="5" cy="7" r="6" fill="#e8a1bd"/>
      <circle cx="-5" cy="7" r="6" fill="#e8a1bd"/><circle cx="-8" cy="-2" r="6" fill="#f2bed0"/>
      <circle r="4" fill="#f7d477"/>
    </g>
    <g transform="translate(325 350) scale(.8)">
      <circle r="6" fill="#aa9ade"/><circle cy="-8" r="6" fill="#c8bdf1"/>
      <circle cx="8" cy="-2" r="6" fill="#c8bdf1"/><circle cx="5" cy="7" r="6" fill="#aa9ade"/>
      <circle cx="-5" cy="7" r="6" fill="#aa9ade"/><circle cx="-8" cy="-2" r="6" fill="#c8bdf1"/>
      <circle r="4" fill="#f7d477"/>
    </g>
  </g>
  <g fill="#ffe99a" filter="url(#glow)">
    <circle cx="201" cy="272" r="2"><animate attributeName="opacity" values=".3;1;.3" dur="3s" repeatCount="indefinite"/></circle>
    <circle cx="238" cy="337" r="1.7"><animate attributeName="opacity" values="1;.2;1" dur="4s" repeatCount="indefinite"/></circle>
    <circle cx="26" cy="307" r="1.8"><animate attributeName="opacity" values=".2;1;.2" dur="3.5s" repeatCount="indefinite"/></circle>
    <circle cx="371" cy="291" r="1.5"/>
  </g>
  <path d="M0 382q52-17 98 2t97-1 103-2 102 4v15H0Z" fill="#091a24"/>
  <g stroke="#1d3d3d" stroke-linecap="round">
    <path d="m18 400 4-18m10 18-2-12m302 12 4-17m11 17-2-11" stroke-width="2"/>
  </g>
</svg>