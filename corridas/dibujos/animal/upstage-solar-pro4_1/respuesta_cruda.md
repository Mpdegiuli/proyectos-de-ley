```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="100%" height="100%">
  <defs>
    <radialGradient id="bg" cx="50%" cy="30%" r="80%">
      <stop offset="0%" stop-color="#3b6ea8"/>
      <stop offset="60%" stop-color="#264d73"/>
      <stop offset="100%" stop-color="#162940"/>
    </radialGradient>
    <linearGradient id="fur" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#9aa6b5"/>
      <stop offset="50%" stop-color="#6c788a"/>
      <stop offset="100%" stop-color="#3f4857"/>
    </linearGradient>
    <linearGradient id="coat" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#4a2a16"/>
      <stop offset="55%" stop-color="#6b3e23"/>
      <stop offset="100%" stop-color="#3a1f12"/>
    </linearGradient>
    <linearGradient id="trim" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#8a5226"/>
      <stop offset="100%" stop-color="#5c3419"/>
    </linearGradient>
    <radialGradient id="eye" cx="50%" cy="35%" r="50%">
      <stop offset="0%" stop-color="#e6c589"/>
      <stop offset="35%" stop-color="#8f5926"/>
      <stop offset="100%" stop-color="#2c1306"/>
    </radialGradient>
    <radialGradient id="iris" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#53220d"/>
      <stop offset="100%" stop-color="#1c0c04"/>
    </radialGradient>
    <radialGradient id="moon" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff3c8"/>
      <stop offset="100%" stop-color="#f3a83a"/>
    </radialGradient>
    <linearGradient id="stem" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6f8a3d"/>
      <stop offset="100%" stop-color="#3d5624"/>
    </linearGradient>
    <path id="petal" d="M 0,0 Q 6,-4 12,-9 Q 6,-13 0,-10 Q 4,-9 0,0 Z" fill="url(#petalFill)"/>
    <linearGradient id="petalFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#f3d35c"/>
      <stop offset="100%" stop-color="#b37a1e"/>
    </linearGradient>
  </defs>

  <style>
    .tw { animation: tw 4s infinite ease-in-out; }
    @keyframes tw {
      0%,100% { opacity: 0.85; }
      50% { opacity: 1; }
    }
    .nb { animation: nb 3.4s infinite ease-in-out; }
    @keyframes nb {
      0%,100% { transform: translateY(0); }
      50% { transform: translateY(-1.5px); }
    }
    .ws { animation: ws 5s infinite ease-in-out; transform-box: fill-box; transform-origin: 50% 50%; }
    @keyframes ws {
      0%,100% { transform: rotate(-1deg) scale(1); }
      50% { transform: rotate(1deg) scale(1.03); }
    }
    .fl { animation: fl 5.5s infinite ease-in-out; transform-box: fill-box; transform-origin: 50% 80%; }
    @keyframes fl {
      0%,100% { transform: rotate(-6deg); }
      50% { transform: rotate(6deg); }
    }
    .fb { animation: fb 5s infinite ease-in-out; transform-box: fill-box; transform-origin: 50% 55%; }
    @keyframes fb {
      0%,100% { transform: rotate(-1deg); }
      50% { transform: rotate(1.2deg); }
    }
    .twg { transform-box: fill-box; transform-origin: 50% 100%; }
  </style>

  <rect width="400" height="400" fill="url(#bg)"/>

  <!-- moon -->
  <g transform="translate(320,70)">
    <circle r="30" fill="url(#moon)"/>
    <circle cx="-8" cy="-6" r="5" fill="#fff3c8" opacity="0.5"/>
    <circle cx="7" cy="8" r="3" fill="#fff3c8" opacity="0.4"/>
    <circle r="2.5" cx="-4" cy="5" fill="#e7a11a" opacity="0.5"/>
  </g>

  <!-- clouds -->
  <g fill="#e9eef5" opacity="0.25">
    <path d="M 40,95 q 12,-10 25,-4 q 10,2 14,8 q 2,7 -4,10 q -5,2 -10,1 q -8,-1 -10,-5 q -6,-3 -9,-3 q -11,2 -15,-7 z"/>
    <path d="M 60,120 q 10,-8 22,-3 q 8,3 12,8 q 1,7 -5,8 q -4,1 -8,1 q -8,-1 -11,-4 q -5,-3 -8,-3 q -9,2 -12,-6 z" opacity="0.6"/>
  </g>

  <!-- background pine -->
  <g opacity="0.7" fill="#1f3324">
    <path d="M 40,200 q 20,-36 40,0 q -10,14 -20,30 q -10,16 -30,26 q -10,8 -20,-2 z"/>
    <path d="M 70,205 q 15,-28 30,0 q -8,10 -15,22 q -7,12 -25,24 q -8,6 -15,-3 z" opacity="0.7"/>
  </g>

  <!-- snow patch -->
  <path d="M 0,300 L 400,290 Q 400,360 200,370 Q 0,360 0,300 Z" fill="#eef3fb" opacity="0.45"/>

  <!-- foreground pine left -->
  <g fill="#16261a">
    <path d="M 60,225 q 14,-24 28,0 q -7,11 -14,21 q -6,13 -26,22 q -7,5 -18,-4 z"/>
    <path d="M 80,232 q 12,-20 24,0 q -6,9 -12,18 q -6,11 -22,19 q -6,4 -14,-3 z" opacity="0.8"/>
  </g>

  <!-- owl body -->
  <g class="fb">
    <g class="ws" transform="translate(200,250)">
      <path d="M -78,-40 Q -95,-5  -78,42 Q -50,60   0,60 Q 50,60   78,42 Q 95,-5   78,-40 Q 45,-70   0,-70 Q -45,-70 -78,-40 Z" fill="url(#fur)" stroke="#2b3440" stroke-width="1.5"/>
      <!-- belly feather curves -->
      <path d="M -60,-5 Q -40,-15 -20,-5" fill="none" stroke="#262f3a" stroke-width="2" opacity="0.4"/>
      <path d="M -20,-5 Q 0,-15 20,-5" fill="none" stroke="#262f3a" stroke-width="2" opacity="0.4"/>
      <path d="M 20,-5 Q 40,-15 60,-5" fill="none" stroke="#262f3a" stroke-width="2" opacity="0.4"/>
      <path d="M -65,15 Q -45,22 -25,15" fill="none" stroke="#262f3a" stroke-width="2" opacity="0.35"/>
      <path d="M -25,15 Q 0,22 25,15" fill="none" stroke="#262f3a" stroke-width="2" opacity="0.35"/>
      <path d="M 25,15 Q 45,22 65,15" fill="none" stroke="#262f3a" stroke-width="2" opacity="0.35"/>
      <!-- belly belly patch -->
      <path d="M -55,5 Q -30,18 0,20 Q 30,18 55,5 L 55,-5 Q 30,-2 0,-2 Q -30,-2 -55,-5 Z" fill="#9aa6b5" opacity="0.25"/>

      <!-- face disk -->
      <g fill="url(#fur)" stroke="#2b3440" stroke-width="1.2">
        <path d="M -55,-25 Q -70,-10 -55,10 Q -30,22 0,18 Q 30,22 55,10 Q 70,-10 55,-25 Q 30,-42 0,-44 Q -30,-42 -55,-25 Z"/>
        <!-- brow tufts -->
        <path d="M -68,-28 Q -82,-30 -70,-12"/>
        <path d="M 68,-28 Q 82,-30 70,-12"/>
        <!-- facial highlight -->
        <path d="M -45,-18 Q -20,-25 0,-24 Q 20,-25 45,-18 Q 30,-8 0,-6 Q -30,-8 -45,-18 Z" fill="#d8e0ea" opacity="0.18"/>
      </g>

      <!-- eyes -->
      <g>
        <g transform="translate(-28,-15)">
          <ellipse rx="14" ry="16" fill="url(#eye)" stroke="#1c0c04" stroke-width="1"/>
          <ellipse cx="-3" cy="3" rx="9" ry="11" fill="url(#iris)"/>
          <circle cx="-3" cy="-1" r="2.6" fill="#fff6d8"/>
          <circle cx="-3" cy="-1" r="1.2" fill="#ffffff"/>
        </g>
        <g transform="translate(28,-15)">
          <ellipse rx="14" ry="16" fill="url(#eye)" stroke="#1c0c04" stroke-width="1"/>
          <ellipse cx="3" cy="3" rx="9" ry="11" fill="url(#iris)"/>
          <circle cx="3" cy="-1" r="2.6" fill="#fff6d8"/>
          <circle cx="3" cy="-1" r="1.2" fill="#ffffff"/>
        </g>
        <!-- blink line -->
        <path d="M -28,1 Q -22,3 -16,1" fill="none" stroke="#1c0c04" stroke-width="1.2" opacity="0.6"/>
        <path d="M 16,1 Q 22,3 28,1" fill="none" stroke="#1c0c04" stroke-width="1.2" opacity="0.6"/>
      </g>

      <!-- beak -->
      <g>
        <path d="M -8,-2 L 0,9 L 8,-2 Z" fill="url(#trim)" stroke="#2e180d" stroke-width="1"/>
        <path d="M -3,-2 L 0,4 L 3,-2 Z" fill="#5c3419" opacity="0.6"/>
      </g>

      <!-- ear tufts -->
      <g fill="url(#fur)" stroke="#2b3440" stroke-width="1.2">
        <path d="M -48,-42 L -62,-72 L -38,-48 Z"/>
        <path d="M 48,-42 L 62,-72 L 38,-48 Z"/>
      </g>

      <!-- feet -->
      <g fill="url(#trim)" stroke="#2e180d" stroke-width="1">
        <path d="M -28,52 L -28,62 L -32,66 L -24,66 L -28,60 L -20,66 L -22,62 L -16,66 L -28,65 Z"/>
        <path d="M 28,52 L 28,62 L 24,66 L 32,66 L 28,60 L 20,66 L 22,62 L 16,66 L 28,65 Z"/>
      </g>
    </g>
  </g>

  <!-- snow flakes on head -->
  <g fill="#ffffff" opacity="0.85">
    <circle cx="200" cy="176" r="1.6"/>
    <circle cx="188" cy="182" r="1.1"/>
    <circle cx="212" cy="180" r="1.1"/>
    <circle cx="194" cy="190" r="0.9"/>
    <circle cx="206" cy="188" r="0.9"/>
  </g>

  <!-- branch -->
  <g fill="url(#stem)" stroke="#2a3a1a" stroke-width="1.5">
    <path d="M 40,270 Q 200,255 360,272 Q 370,282 360,288 Q 200,275 40,290 Q 30,280 40,270 Z" fill="url(#stem)"/>
    <path d="M 90,268 Q 70,256 55,266 Q 40,272 44,280 Q 60,274 80,278 Q 96,274 90,268 Z" fill="url(#stem)"/>
  </g>

  <!-- snow on branch -->
  <g fill="#ffffff" opacity="0.9">
    <path d="M 40,270 Q 90,267 150,265 Q 200,264 250,266 Q 320,269 360,272 Q 340,276 300,272 Q 200,270 100,272 Q 60,274 40,276 Q 39,272 40,270 Z"/>
  </g>

  <!-- twigs -->
  <g stroke="#2a3a1a" stroke-width="1.2" fill="none">
    <path d="M 130,265 Q 120,250 110,242"/>
    <path d="M 270,266 Q 280,252 288,246"/>
    <path d="M 200,264 Q 192,248 188,236"/>
  </g>
  <g class="tw">
    <g class="twg">
      <circle cx="116" cy="238" r="1.8" fill="#fff" opacity="0.9"/>
      <circle cx="122" cy="244" r="1.4" fill="#fff" opacity="0.8"/>
    </g>
    <g class="twg">
      <circle cx="284" cy="242" r="1.8" fill="#fff" opacity="0.9"/>
      <circle cx="278" cy="248" r="1.4" fill="#fff" opacity="0.8"/>
    </g>
  </g>

  <!-- snowflakes falling -->
  <g fill="#eaf2fb">
    <g class="tw"><circle class="nb" cx="120" cy="110" r="2" opacity="0.8"/></g>
    <g class="tw"><circle class="nb" cx="260" cy="140" r="2.2" opacity="0.8"/></g>
    <g class="tw"><circle class="nb" cx="80" cy="170" r="1.8" opacity="0.7"/></g>
    <g class="tw"><circle class="nb" cx="340" cy="180" r="2" opacity="0.7"/></g>
    <g class="tw"><circle class="nb" cx="180" cy="80" r="1.6" opacity="0.7"/></g>
    <g class="tw"><circle class="nb" cx="50" cy="60" r="2" opacity="0.6"/></g>
    <g class="tw"><circle class="nb" cx="360" cy="100" r="1.8" opacity="0.6"/></g>
  </g>

  <!-- toothed/serrated stem -->
  <g>
    <g class="fl">
      <path d="M 32,360 Q 36,330 38,300 Q 42,280 46,250 Q 50,225 52,210 Q 53,200 50,192 Q 51,195 53,200 Q 55,220 52,250 Q 48,280 44,300 Q 40,330 36,360 Z" fill="url(#stem)" stroke="#2a3a1a" stroke-width="1.2"/>
      <path d="M 52,260 Q 44,252 38,258 Q 46,262 52,260 Z" fill="#9aa6b5" opacity="0.5"/>
      <path d="M 50,230 Q 42,222 36,228 Q 44,232 50,230 Z" fill="#9aa6b5" opacity="0.5"/>
      <!-- tiny flowers on stem -->
      <g transform="translate(50,208)">
        <circle r="3" fill="url(#moon)" opacity="0.8"/>
        <circle cx="-1.5" cy="-1" r="0.8" fill="#fff3c8"/>
      </g>
      <g transform="translate(48,240)">
        <circle r="2.5" fill="url(#moon)" opacity="0.7"/>
      </g>
    </g>
  </g>

  <!-- foreground pine right -->
  <g fill="#16261a">
    <path d="M 340,220 q 12,-20 24,0 q -6,9 -12,18 q -6,12 -22,19 q -6,4 -14,-3 z"/>
    <path d="M 350,232 q 10,-16 20,0 q -5,7 -10,15 q -5,10 -20,16 q -5,3 -10,-2 z" opacity="0.8"/>
  </g>

  <!-- fallen snow flakes on ground -->
  <g fill="#ffffff" opacity="0.7">
    <circle cx="20" cy="340" r="1.2"/>
    <circle cx="50" cy="338" r="1"/>
    <circle cx="90" cy="342" r="1.4"/>
    <circle cx="130" cy="336" r="1"/>
    <circle cx="200" cy="340" r="1.2"/>
    <circle cx="250" cy="336" r="1"/>
    <circle cx="310" cy="342" r="1.3"/>
    <circle cx="360" cy="338" r="1"/>
    <circle cx="380" cy="344" r="1.1"/>
  </g>
</svg>
```