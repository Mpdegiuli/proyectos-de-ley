```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#141420"/>
  <defs>
    <g id="A">
      <circle cx="145" cy="145" r="60" fill="none" stroke="#141420" stroke-width="17"/>
      <circle cx="145" cy="145" r="60" fill="none" stroke="#e63946" stroke-width="9"/>
    </g>
    <g id="B">
      <circle cx="255" cy="145" r="60" fill="none" stroke="#141420" stroke-width="17"/>
      <circle cx="255" cy="145" r="60" fill="none" stroke="#4d7cfe" stroke-width="9"/>
    </g>
    <g id="C">
      <circle cx="255" cy="255" r="60" fill="none" stroke="#141420" stroke-width="17"/>
      <circle cx="255" cy="255" r="60" fill="none" stroke="#3fbf7f" stroke-width="9"/>
    </g>
    <g id="D">
      <circle cx="145" cy="255" r="60" fill="none" stroke="#141420" stroke-width="17"/>
      <circle cx="145" cy="255" r="60" fill="none" stroke="#f4c542" stroke-width="9"/>
    </g>
    <clipPath id="fixAD">
      <circle cx="121" cy="200" r="16"/>
      <circle cx="169" cy="200" r="16"/>
    </clipPath>
  </defs>

  <use href="#A"/>
  <use href="#B"/>
  <use href="#C"/>
  <use href="#D"/>

  <!-- red ring A passes over yellow ring D at their two crossings -->
  <use href="#A" clip-path="url(#fixAD)"/>

  <text x="200" y="378" text-anchor="middle" font-family="Georgia, serif" font-size="15" fill="#9aa0b5">a four-ring Brunnian link</text>
</svg>
```

What I drew: Four rings (red, blue, green, yellow) arranged in a closed square cycle on a dark canvas. Each ring overlaps only its two neighbors in the cycle, at exactly two points, and in both of those crossings the *same* ring is on top — exactly as in the Borromean rings. So any two rings that touch cross twice with consistent dominance, meaning no pair is linked; the diagonal pairs never touch at all. Remove any one ring and the dominance chain becomes an open hierarchy, so no three rings are linked either. But the over/under relation goes around the full cycle — blue over red, green over blue, yellow over green, and red over yellow (achieved by re-drawing the red ring on top at its two crossings with yellow, clipped to those crossing points) — so no ring can be slid off the others: all four together are inseparable. Each ring also carries a dark casing stroke so the "over" ring visually cuts the "under" ring at every crossing, making the weaving readable.