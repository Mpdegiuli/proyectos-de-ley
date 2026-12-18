<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#0e1129"/>
      <stop offset="55%" stop-color="#221c4a"/>
      <stop offset="100%" stop-color="#472b66"/>
    </linearGradient>
    <radialGradient id="moonGlow" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fff4c4" stop-opacity="0.75"/>
      <stop offset="45%" stop-color="#b8a8ff" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#b8a8ff" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="aura" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#5cf4e8" stop-opacity="0.28"/>
      <stop offset="60%" stop-color="#9e7bff" stop-opacity="0.1"/>
      <stop offset="100%" stop-color="#9e7bff" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="bodyGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#fffdff"/>
      <stop offset="55%" stop-color="#d7ccf2"/>
      <stop offset="100%" stop-color="#917ec4"/>
    </linearGradient>
    <linearGradient id="bodyBack" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#a898d6"/>
      <stop offset="100%" stop-color="#68589c"/>
    </linearGradient>
    <linearGradient id="maneGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#63f7eb"/>
      <stop offset="50%" stop-color="#b780ff"/>
      <stop offset="100%" stop-color="#ff7fa8"/>
    </linearGradient>
    <linearGradient id="wingFront" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="#5cf4e8" stop-opacity="0.9"/>
      <stop offset="50%" stop-color="#9d7bff" stop-opacity="0.75"/>
      <stop offset="100%" stop-color="#ff94b8" stop-opacity="0.7"/>
    </linearGradient>
    <linearGradient id="wingBack" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="#36b5c4" stop-opacity="0.65"/>
      <stop offset="100%" stop-color="#7c56b8" stop-opacity="0.55"/>
    </linearGradient>
    <linearGradient id="tailGrad" x1="0" y1="1" x2="1" y2="0">
      <stop offset="0%" stop-color="#6351a6"/>
      <stop offset="45%" stop-color="#b86fd1"/>
      <stop offset="100%" stop-color="#ff8c9e"/>
    </linearGradient>
    <linearGradient id="groundGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3b366e"/>
      <stop offset="55%" stop-color="#221e47"/>
      <stop offset="100%" stop-color="#14122e"/>
    </linearGradient>
    <radialGradient id="orb" cx="40%" cy="35%" r="60%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="45%" stop-color="#84fff1"/>
      <stop offset="100%" stop-color="#33c7c0" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="goldOrb" cx="40%" cy="35%" r="60%">
      <stop offset="0%" stop-color="#fffbe0"/>
      <stop offset="50%" stop-color="#ffd166"/>
      <stop offset="100%" stop-color="#ff9248" stop-opacity="0"/>
    </radialGradient>
  </defs>

  <!-- Sky Background -->
  <rect width="400" height="400" fill="url(#sky)"/>
  <circle cx="310" cy="78" r="76" fill="url(#moonGlow)"/>
  <circle cx="195" cy="215" r="145" fill="url(#aura)"/>

  <!-- Stars -->
  <g fill="#fff8dc">
    <circle cx="42" cy="48" r="1.5" opacity="0.8"/>
    <circle cx="88" cy="30" r="1" opacity="0.6"/>
    <circle cx="145" cy="52" r="1.6" opacity="0.85"/>
    <circle cx="215" cy="36" r="1.2" opacity="0.7"/>
    <circle cx="268" cy="48" r="1" opacity="0.65"/>
    <circle cx="362" cy="112" r="1.5" opacity="0.8"/>
    <circle cx="348" cy="168" r="1.1" opacity="0.6"/>
    <circle cx="54" cy="138" r="1.2" opacity="0.7"/>
    <circle cx="34" cy="212" r="1.5" opacity="0.75"/>
    <circle cx="372" cy="238" r="1.3" opacity="0.65"/>
    <path d="M180 62l2.2 6.2 6.2 2.2-6.2 2.2-2.2 6.2-2.2-6.2-6.2-2.2 6.2-2.2z" opacity="0.85"/>
    <path d="M62 88l1.6 4.4 4.4 1.6-4.4 1.6-1.6 4.4-1.6-4.4-4.4-1.6 4.4-1.6z" fill="#84fff1" opacity="0.8"/>
    <path d="M342 54l1.4 4 4 1.4-4 1.4-1.4 4-1.4-4-4-1.4 4-1.4z" fill="#ffd166" opacity="0.9"/>
  </g>

  <!-- Crescent Moon -->
  <path d="M316 48a30 30 0 1 0 24 44 24 24 0 1 1-24-44z" fill="#fff1bd"/>

  <!-- Distant Clouds -->
  <g fill="#322659" opacity="0.65">
    <path d="M0 292c28-14 58-10 82 2 24-18 68-18 96 0 26-10 56-6 78 6 28-16 74-14 102 4 16-8 30-8 42-4v100H0z"/>
  </g>
  <g fill="#261d4a" opacity="0.8">
    <path d="M0 326c40-20 82-12 114 4 38-22 96-18 134 2 34-16 84-16 116 2 14-6 26-6 36-2v68H0z"/>
  </g>

  <!-- Floating Mossy Island -->
  <ellipse cx="200" cy="340" rx="138" ry="26" fill="url(#groundGrad)"/>
  <path d="M62 340c22 36 86 48 138 44 52 4 116-8 138-44-24-16-80-22-138-22s-114 6-138 22z" fill="#171433"/>
  <path d="M78 336c34-16 88-20 122-20 34 0 88 4 122 20-26 12-74 16-122 16s-96-4-122-16z" fill="#2c4f63"/>
  <path d="M98 334c28-10 66-14 102-14 36 0 74 4 102 14-24 8-62 12-102 12s-78-4-102-12z" fill="#3a6e7a" opacity="0.65"/>

  <!-- Back Wing -->
  <path d="M162 208c-6-52 14-102 68-126-10 24-4 48 12 68-22 20-48 42-80 58z" fill="url(#wingBack)"/>
  <path d="M164 202c6-38 24-74 58-100" fill="none" stroke="#9cfdf5" stroke-width="1.2" opacity="0.5"/>

  <!-- Flowing Comet Tail -->
  <path d="M238 226c34-8 66 2 84-22 14-18 8-48-10-58 28 2 44 32 32 62-12 30-42 42-70 38-18-2-30-6-36-20z" fill="url(#tailGrad)"/>
  <path d="M244 234c38 4 74-10 92-36 16-24 12-56-6-72-2 22-8 42-28 54-18 12-38 20-58 24z" fill="url(#maneGrad)" opacity="0.72"/>
  <!-- Tail wisps & glowing spots -->
  <path d="M268 232c26-6 52-20 62-44" fill="none" stroke="#fff3c4" stroke-width="1.5" stroke-linecap="round" opacity="0.75"/>
  <circle cx="316" cy="186" r="5" fill="#7fffe9"/>
  <circle cx="328" cy="162" r="3.5" fill="#ffd166"/>
  <circle cx="295" cy="212" r="4" fill="#ff9bb8"/>
  <circle cx="332" cy="144" r="6" fill="url(#orb)"/>
  <circle cx="308" cy="146" r="4.5" fill="url(#goldOrb)"/>

  <!-- Back Legs (depth) -->
  <path d="M214 232c-4 18 4 36 10 52-8 14-18 26-18 38l14 2c4-14 14-26 20-40-4-16-8-34-8-52z" fill="url(#bodyBack)"/>
  <path d="M206 320l14 2c1 5-3 9-8 9-5 0-8-4-6-11z" fill="#3a3366"/>
  <path d="M148 242c-4 26-4 54-2 80l14 2c0-26 4-54 8-80z" fill="url(#bodyBack)"/>
  <path d="M146 320l14 2c0 6-3 9-8 9s-7-4-6-11z" fill="#3a3366"/>

  <!-- Main Body -->
  <path d="M126 184c14 16 20 34 26 46 28-14 66-12 90 2 18 10 20 32 4 44-22 16-74 14-100 0-18-10-28-24-30-42-2-18-2-36 10-50z" fill="url(#bodyGrad)"/>
  <!-- Belly soft highlight -->
  <path d="M146 258c24 14 64 14 86 2-12 14-58 18-86-2z" fill="#fffdff" opacity="0.55"/>
  <!-- Bioluminescent Flank Markings -->
  <path d="M180 232c14-4 28-2 42 6" fill="none" stroke="#5cf4e8" stroke-width="2.5" stroke-linecap="round" opacity="0.8"/>
  <path d="M190 242c12-2 22 0 32 6" fill="none" stroke="#ff8cb8" stroke-width="2" stroke-linecap="round" opacity="0.75"/>
  <circle cx="172" cy="236" r="2.6" fill="#5cf4e8"/>
  <circle cx="228" cy="244" r="2.2" fill="#ffd166"/>
  <circle cx="212" cy="226" r="2" fill="#ffd166"/>

  <!-- Front Legs (foreground) -->
  <!-- Near Hind Leg -->
  <path d="M226 226c14 10 20 28 18 48-6 18-18 32-18 48l16 2c2-16 14-30 20-48 2-20-6-42-22-52z" fill="url(#bodyGrad)"/>
  <path d="M226 320l16 2c1 6-3 10-9 10-5 0-9-4-7-12z" fill="#463a7d"/>
  <!-- Delicate ankle tuft -->
  <path d="M236 306c6 0 12 4 14 10-6 0-12-2-14-10z" fill="#63f7eb" opacity="0.85"/>

  <!-- Near Front Leg (gracefully lifted) -->
  <path d="M164 240c-6 16-14 26-26 36-8 6-14 14-14 24l12 4c2-8 6-14 14-18 14-8 24-22 30-42z" fill="url(#bodyGrad)"/>
  <path d="M124 298l12 4c-2 6-6 9-11 7-4-2-4-6-1-11z" fill="#463a7d"/>
  <path d="M132 286c4 6 6 10 2 14-6-2-6-8-2-14z" fill="#63f7eb" opacity="0.9"/>

  <!-- Front Translucent Moth Wing -->
  <path d="M166 210c10-46 58-92 124-96-6 26-2 46 10 64-28 2-52 14-64 34-24 12-52 14-70-2z" fill="url(#wingFront)"/>
  <!-- Scallop veins -->
  <g fill="none" stroke="#ffffff" stroke-linecap="round" opacity="0.65">
    <path d="M168 208c20-34 62-66 118-88" stroke-width="1.5"/>
    <path d="M174 210c24-22 64-36 112-38" stroke-width="1.2"/>
    <path d="M178 212c22-12 48-16 68-8" stroke-width="1"/>
  </g>
  <!-- Wing Eyespots -->
  <circle cx="256" cy="140" r="8" fill="#1e1b44" opacity="0.65"/>
  <circle cx="256" cy="140" r="5" fill="#7fffe9"/>
  <circle cx="254" cy="138" r="2" fill="#ffffff"/>
  <circle cx="236" cy="166" r="5.5" fill="#1e1b44" opacity="0.6"/>
  <circle cx="236" cy="166" r="3.2" fill="#ffd166"/>
  <circle cx="218" cy="186" r="3.2" fill="#ff94b8"/>

  <!-- Fluffy Neck Mane -->
  <path d="M128 176c20 4 40 20 46 42-14-4-24 2-28 14-12-8-22-4-28 6-6-18-6-42 10-62z" fill="url(#maneGrad)"/>
  <path d="M124 188c14 6 24 18 28 34-10-2-18 2-22 10-6-12-10-28-6-44z" fill="#fff3ff" opacity="0.45"/>

  <!-- Back Ear -->
  <path d="M124 156c6-20 18-32 32-38 0 18-6 34-18 46z" fill="#9c89cc"/>
  <path d="M128 154c4-14 12-24 22-28-2 12-6 22-14 30z" fill="#ff9bb8" opacity="0.65"/>

  <!-- Head -->
  <path d="M122 146c22 0 36 18 32 38-2 12-12 20-26 22-16 2-32-2-46-12-6-4-6-12 0-16 8-6 12-14 18-22 6-6 14-10 22-10z" fill="url(#bodyGrad)"/>
  <!-- Cheek Fluff -->
  <path d="M124 192c8 4 16 6 24 2-4 8-12 12-20 10-4-2-6-6-4-12z" fill="#d7ccf2"/>
  <!-- Front Ear -->
  <path d="M132 156c10-20 26-28 42-26-4 18-16 32-32 40z" fill="#e6defa"/>
  <path d="M136 156c8-14 20-20 30-18-4 12-12 22-24 28z" fill="#ff8db3" opacity="0.7"/>
  <!-- Ear tip tuft -->
  <path d="M174 130c8-4 14-4 18-2-6 6-12 8-18 2z" fill="#63f7eb"/>

  <!-- Face Details -->
  <!-- Forehead gem -->
  <path d="M102 156l4 6-4 6-4-6z" fill="#5cf4e8"/>
  <!-- Large luminous eye -->
  <ellipse cx="106" cy="175" rx="7.5" ry="9" fill="#1b143b"/>
  <ellipse cx="106" cy="176" rx="5.5" ry="6.5" fill="#ffb84d"/>
  <ellipse cx="105" cy="175" rx="3.4" ry="4.5" fill="#191033"/>
  <circle cx="103" cy="172" r="2.2" fill="#ffffff"/>
  <circle cx="108" cy="178" r="1" fill="#fff4c4"/>
  <path d="M98 168c4-3 10-3 15 1" fill="none" stroke="#30215e" stroke-width="1.8" stroke-linecap="round"/>
  <!-- Snout & smile -->
  <ellipse cx="79" cy="182" rx="3.8" ry="2.6" fill="#ff85a2"/>
  <path d="M80 185c2 6 8 8 14 4" fill="none" stroke="#4a397a" stroke-width="1.5" stroke-linecap="round"/>
  <!-- Cheek glow speckles -->
  <circle cx="118" cy="186" r="1.6" fill="#63f7eb"/>
  <circle cx="123" cy="189" r="1.2" fill="#ffd166"/>

  <!-- Antler-Fern Horns -->
  <g fill="none" stroke-linecap="round">
    <!-- Far Horn -->
    <path d="M114 148c-10-24-30-38-48-40 10-12 24-18 38-18" stroke="#6d5d9e" stroke-width="4"/>
    <path d="M82 114c-4-12-2-22 6-30" stroke="#6d5d9e" stroke-width="2.5"/>
    <!-- Near Horn -->
    <path d="M126 146c-4-28 8-54 30-72-18 2-32-2-42-12" stroke="#f0d9ff" stroke-width="4.5"/>
    <path d="M138 96c14-12 28-14 44-8" stroke="#f0d9ff" stroke-width="3"/>
    <path d="M116 146c-8-22-18-38-36-46" stroke="#f0d9ff" stroke-width="2.6"/>
  </g>
  <!-- Tethered Glowing Orbs on Horns -->
  <line x1="66" y1="108" x2="66" y2="128" stroke="#84fff1" stroke-width="0.9" opacity="0.7"/>
  <circle cx="66" cy="130" r="10" fill="url(#orb)"/>
  <circle cx="66" cy="130" r="3.6" fill="#ffffff"/>

  <line x1="180" y1="88" x2="180" y2="108" stroke="#ffd166" stroke-width="0.9" opacity="0.7"/>
  <circle cx="180" cy="110" r="10" fill="url(#goldOrb)"/>
  <circle cx="180" cy="110" r="3.5" fill="#fffce6"/>

  <circle cx="156" cy="74" r="6" fill="url(#orb)"/>
  <circle cx="88" cy="84" r="6" fill="url(#goldOrb)"/>
  <circle cx="114" cy="62" r="5" fill="url(#orb)"/>

  <!-- Foreground Mushrooms & Grass -->
  <g>
    <!-- Small glowing mushrooms under lifted paw -->
    <path d="M118 328v-12" stroke="#d8f3f0" stroke-width="2.2" stroke-linecap="round"/>
    <path d="M108 317c0-7 20-7 20 0z" fill="#5cf4e8"/>
    <circle cx="118" cy="316" r="11" fill="url(#orb)" opacity="0.45"/>

    <path d="M102 332v-8" stroke="#d8f3f0" stroke-width="1.8" stroke-linecap="round"/>
    <path d="M96 324c0-5 12-5 12 0z" fill="#ff94b8"/>

    <path d="M276 328v-10" stroke="#d8f3f0" stroke-width="2" stroke-linecap="round"/>
    <path d="M268 319c0-6 16-6 16 0z" fill="#ffd166"/>
    <circle cx="276" cy="318" r="9" fill="url(#goldOrb)" opacity="0.4"/>

    <!-- Grass tufts -->
    <path d="M148 332c-2-10-6-16-10-20 4 6 6 12 8 20zm8-2c0-10 4-16 8-20-2 8-4 14-4 20zm64 2c-2-8-6-14-10-16 4 4 6 10 8 16zm6 0c2-8 6-12 10-14-4 4-6 8-8 14zm34-2c0-10-4-16-8-18 4 6 6 12 6 18z" fill="#4cd9cb" opacity="0.8"/>
  </g>

  <!-- Floating Magic Spores -->
  <g>
    <circle cx="96" cy="246" r="5" fill="url(#orb)"/>
    <circle cx="288" cy="268" r="4.5" fill="url(#goldOrb)"/>
    <circle cx="316" cy="296" r="2.2" fill="#84fff1" opacity="0.8"/>
    <circle cx="72" cy="294" r="2" fill="#ffd166" opacity="0.85"/>
    <circle cx="204" cy="112" r="2.2" fill="#ff94b8" opacity="0.8"/>
    <circle cx="132" cy="108" r="1.8" fill="#84fff1" opacity="0.85"/>
    <circle cx="256" cy="84" r="1.8" fill="#fff4c4" opacity="0.8"/>
  </g>
</svg>