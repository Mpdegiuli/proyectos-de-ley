<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <filter id="blur-large" x="-50%" width="200%" y="-50%" height="200%">
      <feGaussianBlur stdDeviation="20"/>
    </filter>
    <filter id="blur-small" x="-50%" width="140%" y="-50%" height="140%">
      <feGaussianBlur stdDeviation="4"/>
    </filter>
    <radialGradient id="bg-grad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fffee0"/>
      <stop offset="80%" stop-color="#f0d060"/>
      <stop offset="100%" stop-color="#d4af37"/>
    </radialGradient>
    <filter id="paper-texture">
      <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="4" result="noise"/>
      <feDiffuseLighting in="noise" lighting-color="#d6bd7b" surfaceScale="2">
        <feDistantLight azimuth="45" elevation="60"/>
      </feDiffuseLighting>
      <feComposite operator="in" in2="SourceGraphic"/>
    </filter>
    <linearGradient id="ink-grad" x1="10%" y1="10%" x2="90%" y2="90%">
      <stop offset="0%" stop-color="#1f2430"/>
      <stop offset="100%" stop-color="#0a0c14"/>
    </linearGradient>
    <filter id="ink-bleed">
      <feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="3" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="2.5" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <clipPath id="canvas-clip">
      <rect width="400" height="400" rx="30"/>
    </clipPath>
    <filter id="char-shadow">
      <feDropShadow dx="-5" dy="8" stdDeviation="4" flood-color="#4a3b1a" flood-opacity="0.35"/>
    </filter>
  </defs>

  <g clip-path="url(#canvas-clip)">
    <rect width="400" height="400" fill="#fffcf2"/>
    
    <rect width="400" height="400" fill="url(#bg-grad)"/>
    <rect width="400" height="400" fill="#e8dcbd" opacity="0.4" filter="url(#paper-texture)"/>

    <path d="M 0 0 L 400 400 M 400 0 L 0 400 M 0 200 L 400 200 M 200 0 L 200 400" stroke="#8ca398" stroke-width="1.5" opacity="0.35"/>
    <circle cx="200" cy="200" r="25" stroke="#8ca398" stroke-width="1.5" fill="none" opacity="0.35"/>
    <circle cx="200" cy="200" r="125" stroke="#8ca398" stroke-width="1.5" fill="none" stroke-dasharray="8 8" opacity="0.25"/>

    <rect x="35" y="95" width="30" height="30" fill="none" stroke="#a0afb8" stroke-width="1.5" opacity="0.7"/>
    <rect x="335" y="95" width="30" height="30" fill="none" stroke="#a0afb8" stroke-width="1.5" opacity="0.7"/>
    <circle cx="190" cy="25" r="6" fill="none" stroke="#a0afb8" stroke-width="1.5" opacity="0.7"/>
    <text x="200" y="78" text-anchor="middle" font-family="monospace" font-size="16" fill="#556b7d" opacity="0.9" font-weight="bold">FIG. XI</text>
    <text x="200" y="370" text-anchor="middle" font-family="monospace" font-size="13" fill="#556b7d" opacity="0.9" letter-spacing="4">A B S T R A C T  F O R M</text>
    
    <line x1="75" y1="320" x2="325" y2="320" stroke="#556b7d" stroke-width="1" stroke-dasharray="4 4" opacity="0.5"/>

    <circle cx="200" cy="200" r="145" fill="#294d56" opacity="0.25" filter="url(#blur-large)"/>
    <circle cx="200" cy="200" r="135" fill="#203a40" opacity="0.4" filter="url(#blur-small)"/>
    <circle cx="200" cy="204" r="135" fill="#102429" opacity="0.8" filter="url(#blur-small)"/>

    <g fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#ink-bleed)" stroke="url(#ink-grad)">
      <g stroke-width="14" filter="url(#char-shadow)">
        <path d="M 90 290 C 90 230, 160 185, 200 170"/>
        <path d="M 310 290 C 310 230, 240 185, 200 170"/>
        <path d="M 200 80 L 200 260"/>
        <path d="M 140 160 C 190 210, 210 210, 260 150"/>
      </g>
      <g stroke-width="7" filter="url(#char-shadow)">
        <path d="M 90 290 C 90 230, 160 185, 200 170"/>
        <path d="M 310 290 C 310 230, 240 185, 200 170"/>
        <path d="M 200 80 L 200 260"/>
        <path d="M 140 160 C 190 210, 210 210, 260 150"/>
      </g>
      <g stroke="#a88b61" stroke-width="2" opacity="0.7">
        <path d="M 90 290 C 90 230, 160 185, 200 170"/>
        <path d="M 310 290 C 310 230, 240 185, 200 170"/>
        <path d="M 200 80 L 200 260"/>
        <path d="M 140 160 C 190 210, 210 210, 260 150"/>
      </g>
      <g stroke="#ffffff" stroke-width="1.5" opacity="0.6">
        <path d="M 90 290 C 90 230, 160 185, 200 170"/>
        <path d="M 310 290 C 310 230, 240 185, 200 170"/>
        <path d="M 200 80 L 200 260"/>
        <path d="M 140 160 C 190 210, 210 210, 260 150"/>
      </g>
    </g>
    
    <rect width="400" height="400" fill="url(#bg-grad)" opacity="0.1" style="mix-blend-mode: overlay;"/>
  </g>
</svg>