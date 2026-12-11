<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <radialGradient id="bg" cx=".46" cy=".38" r=".75">
      <stop stop-color="#174c4b"/>
      <stop offset="1" stop-color="#071f29"/>
    </radialGradient>
    <linearGradient id="gold" x1="0" y1="0" x2=".32" y2="1">
      <stop stop-color="#fff1bb"/>
      <stop offset=".28" stop-color="#f7d68a"/>
      <stop offset=".55" stop-color="#e7b965"/>
      <stop offset=".78" stop-color="#f8d990"/>
      <stop offset="1" stop-color="#c99043"/>
    </linearGradient>
    <pattern id="dots" width="8" height="8" patternUnits="userSpaceOnUse">
      <circle cx="2" cy="2" r=".55" fill="#bbd6b7" opacity=".13"/>
    </pattern>
    <pattern id="hatch" width="4" height="4" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">
      <path d="M0 0V4" stroke="#f5b76e" stroke-width=".8" opacity=".55"/>
    </pattern>
    <path id="letter" fill-rule="evenodd" d="M68 65H205C267 65 307 89 307 136C307 175 281 198 235 207C260 215 271 237 282 264C294 294 303 303 319 297C328 294 334 286 338 275L350 280C346 311 326 332 292 332C253 332 236 307 222 269C208 230 196 215 170 215H155V282C155 303 162 309 189 310V324H68V310C94 309 102 302 102 282V108C102 87 94 80 68 79ZM155 83V197H182C227 197 249 176 249 139C249 103 229 83 191 83Z"/>
    <g id="corner" fill="none" stroke="#d3ac67" stroke-width="1.1">
      <path d="M20 92V39Q20 20 39 20H92M28 84V43Q28 28 43 28H84"/>
      <path d="M20 69C20 44 45 44 45 20M28 78C28 52 52 52 52 28"/>
      <path d="M33 33Q57 36 63 63Q36 57 33 33Z" fill="#103b3c"/>
      <path d="M33 33L63 63M44 44L54 43M44 44L43 54"/>
      <path d="M64 28Q78 34 85 28Q78 22 64 28ZM28 64Q34 78 28 85Q22 78 28 64Z" fill="#d3ac67" stroke="none"/>
      <circle cx="20" cy="20" r="2.4" fill="#d3ac67"/>
      <circle cx="67" cy="67" r="1.6" fill="#d3ac67" stroke="none"/>
    </g>
    <g id="star">
      <path d="M0-16C1-4 3-2 12 0C3 2 1 4 0 16C-1 4-3 2-12 0C-3-2-1-4 0-16Z" fill="#edcb84"/>
      <path d="M0-7L2 0L0 7L-2 0Z" fill="#fff1be"/>
    </g>
    <g id="ornament" fill="none" stroke="#d6ae6a" stroke-width="1">
      <path d="M91 28H166Q180 28 187 35Q177 44 164 39Q156 36 162 33Q166 31 169 35M309 28H234Q220 28 213 35Q223 44 236 39Q244 36 238 33Q234 31 231 35"/>
      <path d="M111 35H150M250 35H289" opacity=".6"/>
      <path d="M185 32L200 23L215 32L200 41Z"/>
      <path d="M193 32L200 27L207 32L200 37Z" fill="#d6ae6a"/>
      <circle cx="102" cy="35" r="1.5" fill="#d6ae6a"/>
      <circle cx="298" cy="35" r="1.5" fill="#d6ae6a"/>
    </g>
  </defs>
  <rect width="400" height="400" fill="url(#bg)"/>
  <rect width="400" height="400" fill="url(#dots)"/>
  <rect x="12" y="12" width="376" height="376" rx="15" fill="none" stroke="#bc975c" stroke-width=".8"/>
  <rect x="16" y="16" width="368" height="368" rx="13" fill="none" stroke="#bc975c" stroke-width=".5" opacity=".5"/>
  <path d="M20 92V308M380 92V308M92 20H308M92 380H308" stroke="#d3ac67" fill="none"/>
  <path d="M28 94V173M28 227V306M372 94V173M372 227V306" stroke="#d3ac67" stroke-width=".8" fill="none"/>
  <use href="#corner"/>
  <use href="#corner" transform="translate(400 0) scale(-1 1)"/>
  <use href="#corner" transform="translate(0 400) scale(1 -1)"/>
  <use href="#corner" transform="translate(400 400) scale(-1 -1)"/>
  <use href="#ornament"/>
  <use href="#ornament" transform="translate(0 400) scale(1 -1)"/>
  <g fill="none" stroke="#d3ac67" stroke-width=".9">
    <path d="M28 156V180L36 200L28 220V244M372 156V180L364 200L372 220V244"/>
    <path d="M28 184L22 200L28 216M372 184L378 200L372 216"/>
  </g>
  <use href="#star" transform="translate(28 200) scale(.45 .65)"/>
  <use href="#star" transform="translate(372 200) scale(.45 .65)"/>
  <g fill="none" stroke="#8ab2a0" opacity=".21">
    <circle cx="200" cy="200" r="145" stroke-width=".7"/>
    <circle cx="200" cy="200" r="140" stroke-width=".5" stroke-dasharray="1 5"/>
    <circle cx="200" cy="200" r="132" stroke-width=".6"/>
  </g>
  <g transform="translate(-5 -3)">
    <use href="#letter" x="10" y="13" fill="#041b23" stroke="#041b23" stroke-width="8" stroke-linejoin="round"/>
    <use href="#letter" x="9" y="11" fill="#8c392b" stroke="#cf8950" stroke-width="2"/>
    <use href="#letter" x="9" y="11" fill="url(#hatch)"/>
    <use href="#letter" x="6" y="8" fill="#ad4a32"/>
    <use href="#letter" x="3" y="4" fill="#c46740"/>
    <use href="#letter" fill="#102e31" stroke="#102e31" stroke-width="7" stroke-linejoin="round"/>
    <use href="#letter" fill="url(#gold)" stroke="#ffdfa0" stroke-width="1.5"/>
    <use href="#letter" fill="none" stroke="#855126" stroke-width="5" opacity=".45"/>
    <use href="#letter" fill="none" stroke="#ffe4a2" stroke-width="1.5"/>
    <path d="M79 72H202C260 72 299 93 299 136C299 173 270 197 215 203M80 317H177M110 107V282M147 89V194M147 222V282" fill="none" stroke="#fff0b4" stroke-width="1.25" opacity=".9"/>
    <path d="M116 99Q116 82 100 77H144Q132 85 132 100V285Q132 304 146 312H101Q116 305 116 285Z" fill="#b47734" opacity=".45"/>
    <path d="M124 99V154M124 237V288" stroke="#85532d" stroke-width="1" fill="none"/>
    <path d="M124 106V150M124 242V284" stroke="#ffe5a2" stroke-width="2.5" fill="none"/>
    <g transform="translate(124 195)">
      <path d="M0-45C0-27-11-18-11 0S0 27 0 45C0 27 11 18 11 0S0-27 0-45Z" fill="#18423d" stroke="#ffdf91" stroke-width="1.5"/>
      <path d="M0-28Q-2-11-7 0Q-2 11 0 28Q2 11 7 0Q2-11 0-28Z" fill="none" stroke="#eac47a" stroke-width=".9"/>
      <use href="#star" transform="scale(.55 .95)"/>
      <circle cy="-34" r="1.4" fill="#ffdb8e"/>
      <circle cy="34" r="1.4" fill="#ffdb8e"/>
    </g>
    <path d="M207 78C261 78 285 104 285 137C285 170 265 188 228 196C257 181 267 162 267 137C267 111 253 90 207 78Z" fill="#bc803b" opacity=".65"/>
    <path d="M224 83C263 95 276 112 276 138C276 163 265 179 245 189" fill="none" stroke="#ffe6a2" stroke-width="1.6"/>
    <path d="M204 215C239 221 245 247 259 278C272 307 288 321 311 313C286 329 263 312 249 282C235 251 231 229 204 215Z" fill="#a8642e" opacity=".65"/>
    <path d="M215 220C242 234 243 256 256 283C268 309 286 321 306 316" fill="none" stroke="#ffe3a0" stroke-width="1.5"/>
    <path d="M166 204H195M158 74H184" stroke="#ae7133" stroke-width="1.1"/>
    <circle cx="202" cy="204" r="2.2" fill="#a86a31"/>
  </g>
  <use href="#star" transform="translate(61 139) scale(.8)"/>
  <use href="#star" transform="translate(337 181) scale(.87)"/>
  <use href="#star" transform="translate(316 213) scale(.38)"/>
  <use href="#star" transform="translate(74 248) scale(.42)"/>
  <use href="#star" transform="translate(199 265) scale(.72)"/>
  <g fill="#d8b675">
    <circle cx="76" cy="118" r="1.4"/>
    <circle cx="55" cy="166" r="1"/>
    <circle cx="328" cy="149" r="1.6"/>
    <circle cx="348" cy="205" r="1"/>
    <circle cx="182" cy="246" r="1.4"/>
    <circle cx="207" cy="287" r="1.4"/>
  </g>
</svg>