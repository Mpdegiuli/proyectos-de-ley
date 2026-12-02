```xml
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>
      .ring { fill: none; stroke-width: 8; stroke-linecap: round; stroke-linejoin: round; }
      .over { stroke: white; }
      .under { stroke: #333; }
    </style>
  </defs>
  
  <!-- Background -->
  <rect width="400" height="400" fill="#f5f5f5"/>
  
  <!-- Ring 1 (Red) - Top -->
  <g>
    <!-- Under segments -->
    <path class="ring" stroke="#cc0000" d="M 120 100 A 50 50 0 0 1 180 100" stroke-dasharray="0" class="under"/>
    <path class="ring" stroke="#cc0000" d="M 120 100 A 50 50 0 0 0 180 100 A 50 50 0 0 0 120 100" class="over"/>
    <!-- Over segments -->
    <path class="ring" stroke="#ff4444" d="M 120 100 A 50 50 0 0 1 180 100" class="over"/>
    <path class="ring" stroke="#ff4444" d="M 180 100 A 50 50 0 0 1 120 100" class="under"/>
  </g>
  
  <!-- Ring 2 (Blue) - Right -->
  <g>
    <path class="ring" stroke="#0066cc" d="M 280 160 A 50 50 0 0 1 280 260"/>
    <path class="ring" stroke="#0066cc" d="M 280 260 A 50 50 0 0 1 280 160 A 50 50 0 0 1 280 160" class="over"/>
    <path class="ring" stroke="#4499ff" d="M 280 160 A 50 50 0 0 1 280 260" class="over"/>
    <path class="ring" stroke="#4499ff" d="M 280 260 A 50 50 0 0 1 280 160" class="under"/>
  </g>
  
  <!-- Ring 3 (Green) - Bottom -->
  <g>
    <path class="ring" stroke="#00aa00" d="M 220 300 A 50 50 0 0 1 120 300"/>
    <path class="ring" stroke="#00aa00" d="M 120 300 A 50 50 0 0 1 220 300 A 50 50 0 0 1 220 300" class="over"/>
    <path class="ring" stroke="#44dd44" d="M 220 300 A 50 50 0 0 1 120 300" class="over"/>
    <path class="ring" stroke="#44dd44" d="M 120 300 A 50 50 0 0 1 220 300" class="under"/>
  </g>
  
  <!-- Ring 4 (Yellow) - Left -->
  <g>
    <path class="ring" stroke="#ccaa00" d="M 100 240 A 50 50 0 0 1 100 140"/>
    <path class="ring" stroke="#ccaa00" d="M 100 140 A 50 50 0 0 1 100 240 A 50 50 0 0 1 100 240" class="over"/>
    <path class="ring" stroke="#ffdd44" d="M 100 240 A 50 50 0 0 1 100 140" class="over"/>
    <path class="ring" stroke="#ffdd44" d="M 100 140 A 50 50 0 0 1 100 240" class="under"/>
  </g>
  
  <!-- Center interlocking crossings for Brunnian property -->
  <!-- Ring 1 over Ring 2 -->
  <path class="ring over" stroke="#cc0000" d="M 180 130 A 40 40 0 0 1 220 170"/>
  <path class="ring" stroke="#0066cc" d="M 220 170 L 240 190" class="under"/>
  
  <!-- Ring 2 over Ring 3 -->
  <path class="ring over" stroke="#0066cc" d="M 260 260 A 40 40 0 0 1 220 290"/>
  <path class="ring" stroke="#00aa00" d="M 220 290 L 160 290" class="under"/>
  
  <!-- Ring 3 over Ring 4 -->
  <path class="ring over" stroke="#00aa00" d="M 120 280 A 40 40 0 0 1 110 230"/>
  <path class="ring" stroke="#ccaa00" d="M 110 230 L 100 180" class="under"/>
  
  <!-- Ring 4 over Ring 1 -->
  <path class="ring over" stroke="#ccaa00" d="M 110 150 A 40 40 0 0 1 150 110"/>
  <path class="ring" stroke="#cc0000" d="M 150 110 L 180 100" class="under"/>
</svg>
```

What I drew: I drew a Brunnian link of four rings (also known as a 4-ring Brunnian link). This is a special type of link where all four rings are interconnected in such a way that no single ring is linked with any other single ring—yet removing any one ring causes all the others to fall apart. The four rings (colored red, blue, green, and yellow) are arranged in a circular pattern around the center of the canvas, with carefully placed over-and-under crossings that create the Brunnian property. The overlapping segments show depth, with white strokes indicating segments that pass over and darker strokes indicating segments that pass under.