```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg" >
  <defs>
    <radialGradient id="sunGradient" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#FFD93B"/>
      <stop offset="100%" stop-color="#F28C28"/>
    </radialGradient>
    <linearGradient id="skyGradient" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#87CEEB"/>
      <stop offset="100%" stop-color="#005f73"/>
    </linearGradient>
    <linearGradient id="mountainGradient" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4A6D7C"/>
      <stop offset="100%" stop-color="#1F314A"/>
    </linearGradient>
    <linearGradient id="treeTrunkGradient" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8B5E3C"/>
      <stop offset="100%" stop-color="#543D24"/>
    </linearGradient>
    <radialGradient id="leavesGradient" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#2E7D32"/>
      <stop offset="100%" stop-color="#145214"/>
    </radialGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%" >
      <feDropShadow dx="2" dy="2" stdDeviation="2" flood-color="rgba(0,0,0,0.4)" />
    </filter>
  </defs>

  <!-- Sky -->
  <rect width="400" height="400" fill="url(#skyGradient)" />

  <!-- Sun -->
  <circle cx="320" cy="80" r="50" fill="url(#sunGradient)" filter="url(#shadow)" />

  <!-- Mountains -->
  <path d="M 50 350 L 120 220 L 190 350 Z" fill="url(#mountainGradient)" filter="url(#shadow)" />
  <path d="M 140 350 L 220 180 L 300 350 Z" fill="url(#mountainGradient)" filter="url(#shadow)" />
  <path d="M 250 350 L 320 230 L 380 350 Z" fill="url(#mountainGradient)" filter="url(#shadow)" />

  <!-- Mountain snowcaps -->
  <path d="M 120 220 L 105 240 L 135 240 Z" fill="#FFF" opacity="0.8" />
  <path d="M 220 180 L 205 210 L 235 210 Z" fill="#FFF" opacity="0.8" />
  <path d="M 320 230 L 305 250 L 335 250 Z" fill="#FFF" opacity="0.8" />

  <!-- Ground -->
  <rect y="350" width="400" height="50" fill="#3B5229" />

  <!-- Trees -->
  <!-- Tree 1 -->
  <rect x="70" y="320" width="15" height="40" fill="url(#treeTrunkGradient)" filter="url(#shadow)" />
  <polygon points="77 315 50 350 104 350" fill="url(#leavesGradient)" filter="url(#shadow)" />
  <polygon points="77 295 58 320 96 320" fill="url(#leavesGradient)" filter="url(#shadow)" />
  <polygon points="77 277 65 295 90 295" fill="url(#leavesGradient)" filter="url(#shadow)" />

  <!-- Tree 2 -->
  <rect x="300" y="310" width="13" height="45" fill="url(#treeTrunkGradient)" filter="url(#shadow)" />
  <polygon points="306 310 283 360 329 360" fill="url(#leavesGradient)" filter="url(#shadow)" />
  <polygon points="306 285 290 315 322 315" fill="url(#leavesGradient)" filter="url(#shadow)" />
  <polygon points="306 270 298 285 314 285" fill="url(#leavesGradient)" filter="url(#shadow)" />

  <!-- Small hill -->
  <ellipse cx="200" cy="370" rx="70" ry="30" fill="#2E462B" />

  <!-- Bird - minimalistic -->
  <path d="M180 120 q10 -15 20 0 q10 -15 20 0" stroke="#222" stroke-width="2" fill="none" />

  <!-- Clouds -->
  <ellipse cx="100" cy="90" rx="30" ry="18" fill="white" opacity="0.8" />
  <ellipse cx="140" cy="90" rx="25" ry="17" fill="white" opacity="0.8" />
  <ellipse cx="120" cy="80" rx="28" ry="20" fill="white" opacity="0.9" />
  
  <ellipse cx="250" cy="60" rx="40" ry="25" fill="white" opacity="0.7" />
  <ellipse cx="290" cy="60" rx="30" ry="20" fill="white" opacity="0.8" />
  <ellipse cx="270" cy="50" rx="35" ry="22" fill="white" opacity="0.85" />
</svg>
```