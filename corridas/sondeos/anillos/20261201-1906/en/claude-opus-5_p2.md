```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <radialGradient id="bg" cx="50%" cy="45%" r="70%">
      <stop offset="0%" stop-color="#fbf8f0"/>
      <stop offset="100%" stop-color="#e9e3d5"/>
    </radialGradient>

    <clipPath id="tl"><rect x="85" y="85" width="115" height="115"/></clipPath>

    <g id="rA">
      <ellipse cx="200" cy="120" rx="95" ry="45" fill="none" stroke="#1e1e26" stroke-width="22"/>
      <ellipse cx="200" cy="120" rx="95" ry="45" fill="none" stroke="#d2493f" stroke-width="15"/>
      <ellipse cx="200" cy="120" rx="90.5" ry="40.5" fill="none" stroke="#f6b0a7" stroke-width="2.5" opacity=".85"/>
    </g>
    <g id="rB">
      <ellipse cx="280" cy="200" rx="45" ry="95" fill="none" stroke="#1e1e26" stroke-width="22"/>
      <ellipse cx="280" cy="200" rx="45" ry="95" fill="none" stroke="#e0a126" stroke-width="15"/>
      <ellipse cx="280" cy="200" rx="40.5" ry="90.5" fill="none" stroke="#f8dc9a" stroke-width="2.5" opacity=".85"/>
    </g>
    <g id="rC">
      <ellipse cx="200" cy="280" rx="95" ry="45" fill="none" stroke="#1e1e26" stroke-width="22"/>
      <ellipse cx="200" cy="280" rx="95" ry="45" fill="none" stroke="#2b9387" stroke-width="15"/>
      <ellipse cx="200" cy="280" rx="90.5" ry="40.5" fill="none" stroke="#9fdcd2" stroke-width="2.5" opacity=".85"/>
    </g>
    <g id="rD">
      <ellipse cx="120" cy="200" rx="45" ry="95" fill="none" stroke="#1e1e26" stroke-width="22"/>
      <ellipse cx="120" cy="200" rx="45" ry="95" fill="none" stroke="#7257c8" stroke-width="15"/>
      <ellipse cx="120" cy="200" rx="40.5" ry="90.5" fill="none" stroke="#c3b2f2" stroke-width="2.5" opacity=".85"/>
    </g>
  </defs>

  <rect width="400" height="400" fill="url(#bg)"/>

  <ellipse cx="200" cy="200" rx="150" ry="150" fill="none" stroke="#000" stroke-width="0" />

  <use href="#rD"/>
  <use href="#rC"/>
  <use href="#rB"/>
  <use href="#rA"/>

  <g clip-path="url(#tl)"><use href="#rD"/></g>

  <text x="200" y="372" text-anchor="middle" font-family="Georgia, serif" font-size="15" fill="#4a463d">
    Brunnian link, four rings
  </text>
  <text x="200" y="390" text-anchor="middle" font-family="Georgia, serif" font-size="10.5" fill="#7a7466">
    remove any one ring and the other three fall apart
  </text>
</svg>
```

What I drew: Four flattened rings — red (top), gold (right), teal (bottom), purple (left) — laid out in a square so that each ring overlaps its two neighbours at their tips, like a closed necklace of four loops. The crossings are chosen in a cyclic "over" pattern: red passes in front of gold at both of their crossings, gold in front of teal, teal in front of purple, and purple back in front of red. Because the over/under relation runs in a loop, no ring can simply be laid flat on top of (or beneath) the rest, yet every individual pair is genuinely unlinked and any three of them can be pulled apart and laid out in layers. That is the defining Brunnian property: all four hang together, but cut away any single ring and the remaining three instantly come undone — a four-component generalisation of the Borromean rings.