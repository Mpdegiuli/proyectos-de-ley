<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
<defs>
<radialGradient id="bg" cx="50%" cy="45%" r="72%">
<stop offset="0" stop-color="#1c2436"/><stop offset="1" stop-color="#080b11"/>
</radialGradient>
<mask id="ma">
<rect width="400" height="400" fill="#fff"/>
<g fill="#000"><circle cx="183.1" cy="183.1" r="12.5"/><circle cx="126.9" cy="126.9" r="12.5"/></g>
</mask>
<mask id="mb">
<rect width="400" height="400" fill="#fff"/>
<g fill="#000"><circle cx="216.9" cy="183.1" r="12.5"/><circle cx="273.1" cy="126.9" r="12.5"/></g>
</mask>
<mask id="mc">
<rect width="400" height="400" fill="#fff"/>
<g fill="#000"><circle cx="216.9" cy="216.9" r="12.5"/><circle cx="273.1" cy="273.1" r="12.5"/></g>
</mask>
<mask id="md">
<rect width="400" height="400" fill="#fff"/>
<g fill="#000"><circle cx="183.1" cy="216.9" r="12.5"/><circle cx="126.9" cy="273.1" r="12.5"/></g>
</mask>
</defs>

<rect width="400" height="400" fill="url(#bg)"/>

<g fill="none">
<g mask="url(#ma)">
<circle cx="200" cy="110" r="75" stroke="#080b11" stroke-width="19"/>
<circle cx="200" cy="110" r="75" stroke="#f2c14e" stroke-width="10"/>
<circle cx="200" cy="110" r="75" stroke="#fff3cf" stroke-width="2.5" opacity="0.35"/>
</g>
<g mask="url(#mb)">
<circle cx="290" cy="200" r="75" stroke="#080b11" stroke-width="19"/>
<circle cx="290" cy="200" r="75" stroke="#4ecdc4" stroke-width="10"/>
<circle cx="290" cy="200" r="75" stroke="#dffaf7" stroke-width="2.5" opacity="0.35"/>
</g>
<g mask="url(#mc)">
<circle cx="200" cy="290" r="75" stroke="#080b11" stroke-width="19"/>
<circle cx="200" cy="290" r="75" stroke="#ff6b6b" stroke-width="10"/>
<circle cx="200" cy="290" r="75" stroke="#ffe0e0" stroke-width="2.5" opacity="0.35"/>
</g>
<g mask="url(#md)">
<circle cx="110" cy="200" r="75" stroke="#080b11" stroke-width="19"/>
<circle cx="110" cy="200" r="75" stroke="#a78bfa" stroke-width="10"/>
<circle cx="110" cy="200" r="75" stroke="#ece4ff" stroke-width="2.5" opacity="0.35"/>
</g>
</g>
</svg>

What I drew: A four-component Brunnian link — four equal circular rings (gold on top, teal right, coral bottom, violet left) whose centers sit at the compass points of a square, each ring overlapping only its two neighbours. The crossings follow a single cyclic rule: gold passes over teal at both of their crossings, teal over coral, coral over violet, and violet over gold. Because each pair crosses twice with the same ring on top, no two rings are actually linked (linking number zero), yet the cycle of "over" relations cannot be realized by any stacking order, so all four hold together. Cut and remove any one ring and the remaining three become a simple linear stack that falls completely apart — the defining Brunnian property, the four-ring generalization of the Borromean rings. The over/under breaks are made with per-ring masks, and each band has a dark casing plus a faint highlight so the weave reads clearly against the deep blue-black ground.