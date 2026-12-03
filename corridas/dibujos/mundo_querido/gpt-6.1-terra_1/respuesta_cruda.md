<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <linearGradient id="space" x2="0" y2="1">
      <stop stop-color="#102d4b"/>
      <stop offset="1" stop-color="#071b31"/>
    </linearGradient>
    <linearGradient id="sky" x2="0" y2="1">
      <stop stop-color="#92dce3"/>
      <stop offset="1" stop-color="#e2f4d8"/>
    </linearGradient>
    <linearGradient id="land" x2="0" y2="1">
      <stop stop-color="#76be83"/>
      <stop offset="1" stop-color="#2d8067"/>
    </linearGradient>
    <linearGradient id="river" x2="1" y2="1">
      <stop stop-color="#b8eae2"/>
      <stop offset="1" stop-color="#65c4cf"/>
    </linearGradient>
    <clipPath id="world"><circle cx="200" cy="195" r="151"/></clipPath>
  </defs>

  <rect width="400" height="400" fill="url(#space)"/>
  <g fill="#d5f4e8" opacity=".8">
    <circle cx="39" cy="81" r="1.5"/><circle cx="79" cy="37" r="1"/>
    <circle cx="160" cy="25" r="1.3"/><circle cx="303" cy="40" r="1.5"/>
    <circle cx="359" cy="92" r="1"/><circle cx="373" cy="211" r="1.5"/>
    <circle cx="344" cy="310" r="1.2"/><circle cx="291" cy="365" r="1.5"/>
    <circle cx="125" cy="371" r="1"/><circle cx="41" cy="289" r="1.4"/>
    <circle cx="24" cy="176" r="1"/><circle cx="370" cy="146" r="1"/>
  </g>
  <g stroke="#c4e9df" stroke-width="1" opacity=".65">
    <path d="M49 125v8m-4-4h8M351 245v8m-4-4h8M93 335v8m-4-4h8"/>
  </g>
  <ellipse cx="200" cy="195" rx="182" ry="67" fill="none" stroke="#eccb89" stroke-width="1.2" opacity=".55" transform="rotate(-23 200 195)"/>
  <circle cx="200" cy="195" r="155" fill="#b2e9de" opacity=".12"/>
  <circle cx="200" cy="195" r="151" fill="url(#sky)"/>

  <g clip-path="url(#world)">
    <circle cx="271" cy="108" r="24" fill="#fff0b4" opacity=".5"/>
    <circle cx="271" cy="108" r="17" fill="#ffe59b"/>
    <g fill="#fff" opacity=".7">
      <path d="M83 119c3-8 12-10 19-5 5-11 20-10 24 1 9-2 15 3 16 9H78c0-3 2-5 5-5z"/>
      <path d="M204 91c3-6 10-7 15-3 4-8 15-8 19 1 7-1 11 2 12 7h-50c0-2 2-4 4-5z"/>
    </g>
    <g fill="none" stroke="#558d91" stroke-width="1.5" stroke-linecap="round">
      <path d="M151 108q5-5 10 0 5-5 10 0M181 121q4-4 8 0 4-4 8 0"/>
    </g>

    <path d="M42 194 104 140l25 22 35-42 50 66 33-35 36 29 27-30 48 45v62H42z" fill="#95c9bf"/>
    <path d="m138 151 26-31 26 34-13-6-12 4-9-7zM93 150l11-10 13 12-9-3-6 3z" fill="#e5f2e5" opacity=".8"/>
    <path d="M38 213q48-35 99-17 46-37 91-8 59-28 139 15v69H38z" fill="#8bc99a"/>
    <path d="M38 232q55-36 115-13 42-28 90-12 60-22 120 15v140H38z" fill="url(#land)"/>
    <path d="M183 213q26 4 26 14-1 10-19 17-21 9-17 21 5 11 32 14 27 4 26 20-1 20-39 49h47q30-28 26-47-3-18-36-25-29-7-23-15 3-5 20-13 19-10 12-20-8-12-35-15z" fill="url(#river)" opacity=".9"/>

    <g stroke="#f2f4df" stroke-linecap="round" stroke-linejoin="round">
      <path d="M112 197l2-60M294 201l-2-69" stroke-width="3"/>
      <g fill="#f9f7e6" stroke-width="1">
        <circle cx="114" cy="137" r="3"/>
        <path d="M114 135q-5-15-1-24 4 11 3 24zM117 138q14-8 23-5-8 7-22 8zM112 140q-7 14-15 17 3-11 13-19z"/>
        <circle cx="292" cy="132" r="3"/>
        <path d="M291 130q-4-15 0-23 4 10 3 23zM295 133q14-8 23-4-9 7-22 7zM290 135q-7 14-15 17 3-11 13-19z"/>
      </g>
    </g>

    <g>
      <path d="M241 200v-23l18-14 18 14v25z" fill="#f7e7c6"/>
      <path d="m237 178 22-18 22 18-3 3-19-15-19 15z" fill="#c76e5a"/>
      <rect x="255" y="186" width="8" height="15" rx="1" fill="#638b80"/>
      <rect x="245" y="181" width="6" height="6" fill="#8bc9cb"/>
      <rect x="268" y="181" width="6" height="6" fill="#8bc9cb"/>
      <path d="M281 205h29l-4-12h-24z" fill="#365f79" stroke="#d8eee3" stroke-width="1.5"/>
      <path d="M289 194l1 10m9-10 2 10m-19-5h26" fill="none" stroke="#9bcbd1" stroke-width=".8"/>
    </g>
    <g>
      <path d="M77 221v-27m0 12-10-10m10 3 9-10" fill="none" stroke="#765c4a" stroke-width="4" stroke-linecap="round"/>
      <circle cx="67" cy="191" r="12" fill="#438f70"/>
      <circle cx="85" cy="187" r="14" fill="#54a779"/>
      <circle cx="75" cy="181" r="15" fill="#65b982"/>
      <circle cx="83" cy="181" r="3" fill="#c9e79a"/>
      <circle cx="66" cy="188" r="2" fill="#c9e79a"/>
    </g>

    <path d="M41 275q50-25 105-8 51 15 95 0 64-24 121 8v84H41z" fill="#438e6b"/>
    <path d="M43 303q52-17 103-4 53 13 103-1 63-17 108 2v60H43z" fill="#2e795e"/>

    <g fill="none" stroke-linecap="round" stroke-width="7">
      <path d="M107 258q11 10 23 1" stroke="#b77853"/>
      <path d="M153 252q-11 15-23 7" stroke="#e9b894"/>
      <path d="M153 252q12 12 24 6" stroke="#e9b894"/>
      <path d="M200 257q-12 10-23 1" stroke="#855339"/>
      <path d="M200 257q11 10 24 1" stroke="#855339"/>
      <path d="M247 252q-12 14-23 6" stroke="#f1c7a7"/>
      <path d="M247 252q11 13 23 7" stroke="#f1c7a7"/>
      <path d="M293 258q-12 10-23 1" stroke="#b46f4e"/>
    </g>
    <g fill="none" stroke-linecap="round" stroke-width="6">
      <path d="M102 279l-2 18m12-18 4 18" stroke="#243f4e"/>
      <path d="M148 277l-2 20m12-20 3 20" stroke="#394c59"/>
      <path d="M195 282l-3 19m13-19 3 19" stroke="#263d49"/>
      <path d="M242 277l-2 20m12-20 3 20" stroke="#394c59"/>
      <path d="M288 279l-3 18m13-18 3 18" stroke="#243f4e"/>
    </g>
    <g>
      <path d="M98 252q9-6 18 0l4 29h-25z" fill="#e7ad58"/>
      <path d="M144 247q9-6 18 0l4 32h-25z" fill="#d76f62"/>
      <path d="M190 252q10-7 20 0l4 32h-28z" fill="#f0c66d"/>
      <path d="M238 247q9-6 18 0l4 32h-25z" fill="#7bbfc3"/>
      <path d="M284 252q9-6 18 0l4 29h-25z" fill="#bd92b2"/>
    </g>
    <g>
      <circle cx="107" cy="240" r="9" fill="#b77853"/>
      <path d="M98 240q-2-12 9-12 10 0 10 10-4-2-6-5-4 5-13 7z" fill="#263e42"/>
      <circle cx="153" cy="234" r="9" fill="#e9b894"/>
      <path d="M144 235q-3-12 8-13 11-1 11 11-6-1-9-5-3 5-10 7z" fill="#6b493c"/>
      <circle cx="200" cy="240" r="9" fill="#855339"/>
      <path d="M190 239q-1-11 10-11t10 11q-4-4-10-4t-10 4z" fill="#243b3a"/>
      <circle cx="247" cy="234" r="9" fill="#f1c7a7"/>
      <path d="M237 235q-2-13 10-13 12 0 10 13-5-1-10-7-3 5-10 7z" fill="#aa7150"/>
      <circle cx="293" cy="240" r="9" fill="#b46f4e"/>
      <path d="M283 240q-2-12 10-12t10 12q-4-1-6-5-5 4-14 5z" fill="#293b3c"/>
    </g>

    <g stroke="#a8d6a0" stroke-width="1.5" stroke-linecap="round">
      <path d="M80 320v-8m0 5-4-3m4 5 4-3M136 329v-8m0 5-4-3m4 4 4-3M270 327v-8m0 5-4-3m4 4 4-3M322 316v-8m0 5-4-3m4 4 4-3"/>
    </g>
    <g fill="#f9e5ae">
      <circle cx="80" cy="311" r="2.5"/><circle cx="136" cy="320" r="2.5"/>
      <circle cx="270" cy="318" r="2.5"/><circle cx="322" cy="307" r="2.5"/>
    </g>
    <g fill="#f4c4b1">
      <circle cx="111" cy="315" r="2"/><circle cx="249" cy="337" r="2"/>
      <circle cx="303" cy="329" r="2"/><circle cx="161" cy="337" r="2"/>
    </g>
  </g>
  <circle cx="200" cy="195" r="151" fill="none" stroke="#d8f4e5" stroke-width="2"/>
  <path d="M31 257q-10 13-7 20 6 15 48 10M329 103q39-8 46 4 4 8-8 20" fill="none" stroke="#eccb89" stroke-width="1.2" opacity=".75"/>
  <path d="M200 371c-9-6-15-10-15-16 0-5 7-8 15-1 8-7 15-4 15 1 0 6-6 10-15 16z" fill="#e8b58c"/>
</svg>