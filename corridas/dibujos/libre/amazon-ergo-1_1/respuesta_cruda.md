<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <title>La ballena que soñaba sobre el mar</title>
  <defs>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="100%">
      <stop stop-color="#101832"/>
      <stop offset=".55" stop-color="#414568"/>
      <stop offset="1" stop-color="#cf7f78"/>
    </linearGradient>
    <linearGradient id="sea" x1="0" y1="0" x2="0" y2="100%">
      <stop stop-color="#26344f"/>
      <stop offset="1" stop-color="#0b152b"/>
    </linearGradient>
    <linearGradient id="whale" x1="0" y1="0" x2="80%" y2="100%">
      <stop stop-color="#b7d2dc"/>
      <stop offset=".55" stop-color="#829bc0"/>
      <stop offset="1" stop-color="#596b96"/>
    </linearGradient>
    <linearGradient id="fin" x1="0" y1="0" x2="100%" y2="100%">
      <stop stop-color="#91abc7"/>
      <stop offset="1" stop-color="#53678e"/>
    </linearGradient>
    <radialGradient id="vignette">
      <stop offset="55%" stop-color="#070c20" stop-opacity="0"/>
      <stop offset="100%" stop-color="#070c20" stop-opacity=".5"/>
    </radialGradient>
    <filter id="soft"><feGaussianBlur stdDeviation="6"/></filter>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="150%">
      <feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#090f29" flood-opacity=".35"/>
    </filter>
  </defs>

  <rect width="400" height="400" fill="url(#sky)"/>
  <circle cx="318" cy="73" r="50" fill="#ffe8ba" opacity=".13" filter="url(#soft)"/>
  <circle cx="318" cy="73" r="34" fill="#ffe8bd"/>
  <circle cx="306" cy="62" r="6" fill="#d8c6ad" opacity=".25"/>
  <circle cx="329" cy="83" r="8" fill="#d8c6ad" opacity=".2"/>
  <circle cx="326" cy="55" r="3" fill="#d8c6ad" opacity=".25"/>

  <g fill="#fff1c9">
    <circle cx="42" cy="53" r="1.5"/>
    <circle cx="91" cy="34" r="1"/>
    <circle cx="151" cy="55" r="1.4"/>
    <circle cx="208" cy="30" r="1.2"/>
    <circle cx="261" cy="54" r="1.3"/>
    <circle cx="363" cy="36" r="1.4"/>
    <circle cx="374" cy="111" r="1"/>
    <circle cx="28" cy="139" r="1.1"/>
    <circle cx="244" cy="107" r="1"/>
    <path d="M66 87h8M70 83v8M278 82h6M281 79v6" stroke="#fff1c9" stroke-width="1.2" stroke-linecap="round"/>
  </g>
  <path d="M42 53L91 34L151 55L208 30" fill="none" stroke="#dbe2ff" stroke-width=".6" opacity=".25"/>

  <path d="M-20 225C42 202 91 234 151 216S263 206 420 225" fill="none" stroke="#e4e5f3" stroke-width="17" opacity=".08" filter="url(#soft)"/>
  <path d="M57 229L158 204L158 252Z" fill="#ffe6a3" opacity=".07"/>

  <g filter="url(#shadow)">
    <path d="M281 145C304 128 322 111 340 114C336 135 323 149 304 158C323 159 339 171 345 189C323 184 303 174 285 160Z" fill="#687da8"/>
    <path d="M52 148C72 108 126 91 188 96C248 101 285 126 298 157C266 188 199 201 137 183C100 173 71 162 52 148Z" fill="url(#whale)"/>
    <path d="M56 149C93 164 128 174 168 179C208 184 246 178 276 165C254 188 197 199 137 183C101 173 74 162 56 149Z" fill="#d5dce7" opacity=".38"/>
    <path d="M153 169C165 196 185 211 209 202C198 182 182 168 165 161Z" fill="url(#fin)"/>
    <path d="M164 177Q182 191 198 196" fill="none" stroke="#d2deea" stroke-width="1.5" opacity=".45"/>
    <path d="M72 123C105 99 157 99 198 105" fill="none" stroke="#e7f2f3" stroke-width="3" stroke-linecap="round" opacity=".28"/>
    <path d="M104 163Q121 172 139 177M112 156Q130 166 148 171M122 150Q138 159 155 164" fill="none" stroke="#536a94" stroke-width="1.2" opacity=".5"/>
    <circle cx="82" cy="136" r="3.6" fill="#17243e"/>
    <circle cx="83" cy="135" r="1" fill="#fff"/>
    <path d="M68 148Q80 155 94 149" fill="none" stroke="#354768" stroke-width="1.6" stroke-linecap="round"/>
  </g>

  <path d="M112 98C105 85 109 75 119 66M119 98C124 83 134 77 145 77" fill="none" stroke="#d9e8ef" stroke-width="2" stroke-linecap="round" opacity=".5"/>
  <g fill="#ffe7a6">
    <circle cx="119" cy="61" r="2"/>
    <circle cx="149" cy="75" r="1.8"/>
    <path d="M132 57h7M135.5 53.5v7" stroke="#ffe7a6" stroke-width="1.2" stroke-linecap="round"/>
  </g>

  <path d="M0 282Q48 273 95 284T190 282T290 283T400 278V400H0Z" fill="url(#sea)"/>
  <path d="M0 282Q48 273 95 284T190 282T290 283T400 278" fill="none" stroke="#e7b393" stroke-width="1.5" opacity=".35"/>

  <path d="M0 277Q34 248 75 275L96 286H0Z" fill="#17243a"/>
  <path d="M37 278L42 231H58L64 278Z" fill="#d7d4ce"/>
  <path d="M41 245H59L61 255H40Z" fill="#ad5e64"/>
  <rect x="40" y="220" width="20" height="12" rx="2" fill="#263349"/>
  <rect x="44" y="222" width="12" height="8" fill="#ffd77e"/>
  <path d="M37 220L50 210L63 220Z" fill="#202b3e"/>
  <circle cx="50" cy="210" r="2" fill="#ffd77e"/>

  <g fill="#18253b">
    <path d="M254 283V262L267 251L280 262V283Z"/>
    <path d="M282 284V267L292 258L303 267V284Z"/>
    <path d="M306 284V255H329V284Z"/>
    <path d="M332 284V266L342 257L353 266V282Q374 274 400 280V291H332Z"/>
  </g>
  <g fill="#ffd77e">
    <rect x="264" y="265" width="5" height="6" rx="1"/>
    <rect x="290" y="269" width="4" height="5" rx="1"/>
    <rect x="314" y="263" width="5" height="6" rx="1"/>
    <rect x="322" y="263" width="4" height="6" rx="1"/>
    <rect x="340" y="268" width="5" height="5" rx="1"/>
  </g>

  <g stroke-linecap="round">
    <path d="M285 300h47M302 312h28M276 326h57" stroke="#f5d4a2" stroke-width="2" opacity=".22"/>
    <path d="M24 318h61M44 333h39M18 359h73M298 350h67M320 371h42" stroke="#8195b5" stroke-width="2" opacity=".25"/>
    <path d="M114 297h43M253 288h25" stroke="#b7c5d2" stroke-width="1.5" opacity=".25"/>
  </g>

  <g>
    <path d="M150 320H250L226 345H176Z" fill="#d7a584"/>
    <path d="M150 320H200L176 345Z" fill="#f0d1aa"/>
    <path d="M200 320H250L226 345Z" fill="#b97f78"/>
    <path d="M150 320L200 320L186 330H229L200 320" fill="#f7dfba" opacity=".65"/>
    <circle cx="202" cy="307" r="5" fill="#1b263c"/>
    <path d="M198 312Q202 315 207 312L210 320H194Z" fill="#1b263c"/>
    <path d="M207 314L220 305" stroke="#1b263c" stroke-width="2.5" stroke-linecap="round"/>
    <circle cx="222" cy="302" r="7" fill="#ffd775" opacity=".2" filter="url(#soft)"/>
    <circle cx="222" cy="302" r="3.5" fill="#ffe39a"/>
  </g>
  <path d="M178 355h48M190 365h27" stroke="#e6b87f" stroke-width="2" stroke-linecap="round" opacity=".3"/>

  <rect width="400" height="400" fill="url(#vignette)" pointer-events="none"/>
</svg>