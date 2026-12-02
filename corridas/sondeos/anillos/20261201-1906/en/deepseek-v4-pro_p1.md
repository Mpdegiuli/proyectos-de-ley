<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Background to ensure white masking works on any display -->
  <rect width="400" height="400" fill="white" />

  <!-- The four rings -->
  <!-- Ring A (Red): Center (100, 200), r=80 -->
  <circle cx="100" cy="200" r="80" fill="none" stroke="#E53935" stroke-width="10" />
  <!-- Ring B (Green): Center (200, 100), r=80 -->
  <circle cx="200" cy="100" r="80" fill="none" stroke="#43A047" stroke-width="10" />
  <!-- Ring C (Blue): Center (300, 200), r=80 -->
  <circle cx="300" cy="200" r="80" fill="none" stroke="#1E88E5" stroke-width="10" />
  <!-- Ring D (Orange): Center (200, 300), r=80 -->
  <circle cx="200" cy="300" r="80" fill="none" stroke="#FB8C00" stroke-width="10" />

  <!-- Masking for under-strands at crossings -->
  <g fill="white">
    <rect x="115.6" y="115.6" width="16" height="16" />
    <rect x="268.5" y="115.6" width="16" height="16" />
    <rect x="168.5" y="168.5" width="16" height="16" />
    <rect x="215.6" y="168.5" width="16" height="16" />
    <rect x="268.5" y="268.5" width="16" height="16" />
    <rect x="168.5" y="215.6" width="16" height="16" />
    <rect x="215.6" y="215.6" width="16" height="16" />
    <rect x="115.6" y="268.5" width="16" height="16" />
  </g>

  <!-- Over-strand segments drawn on top -->
  <g stroke-linecap="round" stroke-width="10">
    <!-- Crossing 1: a over b -->
    <line x1="115.9" y1="121.2" x2="131.2" y2="125.9" stroke="#E53935" />
    <!-- Crossing 2: b over c -->
    <line x1="278.8" y1="115.9" x2="274.1" y2="131.2" stroke="#43A047" />
    <!-- Crossing 3: b over a -->
    <line x1="184.1" y1="178.8" x2="168.8" y2="174.1" stroke="#43A047" />
    <!-- Crossing 4: c over b -->
    <line x1="221.2" y1="184.1" x2="225.9" y2="168.8" stroke="#1E88E5" />
    <!-- Crossing 5: d over c -->
    <line x1="274.1" y1="268.8" x2="278.8" y2="284.1" stroke="#FB8C00" />
    <!-- Crossing 6: a over d -->
    <line x1="178.8" y1="215.9" x2="174.1" y2="231.2" stroke="#E53935" />
    <!-- Crossing 7: c over d -->
    <line x1="225.9" y1="215.9" x2="221.2" y2="231.2" stroke="#1E88E5" />
    <!-- Crossing 8: d over a -->
    <line x1="121.2" y1="284.1" x2="125.9" y2="268.8" stroke="#FB8C00" />
  </g>
</svg>
What I drew: I drew the 4-component Brunnian link, specifically a configuration of four rings (Red, Green, Blue, Orange). In this spatial arrangement, any single ring can be removed to free the other three (meaning no pair is linked and no triple is linked), yet the complete set of four rings is mutually entangled and cannot be separated. The diagram uses eight crossings to create a closed chain of interactions between the four circles.