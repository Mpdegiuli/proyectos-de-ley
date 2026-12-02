```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bodyGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#FF6F61;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#FFB347;stop-opacity:1" />
    </linearGradient>
    <linearGradient id="wingGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#4ECDC4;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#556270;stop-opacity:1" />
    </linearGradient>
    <linearGradient id="eyeGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" style="stop-color:#FFFFFF;stop-opacity:1" />
      <stop offset="100%" style="stop-color:#000000;stop-opacity:1" />
    </linearGradient>
  </defs>
  <circle cx="200" cy="200" r="150" fill="url(#bodyGradient)" />
  <path d="M100 200 Q150 100 200 200 T300 200" fill="none" stroke="url(#wingGradient)" stroke-width="20" />
  <circle cx="150" cy="150" r="30" fill="url(#eyeGradient)" />
  <circle cx="250" cy="150" r="30" fill="url(#eyeGradient)" />
  <path d="M200 250 Q180 300 200 350 T220 300" fill="none" stroke="#000000" stroke-width="10" />
  <path d="M200 250 Q220 300 200 350 T180 300" fill="none" stroke="#000000" stroke-width="10" />
  <path d="M180 220 Q200 200 220 220" fill="none" stroke="#FFFFFF" stroke-width="5" />
</svg>
```