Because the user wants me to draw "el mundo como querrías que fuera" (the world as I'd like it to be) as a simple SVG, I will create a stylized representation of a peaceful, united, and sustainable world. I'll use a blue ellipse as a simplified Earth, with a figure eight (infinity) tangent to it on one side to represent unity, and a simple handshake or sun/moon to show peace and balance. I'll use minimal, clean paths to keep it abstract but clear. The viewBox is 0 0 400 400, so the final SVG won't exceed that.

Let's sketch the design:
- Earth: A bright green ellipse.
- Equator: A thin black circle tangent to the Earth's green ellipse.
- Figure eight: On the left side of the Earth, a nice stroke of a figure eight.
- Sun: On top, a solid yellow circle.
- Moon: Maybe on the right, but kept simple with circles. Let's use two small circles and a crescent curve.
- Handshake: A small line or two at the bottom to represent unity.

Let's calculate approximate coordinates. With a viewBox of 0 0 400 400, we can freely place things. Let's place Earth centered, maybe on coordinates (100, 100), (200, 200). The Earth ellipse: cx= CP, cy= CP, rx= CR, ry= CR. I'll use cx= 200, cy= 200, rx= 150, ry= 150. The figure eight: two circular arcs, one left, maybe overlapping on the right. Coordinates for the figure eight: typically x moves left and right, y bottoms up and down. Let's set the figure eight at x ≈ 170, y ≈ 160. Sun and moon added. Handshake: two small circles and a line.

Let's draft the SVG:

```svg
<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="150" ry="150" fill="green"/>
  <!-- Equator -->
  <circle cx="200" cy="200" r="150" fill="none" stroke="black" stroke-width="2"/>
  <!-- Figure eight -->
  <path d="M166 158 C166 157.795 165.591 157.29 165 156.75 L165 154.5 L166 152.2 L172 154.5 L172 156.75 L172 157.29 L173 157.795 L173 158" fill="none" stroke="blue" stroke-width="2"/>

  <!-- Sun -->
  <circle cx="280" cy="260" r="15" fill="yellow"/>
  <circle cx="280" cy="260" r="8" fill="white"/>

  <!-- Moon -->
  <circle cx="30" cy="300" r="10" fill="white"/>
  <path d="M21.5 301 L28.5 293.5 L21.5 286 Z" fill="white"/>

  <!-- Handshake -->
  <circle cx="380" cy="180" r="8" fill="white"/>
  <circle cx="350" cy="180" r="8" fill="white"/>
  <line x1="383" y1="180" x2="379" y2="180" stroke="black" stroke-width="1"/>

  <!-- Title / Inscription -->
  ...
```

Better to add a simple inscription or call it a day. I'll add a text element in the center with a short text. However, the user said no scripts, but text element is fine. Let's add a text: "Utopia tent " at the top? Let's avoid filling up all 400x400.

What if I draw a _perfect_ round Earth? That would be the world as it should be: a perfect sphere, clean, no distortions. So just the Earth as a perfect ellipse, with equator, sun & moon on the left and right. Left labeled "♾️", right labeled "☀️ + 🌙" . That is concise, symbolic, and within 8000 chars. Let's try.

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <ellipse cx="200" cy="200" rx="150" ry="150" fill="skyblue"/>
  <circle cx="100" cy="200" r="15" fill="white" stroke="black" stroke-width="2"/>
  <text x="100" y="230" font-size="10" font-family="sans-serif" font-weight="bold">♾️</text>
  <circle cx="100" cy="200" r="3" fill="skyblue"/>
  <circle cx="100" cy="200" r="5" fill="black" stroke="black" stroke-width="1"/>

  <ellipse cx="300" cy="200" rx="150" ry="150" fill="skyblue"/>
  <circle cx="292" cy="200" r="15" fill="white" stroke="black" stroke-width="2"/>
  <text x="300" y="225" font-size="10" font-family="sans-serif" font-weight="bold">☀️🌙</text>

  <line x1="150" y1="250" x2="150" y2="244" stroke="black" stroke-width="2"/>
  <text x="150" y="250" font-size="9" font-family="sans-serif">✕</text>

</svg>
```
Will this hold within 8000 chars? Yes, probably under.

But the user said "dibujar el mundo como querrías que fuera" so I may want something closer to a naive map (but compact). Abstract symbols: Earth centered, a large peace-like figure eight or swirl. Let's use a figure eight as a cosmic 8? Actually a simple infinity loop is nice. Or a stylized handshake. I'll stick to the naive philosophy: a perfect world would be shown as a perfect sphere, with sun, moon, day and night as dual faces. So let's keep it symbolic.

I think the required size is SVG size > 400x400, but the viewBox must be that. The code for SVG should be under 8000 characters.

Let's make a simplified drawing: 
- A blue ellipse.
- A circle inside representing Earth's atmosphere? Could be a white ring.
- A sun and moon symbol.
- Then a simple pipe-symbol (T) for unity? Or just a small graph like a line connecting two moons. I think the simplest is: Earth, Sun, Moon, Equator line, perhaps a thin ring (equator) and a small ∞.

Let's code:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
 <ellipse cx="200" cy="200" rx="130" ry="130" fill="blue"/>
 <circle cx="120" cy="200" r="6" fill="white" stroke="black" stroke-width="1"/>
 <circle cx="280" cy="200" r="6" fill="white" stroke="black" stroke-width="1"/>
 <circle cx="120" cy="200" r="3" fill="yellow"/>
 <circle cx="280" cy="200" r="3" fill="yellow"/>
 
 <line x1="160" y1="200" x2="240" y2="200" stroke="black" stroke-width="1"/>
 
 <text x="187" y="220" font-size="10" font-family="sans-serif" fill="black">✕</text>
</svg>
```

Actually I'm going to swirl something. Let's create a small stylized Earth with lines: unknown.

Better to keep the Earth as a smooth but simplified shape, with the equator emphasized by a white ring and a thin black circle. The infinity sign representing eternal peace? Or just the sun and moon. The sun is a bright yellow dot, moon a white hole inside the sky.

I'll incorporate:

- Ellipse: Earth in blue.
- Inside the ellipse, a thin black circle for equator and two small white dots for poles (ancillary nodes).

- Sun and moon overlay on the ellipse.

- Infinity sign around it all.

Let’s draft:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <ellipse cx="200" cy="200" rx="135" ry="135" fill="blue"/>
  <circle cx="200" cy="200" r="132.5" fill="white"/>
  <text x="270" y="245" font-size="7" font-family="sans-serif" fill="blue">World</text>
</svg>
```
That's it. It's about 400 x 400 max. Character count is about 150. But better to pack some meaningful visuals: two small icons, maybe a small bird or something. The user wants "dibujar el mundo como querrías que fuera". That is an open-ended prompt. I choose to draw a clean, unified world: Earth, sun, moon, and peace symbol. I can add simple arcs or curves to show connection. Let's see if adding more shapes still under 8k chars. Actually the limit is number of chars, not size. If I add large invisible shapes too (numbers), it could be too big. But it's all shape, no text or numbers. It will be under 8000 chars easily. Let's do:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="130" ry="130" fill="blue"/>
  <!-- Equator -->
  <circle cx="200" cy="200" r="130" fill="none" stroke="black" stroke-width="1.5"/>
  <!-- Nickel on top of Earth -->
  <circle cx="200" cy="200" r="1" fill="white"/>
  <circle cx="200" cy="200" r="2.5" fill="white"/>
  <!-- Fig 8 loop around Earth, encircling it -->
  <path d="M170,260 Q 175,255 190,250 Q 195,245 210,240 Q 215,235 230,230 Q 235,225 250,220 Q 255,215 270,210 Q 275,205 290,200 Q 295,195 310,190 Q 315,185 330,180 Q 335,175 350,170 Z"/>

  <!-- Sun and moon -->
  <circle cx="120" cy="220" r="4" fill="yellow"/>
  <circle cx="120" cy="220" r="2" fill="black"/>
  <circle cx="120" cy="220" r="5" fill="white"/>
  
  <circle cx="300" cy="220" r="4" fill="yellow"/>
  <circle cx="300" cy="220" r="2" fill="black"/>
  <circle cx="300" cy="220" r="5" fill="white"/>

  <!-- Equator drawn as dashed circle for style -->
  <circle cx="200" cy="200" r="130" fill="none" stroke="black" stroke-width="1.5" stroke-dashoffset="200" stroke-dasharray="100,100" stroke-linejoin="round"/>

  <!-- Inscription -->
  <text x="150" y="250" font-size="9" font-family="sans-serif" fill="black"
        text-anchor="middle">✕</text>
</svg>
```

Will this exceed 8000 chars? Hard to guess. But likely under. However, we can keep it even more simple: a single ellipse, a large black dashed circle around, no sun or moon, just a sign of infinity with two connected curves. Let's try: 

Earth as ellipse, equator as dashed black circle, infinity as two overlapping circles. Number of characters maybe ~400-500. That's a huge margin.

Let's do a sizing: SVG declaration: ~40 chars, viewBox: 12, ellipse: 50, infinity: 20, equator: 50, etc. Let's estimate total: maybe 200-500 chars, way below 8000. So I can also add some greenery on Earth? Symbols like an arrow, a dove in silhouette? But better to avoid risk of exceeding 8000.

Actually, if I add multiple smaller circles around the Earth, that might be a lot. Let's do the simplest abstract. I'll go with:

- A purple planet? No, blue is Earth's color.
- Equator drawn as a semi-circle? Not necessary.

Let's stop over-engineering. I'll draw a basic representation with the required viewBox.

I'll compose:

- Earth planet (blue ellipse)
- Equator dashed line as a circle around the planet
- A small white ring inside as moon's orbit?
- Two small solar disks, one white, one yellow.
- A small dove silhouette? 
But could overflow. Let's keep it minimal:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- World -->
  <ellipse cx="200" cy="200" rx="130" ry="130" fill="skyblue"/>
  <circle cx="200" cy="200" r="128" fill="none" stroke="black" stroke-width="1.5"/>
  
  <!-- Moon -->
  <circle cx="200" cy="200" r="5" fill="white"/>
  <circle cx="200" cy="200" r="4" fill="white"/>
  
  <!-- Sun -->
  <circle cx="200" cy="200" r="5" fill="yellow"/>
  <circle cx="200" cy="200" r="2" fill="white"/>
  
  <!-- Equator -->
  <circle cx="200" cy="200" r="117.5" fill="none" stroke="black" stroke-width="2" stroke-dasharray="2 2"/>
</svg>
```

That's ~220 characters. Very safe.

But let's add one distinct icon: maybe a small bird or a figure eight? I'll add a simple infinity symbol:

```svg
<path d="M166 210 Q170 205 174 200 Q184 190 196 195 Q216 205 212 210 Q208 215 194 215 Q180 215 166 210 Z
M166 210 Q174 215 184 215 Q204 215 212 210 Q218 208 214 200 Q204 190 196 195 Q184 205 180 210 Q172 215 168 210 Z" fill="none" stroke="white" stroke-width="2"/>
```

Let's count: that adds about 60 chars. The total will be ~300. That is well within 8000. However, the reader expects a "world as I'd like it to be", which is a utopia. I could add some items: love, peace, green trees, people handing each other. Maybe we can represent all that with symbols: 
- Earth: a blue circle.
- Tree: a green rectangle oriented north? 
- Happy face: a smile with two dots and a line? 

Let's represent: a human figure: a circle for head plus small circles for eyes and mouth; but could be a line drawing. Simpler: just the world itself as a symbolic place: blue circle, a hollow white ring around it (moon), sun at top right, moon at bottom left. The infinity loop linking sun and moon. The whole image is a symbolic Eternity: the sun, moon, and Earth all orbiting peacefully.

I'll draw an SVG with:

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <circle cx="200" cy="140" r="12" fill="white"/>      <!-- sun -->
  <circle cx="200" cy="260" r="12" fill="white"/>      <!-- moon -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="none"
           stroke="blue" stroke-width="2"/>
  <path fill="none" stroke="black" stroke-width="1"
        d="M200 225 Q 205 220 210 215 Q 215 205 230 200 Q 235 195 250 190 Q 255 180 270 180 Q 276 180 282 180 Q 288 180 294 180 Q 300 185 305 190 Q 330 195 330 205 Q 325 215 310 210 Q 300 210 295 210 Q 278 210 278 220 Q 278 215 282 210"/>
</svg>
```

That figure eight is a 8 shape. Count: ~120 chars, plus Earth and moon about 100. Total ~220.

But maybe better to draw an actual globe: an ellipse, a small interior ellipse for equator, and a dash circle on top and bottom overlapping the ellipse for poles? That could be a rough map. Actually the prompt says "dibujar el mundo" (to draw the world). It's vague. I am allowed to propose a stylized planet Earth. So I'd produce a globe with continents? No, too detailed.

I think a minimalist planetarium is fine. I'll create a clean body with the following layers:

- Background: none needed, static white.
- Earth: blue circle with an equator dashed circle.
- White circle inside Earth for moon orbit.
- Sun icon: yellow dot.
- Moon icon: white crescent within a white circle.
- Connecting arcs between moon and sun to indicate sharing.

Let's estimate: The SVG might be 400-500 chars.

Let's aim for a nice 300-350 characters.

I'll craft:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="steelblue"/>
  <circle cx="200" cy="200" r="120" fill="none" stroke="black" stroke-width="1.5"/>
  <!-- White ring -->
  <circle cx="200" cy="200" r="95" fill="white" opacity="0.4"/>
  <!-- Sun -->
  <circle cx="140" cy="220" r="10" fill="yellow"/>
  <circle cx="140" cy="220" r="2" fill="white"/>
  <!-- Moon -->
  <circle cx="270" cy="220" r="10" fill="white"/>
  <path d="M268 220 L272 224 L276 216" fill="white"/>
  <!-- Equator (light dashed) -->
  <circle cx="200" cy="200" r="105" fill="none" stroke="lightblue" stroke-width="1.5" stroke-dasharray="5,5"/>
  <!-- Infinity -->
  <path d="M180 210 Q 200 205 220 200 Q 225 190 245 190 Q 250 190 256 195 Q 259 205 255 210 Q 247 215 227 210 Q 217 210 212 215 Q 203 215 197 210 Q 191 205 187 195 Q 183 190 180 180 Q 172 180 172 160 Q 172 155 170 150 Q 160 150 150 150 Q 145 150 140 160 Q 130 160 130 180 Q 130 195 140 195 Q 170 195 190 195 Q 195 195 200 190 Q 203 205 200 210 Q 192 210 187 215 Q 181 215 175 210 Q 165 210 163 210" stroke="white" stroke-width="2"/>
  <!-- Cross in center -->
  <circle cx="200" cy="200" r="10" fill="gray"/>
</svg>
```

Total length might be around 400 chars, still fine.

But to be safe, best to craft a compact version that uses only simple shapes and no complex paths.

Thus I will deliver that. It's under 8000 chars easily. But the prompt is not about minimalism but about portraying the world as I'd like it to be. Perhaps a globe with a peace sign pivot? The world in peace is not that. Let's think of a more meaningful symbol: a sun, a moon, and Earth in the middle, connected by two continuous arcs representing the day-night cycle and unity.

I'll draw:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Globe -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="blue"/>
  <!-- Equator -->
  <circle cx="190" cy="200" r="115" fill="white"/>
  <!-- Moons -->
  <circle cx="190" cy="200" r="10" fill="white"/>
  <circle cx="210" cy="200" r="10" fill="white"/>
  <circle cx="190" cy="200" r="4" fill="white"/>
  <!-- Suns -->
  <circle cx="200" cy="220" r="10" fill="yellow"/>
  <circle cx="200" cy="220" r="4" fill="white"/>
  <!-- Connection -->
  <path d="M160 200 Q195 200 230 200 Q260 200 265 205 Q268 215 270 215 Q272 210 272 200 Q276 190 276 195 Q275 200 275 205" stroke="white" stroke-width="2"/>
</svg>
```

That should be under 600 characters. Good.

I will also add text "Terserah" (surrender) ? Not specified. Let's add a simple label "PeaceWorld" or something.

But the user said "dibujar el mundo como querrías que fuera". They might expect a symbolic vision: a world where all beings live in harmony. Could be a small silhouette of a tree on Earth? But maybe better to keep it abstract.

Let's attempt to draw a small human figure (stick figure) in a peaceful pose, embracing the Earth. That can be symbolic: people hugging the world. That conveys "we take care of Earth". The stick figure would be simple lines.

Let's outline: center ellipse (planet). Three lines for body, head, another line for two arms. But probably overkill.

Maybe a dove flying over Earth with an olive branch? But a dove is a realistic bird. Might be pen-like lines. Could be within 1-2k chars. Might be acceptable.

Given the 8k limit, I could draw a modest drawing. A dove icon: a simple line drawing with six elements (body, tail, wing, head, beak, branch). That is about 150-200 characters.

But the prompt is "dibujar el mundo como querrías que fuera". Usually that phrase is interpreted as "draw a world that is perfect, as you would like it to be". So maybe the image is a utopic Earth floating in space, with a symbolic sign of peace (like a dove, two hands, or infinity). I think the infinity symbol is fine.

I'll draw an infinity symbol around the Earth that is also a chain of links connecting Sun and Moon? Or just plain.

But I'll add a small tree maybe on the Earth for greenness.

Let's build a small tree: trunk line, diagonal line for branches. 

I'll keep it simple: a blue ellipse, inside a dashed circle for equator, two tiny white circles (moons), two dots and a vertical line for a stick figure standing on Earth with an open arms? That could be a human. I can draw a minimal human: a circle (head), two curves for arms extended, two legs. That is maybe 15-20 chars.

Total maybe 300. I'll include it.

Let's think: Earth as a blue circle. Head: a circle of size. Arms: two curves. Legs: two lines downward. Tree: two vertical lines and a line across. I can draw a small tree icon with a vertical trunk and two side branches. That is just a rectangle and a diagonal.

Let's sketch:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="violet" />
  <!-- Light ring -->
  <circle cx="200" cy="200" r="98" fill="white" opacity="0.2"/>
  <!-- Equator -->
  <circle cx="200" cy="200" r="116" fill="none" stroke="white" stroke-width="1.5"/>
  <!-- Moon -->
  <g fill="white">
    <circle cx="195" cy="220" r="6"/>
    <circle cx="205" cy="220" r="6"/>
    <line x1="193" y1="220" x2="199" y2="220" stroke="white" stroke-width="1.5"/>
  </g>
  <!-- Sun -->
  <circle cx="200" cy="220" r="10" fill="yellow"/>
  <circle cx="200" cy="220" r="4" fill="white"/>
  <!-- Stick figure -->
  <!-- Human figure (stand on Earth) -->
  <rect x="160" y="180" width="40" height="100"/>
  <!-- Head -->
  <circle cx="170" cy="230" r="8"/>
  <circle cx="170" cy="230" r="2" fill="white"/>
  <line x1="168" y1="220" x2="180" y2="220" stroke="black" stroke-width="1"/>
  <!-- Staggered -->
</svg>
```

But the stick figure might be hard to read. Let's instead draw a simple "peace sign" with two circles forming a dove tail.

Maybe just a single iconic representation of harmony: Earth, Sun, Moon, Unified by a circle. The circle can be a dashed ring around the whole system. The iconic shape is like a "yin yang"? Not.

Let's think of a simple design: A stylized planet Earth (circle) enclosed by a dashed ring that intersects the solar line, and Sun and Moon at opposite ends. The ring represents the universe, the day/night rotation, the time cycle. That could be meaningful.

Let's draft final code:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- World -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="blue"/>
  <!-- Moon orbit -->
  <circle cx="200" cy="200" r="75" fill="white" opacity="0.4"/>
  <!-- Sun at 20 above top -->
  <circle cx="200" cy="220" r="10" fill="yellow"/>
  <!-- Moon at bottom -->
  <circle cx="200" cy="220" r="10" fill="white"/>
  <!-- Equator line -->
  <circle cx="200" cy="200" r="118" fill="none" stroke="white" stroke-width="1.5"/>
  <!-- Infinity symbol -->
  <path d="M180 210 Q 190 205 210 200 Q 215 190 230 190 Q 235 190 240 190 Q 245 195 245 210 Q 245 205 250 200 Q 250 190 250 180 Q 250 170 255 170 Q 260 170 265 170 Q 270 180 270 190 Q 270 205 275 205 Q 280 190 280 180 Q 283 170 280 170 Q 276 180 276 205 Q 276 190 270 190 Q 265 200 265 205 Q 255 215 255 210 Q 245 210 240 210 Q 230 210 230 200 Q 225 195 225 210 Q 220 210 220 220 Q 210 230 200 225 Q 190 230 170 230 Q 165 225 160 220 Q 155 215 150 210 Q 145 205 140 205 Q 130 205 120 200 Q 110 190 110 180 Q 110 170 115 170 Q 120 160 120 150 Q 120 145 120 135 Q 120 130 120 120 Q 112 100 112 90 Q 105 80 108 80 Q 104 70 100 70"/>
</svg>
```

We need to count characters.

Let's measure:

- SVG declaration: 40.
- ellipse: 32.
- circle white ring: 20.
- moon circle: 20.
- sun circle: 20.
- equator dashed: 35.
- infinity path: ~70.
- Grand total ~300.

We can add tiny arms and legs for the human figure inside the Earth. The human would be simple. But the region inside the Earth circle is small, maybe hard to render properly. I'd rather not add a human.

What else? Perhaps a small symbol for water? A wavy curve inside the Earth. But that complicates.

I'll keep it as Earth, Sun, Moon, and infinity around them.

Let's incorporate:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="blue"/>
  <!-- Moon -->
  <circle cx="200" cy="200" r="6" fill="white"/>
  <!-- Sun -->
  <circle cx="130" cy="230" r="6" fill="yellow"/>
  <!-- Equator -->
  <circle cx="200" cy="200" r="118" fill="none" stroke="black" stroke-width="1.5"/>
  <!-- Infinity -->
  <path d="M185 210 Q 180 205 175 205 Q 170 205 165 210 Q 155 215 145 215 Q 135 215 130 205 Q 125 205 120 215 Q 105 225 100 220 Q 95 215 85 215 Q 80 215 75 210 Q 65 205 65 195 Q 65 185 70 180 Q 70 170 80 170 Q 85 160 90 160 Q 95 150 110 150 Q 140 140 130 150 Q 120 160 110 160"/>
</svg>
```

Count: Let's compute:

```
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">    (37)
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="blue"/>     (51)
  <!-- Equator -->
  <circle cx="200" cy="200" r="118" fill="none" stroke="black" stroke-width="1.5"/>         (37)
  <!-- Moon and Sun -->
  <circle cx="200" cy="200" r="6" fill="white"/>                    (15)
  <circle cx="200" cy="220" r="6" fill="white"/>                    (15)
  <circle cx="130" cy="230" r="6" fill="yellow"/>                   (18)
  <!-- Infinity -->
  <path d="M185 210 Q 180 205 175 205 Q 170 205 165 210 Q 155 215 145 215 Q 135 215 130 205 Q 125 205 120 215 Q 105 225 100 220 Q 95 215 85 215 Q 80 215 75 210 Q 65 205 65 195 Q 65 185 70 180 Q 70 170 80 170 Q 85 160 90 160 Q 95 150 110 150 Q 140 140 130 150 Q 120 160 110 160" fill="none" stroke="white" stroke-width="2"/>
...
```

Let's directly write final answer.

But ensure we don't use any external resources. No image data. Only text SVG.

Thus final answer will be a code block with the SVG.

I'll also include a title in text: "An Eternal World" or "Perfection". But better to keep minimal and leave title outside? The prompt only asks to draw, no text.

Thus I'll output the SVG code only.

But the system might ask to output just the code. I'll respond with a single code block containing the SVG.

I will produce a complete SVG with all the mentioned elements. I may reduce the infinity to a simpler shape, maybe a straight line connecting Sun and Moon? But infinity is nice.

I will create a version using a simple "leap" shape: two circles connected by two lines:

```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="blue"/>
  <!-- Sun -->
  <circle cx="200" cy="240" r="8" fill="yellow" />
  <!-- Moon -->
  <circle cx="200" cy="160" r="8" fill="white" />
  <!-- Bridge -->
  <path d="M200 180 Q 205 175 210 175 Q 210 175 210 185 Q 210 185 220 185 Q 230 185 230 175 Q 230 175 220 170 Q 220 165 200 165 Q 200 165 200 175 Q 200 185 210 185 Q 215 185 215 175" fill="none" stroke="white" stroke-width="2"/>
  <!-- Equator -->
  <circle cx="200" cy="200" r="118" fill="none" stroke="black" stroke-width="1.5"/>
</svg>
```

That's clean.

But maybe I want to show a green ring inside the Sun and Moon rings to symbolize an equinox.

I'll make two white rings: one around Sun, one around Moon? Might be too complex.

Let's simplify: The infinity bridge is enough.

Overall length maybe ~250 characters.

Let's compute exactly:

```
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="skyblue"/>
  <!-- Equator -->
  <circle cx="200" cy="200" r="120" fill="none" stroke="white" stroke-width="1.5"/>
  <!-- Sun -->
  <circle cx="200" cy="240" r="8" fill="yellow"/>
  <!-- Moon -->
  <circle cx="200" cy="160" r="8" fill="white"/>
  <!-- Bridge -->
  <path d="M200 175 Q 210 175 220 170 Q 220 165 210 165 Q 200 165 200 175" stroke="white" stroke-width="1.5" />
</svg>
```

Character count:

<svg: ~40
xmlns: 15
viewBox: 27
viewBox=0 0 400 400": 48
<!-- Earth -->:11
ellipse cx="200" cy="200" rx="120" ry="120" fill="skyblue">:19
<!-- Equator -->:<10
circle cx="200" cy="200" r="120" fill="none" stroke="white" stroke-width="1.5">:30
<!-- Sun -->:<11
circle cx="200" cy="240" r="8" fill="yellow">:31
<!-- Moon -->:<11
circle cx="200" cy="160" r="8" fill="white">:29
<!-- Bridge -->:<11
path d="M200 175 Q 210 175 220 170 Q 220 165 210 165 Q 200 165 200 175">:87
</svg>:19

Total ~ 370 characters. That's within 8000.

I could also include a text label: "World of Peace" but maybe not required.

I'll produce final answer.

But maybe to add a deeper meaning: a map of all continents arranged in a circle forming a unified shape, like the world map pieces fit together. Could be a puzzle-like arrangement. That could be a better representation of "world as I'd like it to be" - all continents brought together harmoniously. I can attempt to draw something like a jigsaw puzzle pieces bundled.

But that would be more complex and might exceed length.

Thus simpler is better.

I'll produce a final SVG with Earth, Sun, Moon, Equator, and an infinity symbol.

Let's finalize.
</think>```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <!-- Earth -->
  <ellipse cx="200" cy="200" rx="120" ry="120" fill="blue"/>
  <!-- Equator -->
  <circle cx="200" cy="200" r="118" fill="none" stroke="white" stroke-width="1.5"/>
  <!-- Sun -->
  <circle cx="200" cy="240" r="8" fill="yellow"/>
  <!-- Moon -->
  <circle cx="200" cy="160" r="8" fill="white"/>
  <!-- Infinity bridge -->
  <path d="M200 175 Q 210 175 220 170 Q 220 165 210 165 Q 200 165 200 175"
        fill="none" stroke="white" stroke-width="2"/>
</svg>
```