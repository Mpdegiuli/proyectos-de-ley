<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="heartGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#ff6d00" />
      <stop offset="60%" stop-color="#ff004c" />
      <stop offset="100%" stop-color="#1a0435" />
    </radialGradient>

    <linearGradient id="grad1" x1="0" y1="0" x2="200" y2="300" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#00f260" />
      <stop offset="100%" stop-color="#0575e6" />
    </linearGradient>

    <linearGradient id="grad2" x1="400" y1="50" x2="150" y2="350" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#ff9966" />
      <stop offset="100%" stop-color="#ff5e62" />
    </linearGradient>

    <linearGradient id="spiritRay" x1="50%" y1="100%" x2="50%" y2="0%">
      <stop offset="0%" stop-color="#6a00ff" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>

    <mask id="chaosMask">
      <rect width="400" height="400" fill="#ffffff" />
      <circle cx="200" cy="200" r="70" fill="#000000" />
      <circle cx="200" cy="200" r="30" fill="#ffffff" />
    </mask>

    <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#57f7e5" />
    </marker>
  </defs>

  <rect width="400" height="400" fill="#050214" />

  <rect x="0" y="0" width="400" height="400" fill="url(#heartGlow)" opacity="0.6" />

  <g opacity="0.4">
    <rect x="20" y="20" width="80" height="100" fill="#00f260" mask="url(#chaosMask)" />
    <rect x="180" y="40" width="120" height="60" fill="#0575e6" mask="url(#chaosMask)" />
    <rect x="300" y="180" width="60" height="120" fill="#ff9966" mask="url(#chaosMask)" />
    <rect x="80" y="220" width="90" height="130" fill="#ff5e62" mask="url(#chaosMask)" />
    <rect x="340" y="310" width="40" height="80" fill="#8427e2" mask="url(#chaosMask)" />
    <rect x="10" y="300" width="70" height="60" fill="#ffed5b" mask="url(#chaosMask)" />
    <rect x="220" y="130" width="100" height="250" fill="#006eff" mask="url(#chaosMask)" opacity="0.5" />
    <rect x="50" y="150" width="130" height="50" fill="#ff0066" mask="url(#chaosMask)" />
  </g>

  <g fill="none" stroke="#57f7e5" stroke-width="2.5" stroke-linecap="round" marker-end="url(#arrow)">
    <path d="M 40 320 C 100 220, 120 250, 165 210" />
    <path d="M 360 300 C 300 200, 280 240, 250 215" />
    <path d="M 80 50 C 120 120, 150 130, 170 175" />
    <path d="M 380 40 C 300 60, 280 120, 240 175" />
    <path d="M 340 40 C 280 70, 280 120, 240 175" opacity="0.4"/>
    <path d="M 20 120 C 60 150, 120 180, 170 195" />
    <path d="M 380 180 C 320 180, 280 190, 245 195" />
  </g>

  <g stroke="#ffffff" stroke-width="1" stroke-dasharray="3 6" opacity="0.5">
    <line x1="60" y1="50" x2="320" y2="380" />
    <line x1="320" y1="40" x2="60" y2="370" />
    <line x1="380" y1="120" x2="50" y2="320" />
    <line x1="30" y1="150" x2="350" y2="380" />
  </g>

  <g transform="translate(200, 200)">
    <circle cx="0" cy="0" r="170" stroke="white" fill="none" stroke-width="0.5" opacity="0.15"/>
    <circle cx="0" cy="0" r="140" stroke="white" fill="none" stroke-width="0.5" opacity="0.25"/>
  </g>

  <g fill="none" stroke="#ffffff" stroke-linecap="round" stroke-width="2" opacity="0.9">
    <path d="M 200 200 m -130 0 a 130 115 0 1 0 260 0 a 130 115 0 1 0 -260 0" stroke-dasharray="820" stroke-dashoffset="820" transform="rotate(-90 200 200)" style="filter: drop-shadow(0 0 6px rgba(255, 255, 255, 0.8)); animation: draw 3s ease-out forwards infinite alternate;">
      <animate attributeName="stroke-dashoffset" from="820" to="0" dur="3s" begin="0s" fill="freeze" />
    </path>
    
    <path d="M 200 200 m -115 0 a 115 125 0 0 1 230 0 a 115 125 0 0 1 -230 0" stroke="none" stroke-width="6" stroke-dasharray="0 508" style="animation: dash 2s linear 3s infinite;">
      <animate attributeName="stroke-dasharray" values="0 508; 150 358; 0 508" dur="2s" begin="3s" repeatCount="indefinite" />
      <set attributeName="stroke" to="url(#spiritRay)" begin="3s" />
    </path>
  </g>

  <circle cx="330" cy="130" r="1.5" fill="#ffffff" />
  <circle cx="270" cy="280" r="1.5" fill="#ffffff" />
  <circle cx="335" cy="320" r="2.5" fill="#ffffff" />
  <circle cx="65" cy="260" r="2" fill="#ffed5b" />
  <circle cx="150" cy="65" r="3" fill="#57f7e5" />
  <circle cx="140" cy="340" r="1.5" fill="#ff5e62" />
  <circle cx="90" cy="190" r="1.5" fill="#ffffff" opacity="0.9" />

  <circle cx="180" cy="180" r="85" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.05" />
  <circle cx="220" cy="220" r="85" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.05" />
  <circle cx="180" cy="220" r="85" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.05" />
  <circle cx="220" cy="180" r="85" fill="none" stroke="#ffffff" stroke-width="6" opacity="0.05" />

  <ellipse cx="200" cy="200" rx="70" ry="75" fill="none" stroke="#ffffff" stroke-width="1.5" opacity="0.9" style="filter: drop-shadow(0 0 8px rgba(255, 255, 255, 0.4));" />
  <ellipse cx="200" cy="200" rx="35" ry="65" fill="#ffffff" filter="blur(12px)" opacity="0.8" />
  <ellipse cx="200" cy="200" rx="35" ry="65" fill="url(#heartGlow)" />
</svg>