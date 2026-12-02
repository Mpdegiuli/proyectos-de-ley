<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
<rect width="400" height="400" fill="#1a1a2e"/>
<text x="200" y="30" text-anchor="middle" fill="#eee" font-family="serif" font-size="18">Brunnian Link (4 rings)</text>

<defs>
<clipPath id="cR"><circle cx="260" cy="200" r="90"/></clipPath>
<clipPath id="cT"><circle cx="200" cy="140" r="90"/></clipPath>
<clipPath id="cL"><circle cx="140" cy="200" r="90"/></clipPath>
<clipPath id="cB"><circle cx="200" cy="260" r="90"/></clipPath>
</defs>

<!-- Four rings interlinked in a Brunnian pattern -->
<!-- Base rings -->
<circle cx="200" cy="140" r="90" fill="none" stroke="#e63946" stroke-width="10"/>
<circle cx="260" cy="200" r="90" fill="none" stroke="#f4a261" stroke-width="10"/>
<circle cx="200" cy="260" r="90" fill="none" stroke="#2a9d8f" stroke-width="10"/>
<circle cx="140" cy="200" r="90" fill="none" stroke="#457b9d" stroke-width="10"/>

<!-- Overlapping segments to create weave pattern -->
<!-- Top (red) goes over Right at one crossing, under at other -->
<circle cx="260" cy="200" r="90" fill="none" stroke="#f4a261" stroke-width="10" clip-path="url(#cT)"/>
<circle cx="200" cy="140" r="90" fill="none" stroke="#e63946" stroke-width="10" clip-path="url(#cR)" stroke-dasharray="20 283 100 1000"/>

<!-- Right over Bottom -->
<circle cx="200" cy="260" r="90" fill="none" stroke="#2a9d8f" stroke-width="10" clip-path="url(#cR)"/>
<circle cx="260" cy="200" r="90" fill="none" stroke="#f4a261" stroke-width="10" clip-path="url(#cB)" stroke-dasharray="20 283 100 1000"/>

<!-- Bottom over Left -->
<circle cx="140" cy="200" r="90" fill="none" stroke="#457b9d" stroke-width="10" clip-path="url(#cB)"/>
<circle cx="200" cy="260" r="90" fill="none" stroke="#2a9d8f" stroke-width="10" clip-path="url(#cL)" stroke-dasharray="20 283 100 1000"/>

<!-- Left over Top -->
<circle cx="200" cy="140" r="90" fill="none" stroke="#e63946" stroke-width="10" clip-path="url(#cL)"/>
<circle cx="140" cy="200" r="90" fill="none" stroke="#457b9d" stroke-width="10" clip-path="url(#cT)" stroke-dasharray="20 283 100 1000"/>

<text x="200" y="385" text-anchor="middle" fill="#aaa" font-family="serif" font-size="12">Remove any ring and the rest fall apart</text>
</svg>

What I drew: A Brunnian link composed of four interlocked rings arranged in a symmetric cross/diamond pattern on a dark background. Each colored ring (red top, orange right, teal bottom, blue left) weaves alternately over and under its two neighbors in a pattern where the whole set is linked together, but removing any single ring would release all the others — the defining property of a Brunnian link.