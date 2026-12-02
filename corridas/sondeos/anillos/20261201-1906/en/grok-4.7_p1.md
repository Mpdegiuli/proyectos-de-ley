<svg xmlns="http://www.w3.org/2000/svg" width="400" height="400" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx="200" cy="200" r="250" gradientUnits="userSpaceOnUse">
      <stop offset="0" stop-color="#121a2b"/>
      <stop offset="0.68" stop-color="#121a2b"/>
      <stop offset="1" stop-color="#070a10"/>
    </radialGradient>
    <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="1.2" result="b"/>
      <feMerge>
        <feMergeNode in="b"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  <rect x="8" y="8" width="384" height="384" fill="none" stroke="#a7844a" stroke-width="1.25"/>
  <g fill="none" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)">
    <path stroke="#ff6b81" d="M176,58 L214,72 176,86 176,198 214,212 176,226 176,338 C128,338 108,280 108,198 C108,116 128,58 176,58 Z"/>
    <path stroke="#ffd166" d="M214,58 L176,72 214,86 252,100 214,114 214,142 252,156 214,170 214,198 176,212 214,226 214,254 252,268 214,282 214,310 252,324 214,338 L214,364 A16,16 0 0 1 198,380 L48,380 A22,22 0 0 1 26,358 Q12,200 26,42 A22,22 0 0 1 48,20 L198,20 A16,16 0 0 1 214,36 L214,58 Z"/>
    <path stroke="#2ec4b6" d="M252,58 L252,86 214,100 252,114 290,128 252,142 214,156 252,170 290,184 252,198 252,226 290,240 252,254 214,268 252,282 290,296 252,310 214,324 252,338 L252,364 A16,16 0 0 0 268,380 L360,380 A22,22 0 0 0 382,358 Q388,200 382,42 A22,22 0 0 0 360,20 L268,20 A16,16 0 0 0 252,36 L252,58 Z"/>
    <path stroke="#6ea8fe" d="M290,58 L290,114 252,128 290,142 290,170 252,184 290,198 290,226 252,240 290,254 290,282 252,296 290,310 290,338 C338,338 358,280 358,198 C358,116 338,58 290,58 Z"/>
  </g>
  <g fill="none" stroke="#121a2b" stroke-width="30" stroke-linecap="butt">
    <path d="M187,62 L203,68"/>
    <path d="M187,76 L203,82"/>
    <path d="M225,90 L241,96"/>
    <path d="M225,104 L241,110"/>
    <path d="M263,118 L279,124"/>
    <path d="M263,132 L279,138"/>
    <path d="M241,146 L225,152"/>
    <path d="M241,160 L225,166"/>
    <path d="M279,174 L263,180"/>
    <path d="M279,188 L263,194"/>
    <path d="M203,202 L187,208"/>
    <path d="M203,216 L187,222"/>
    <path d="M263,230 L279,236"/>
    <path d="M263,244 L279,250"/>
    <path d="M225,258 L241,264"/>
    <path d="M225,272 L241,278"/>
    <path d="M279,286 L263,292"/>
    <path d="M279,300 L263,306"/>
    <path d="M241,314 L225,320"/>
    <path d="M241,328 L225,334"/>
  </g>
  <g fill="none" stroke-width="9" stroke-linecap="butt" filter="url(#glow)">
    <g stroke="#ff6b81">
      <path d="M187,62 L203,68"/>
      <path d="M203,216 L187,222"/>
    </g>
    <g stroke="#ffd166">
      <path d="M187,76 L203,82"/>
      <path d="M225,90 L241,96"/>
      <path d="M241,160 L225,166"/>
      <path d="M203,202 L187,208"/>
      <path d="M225,258 L241,264"/>
      <path d="M241,328 L225,334"/>
    </g>
    <g stroke="#2ec4b6">
      <path d="M225,104 L241,110"/>
      <path d="M263,118 L279,124"/>
      <path d="M241,146 L225,152"/>
      <path d="M279,188 L263,194"/>
      <path d="M263,230 L279,236"/>
      <path d="M225,272 L241,278"/>
      <path d="M279,300 L263,306"/>
      <path d="M241,314 L225,320"/>
    </g>
    <g stroke="#6ea8fe">
      <path d="M263,132 L279,138"/>
      <path d="M279,174 L263,180"/>
      <path d="M263,244 L279,250"/>
      <path d="M279,286 L263,292"/>
    </g>
  </g>
</svg>

What I drew: Four rings in a Brunnian link, drawn as the closure of the pure braid commutator [σ₁², [σ₂², σ₃²]]. Rose and blue are the inner elongated rings; gold and teal are the large outer rings that sweep around them. Every band closes through the central weave, where the strands twist and untwist in canceling pairs. No two rings are linked, and no three are linked — each pair has linking number zero, and removing any one ring lets the other three fall apart into separate circles — yet all four together are inseparable.