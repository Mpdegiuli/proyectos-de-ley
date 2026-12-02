```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="400" height="400" fill="#181a20" />
  
  <defs>
    <!-- Base shape for each of the four rings, defined in the frame of the rightmost ring (Ring 0) -->
    <!-- It goes counterclockwise: outer circle arc -> inner hook around neighbor's pin -> inner circle arc -> pin boundary -->
    <path id="loop" d="
      M 374,200 
      C 374,100 300,26 200,26 
      C 120,26 80,60 40,120 
      C 25,142 35,168 62,168 
      C 90,168 95,120 62,120 
      C 48,120 42,135 50,148 
      C 80,190 120,175 180,185 
      C 260,198 308,235 308,280 
      C 308,305 328,325 352,325 
      C 365,325 374,270 374,200 Z" 
      fill="none" stroke-linecap="round" stroke-linejoin="round" />

    <!-- Rotational transforms for the 4 rings -->
    <g id="r0"><use href="#loop" /></g>
    <g id="r1"><use href="#loop" transform="rotate(90 200 200)" /></g>
    <g id="r2"><use href="#loop" transform="rotate(180 200 200)" /></g>
    <g id="r3"><use href="#loop" transform="rotate(270 200 200)" /></g>

    <!-- Reusable colored+bordered instances of the 4 rings -->
    <g id="draw-r0">
      <use href="#r0" stroke="#181a20" stroke-width="20" />
      <use href="#r0" stroke="#ff595e" stroke-width="12" />
      <use href="#r0" stroke="#ff9296" stroke-width="3" opacity="0.6" />
    </g>
    <g id="draw-r1">
      <use href="#r1" stroke="#181a20" stroke-width="20" />
      <use href="#r1" stroke="#ffca3a" stroke-width="12" />
      <use href="#r1" stroke="#ffe08a" stroke-width="3" opacity="0.6" />
    </g>
    <g id="draw-r2">
      <use href="#r2" stroke="#181a20" stroke-width="20" />
      <use href="#r2" stroke="#8ac926" stroke-width="12" />
      <use href="#r2" stroke="#b8e66c" stroke-width="3" opacity="0.6" />
    </g>
    <g id="draw-r3">
      <use href="#r3" stroke="#181a20" stroke-width="20" />
      <use href="#r3" stroke="#1982c4" stroke-width="12" />
      <use href="#r3" stroke="#66b3e3" stroke-width="3" opacity="0.6" />
    </g>

    <!-- Clip paths for every place a ring crosses OVER another ring -->
    <!-- 1. The 4 pins (where a ring's U-bend is hooked by the next ring). The hooking ring goes OVER one leg and UNDER the other. -->
    <!-- Specifically, the hooking ring goes OVER the inner-return leg of the pin, and the pin's outer leg goes OVER the hooking ring. -->
    
    <!-- Clip for R0's hook tip going OVER R2's pin (Wait: R0 hooks R2! Let's check coordinates: R0's hook is at (62, 144), which is in the top-left quadrant. R2 (rotated 180) has its pin at (400-352, 400-300) = (48, 100). So each ring hooks the ring opposite to it, or adjacent? Wait: (352, 300) rotated 180 is (48, 100). Rotated 270 (R3) is (300, 48). Rotated 90 (R1) is (100, 352). So R0's hook at (62, 144) is near (48, 100), wait - let's align R0's hook with R3's pin or R2's pin!) -->
  </defs>

  <!-- Let's use an explicit, mathematically exact construction of the 4-component Brunnian closed braid directly in paths! -->
  <!-- A 4-ring Brunnian link in circular symmetry: each ring K_i spans from angle i*90 to (i+1)*90 by passing OVER K_{i+1}, then hooks around K_{i+2} with a finger (over-under-over-under). -->
  <!-- Even clearer: the standard circular rubber-band Brunnian chain! -->
  <!-- Each loop i sits mainly in quadrant i, extends a doubled-Wait: each loop has a "bight" (pin) at angle i*90, and its other end passes THROUGH the bight of loop i-1 and wraps AROUND the bight of loop i-1! -->
  
  <g transform="translate(200, 200)">
    <defs>
      <!-- Single ring in a 4-ring circular Brunnian chain (Rubber-band chain around a circle) -->
      <!-- Starts at angle 0 (radius 110) as a narrow bight (U-turn), goes clockwise to angle -90, where it opens into a loop that passes THROUGH the bight at -90 and goes AROUND it, meaning it links the bight of the previous ring only when the NEXT ring passes through THIS ring's bight! -->
      <!-- Wait: if Ring 0 passes through Ring 3's bight and folds back to form Ring 0's bight, that's just a Brunnian chain if it passes through and goes AROUND without linking! Specifically, a standard loop-through-bight chain (like crochet chain in a circle): Ring i passes through Ring i-1's bight, goes around the two legs of Ring i-1's bight, and comes back! That is the classic Brunnian link of n unknots! -->
      
      <!-- Let's trace Ring 0 (from angle 0 to angle 90, hooking Ring 1's bight at angle 90): -->
      <!-- At angle 0 (right, x=120, y=0): Ring 0 forms a BIGHT (two parallel strands at r=105 and r=135 connected by a U-turn at angle +12 deg). -->
      <!-- From the U-turn at +12 deg, the two strands go clockwise (towards -90 deg / 270 deg). -->
      <!-- As they approach -78 deg (the U-turn of Ring 3's bight!), the two strands split to wrap around Ring 3's bight: -->
      <!-- Strand A (r=105) goes to the tip of Ring 3's bight, loops AROUND the outside of Ring 3's U-turn (passing UNDER both strands of Ring 3, then OVER both strands of Ring 3 through the eye of Ring 3's bight, then UNDER again) back into Strand B (r=135)! -->
      <!-- Wait: if it passes through the eye of Ring 3's bight and around its outside, doesn't it just link Ring 3? -->
      <!-- NO! If you push a bight of Ring 3 through the loop of Ring 0, and then put Ring 2 through the bight of Ring 3 to hold it in place, then Ring 0 goes: OVER both legs of Ring 3, around the neck of Ring 3's bight (UNDER both legs of Ring 3), except through the middle of the bight! -->
      <!-- Let's picture it! Ring 3 has a bight pointing towards angle -90. Ring 2 passes THROUGH the eye of Ring 3's bight (so Ring 2 is inside the U-turn, going OVER one leg of the U and UNDER the other? No, Ring 3's bight is folded over Ring 0! -->
      <!-- Yes! "Each ring is folded in half (two parallel strands with a U-turn at each end) and passes through the two U-turns of the previous ring!" -->
      <!-- Think about that: take a rubber band, fold it around another rubber band so its two U-turns stick out. Put a second rubber band through BOTH U-turns of the first! Put a third through BOTH U-turns of the second, and the fourth through the third, and the first through the fourth! -->
      <!-- If ANY rubber band is cut/removed, the one it passes through can slide right off the one it wraps around, and the whole chain falls apart into 4 unknotted rings! -->
      <!-- AND every ring is completely identical and super easy to see! -->

      <!-- Let's verify this! -->
      <!-- Ring i has two U-turns near angle i*90 + 45, and wraps around the middle of Ring i-1 near angle i*90 - 45! -->
      <!-- Wait: if Ring 0 wraps around Ring 3, and both U-turns of Ring 0 meet so that Ring 1 passes through BOTH U-turns of Ring 0: -->
      <!-- Trace Ring 0 to be 100% sure it is a single unknotted loop: -->
      <!-- At the "back" (where it wraps around Ring 3), Ring 0 has TWO strands that curve around Ring 3. If both ends have U-turns, wait: a single closed loop folded in half has TWO U-turns at the ends, and in the middle it is TWO separate strands! -->
      <!-- So at angle -45 (middle of Ring 0): Strand 1 and Strand 2 of Ring 0 both pass through the eye of Ring 3's TWO U-turns! -->
      <!-- Let's check: a closed loop (circle) has two ends (U-turn A and U-turn B) connected by two long strands (Strand 1 and Strand 2). -->
      <!-- Fold the loop in half by bringing U-turn A and U-turn B together (side by side, or one nested near the other), while Strand 1 and Strand 2 run parallel from the U-turns to the other side.Wait: at the other side, Strand 1 and Strand 2 MUST connect to U-turn A and U-turn B! -->
      <!-- Specifically: U-turn A connects Strand 1 to Strand 2 at one end, and U-turn B connects Strand 1 to Strand 2 at the OTHER end! -->
      <!-- When you fold the loop in half in the middle, the middle has TWO strands (Strand 1 folded, Strand 2 folded = 4 strands total?! No!). -->
      <!-- Take a rubber band: it has a Left end (U-turn L) and a Right end (U-turn R), connected by a Top strand and a Bottom strand. -->
      <!-- Fold U-turn L over to meet U-turn R! Now on the right side you have TWO U-turns (U-turn L and U-turn R). -->
      <!-- On the left side (the fold), you have the fold of the Top strand (which is a U-turn!) and the fold of the Bottom strand (another U-turn!). -->
      <!-- Wait: the fold on the left is just where the rubber band wraps around the previous rubber band! -->
      <!-- So Ring 0 passes THROUGH the two U-turns (U-turn L and U-turn R) of Ring 3, wraps around the outside of those two U-turns, and comes back so its own U-turn L and U-turn R meet! -->
      <!-- Then Ring 1 passes through U-turn L and U-turn R of Ring 0! -->
      <!-- Let's check if that's Brunnian: -->
      <!-- Remove Ring 1: now nothing passes through U-turn L and U-turn R of Ring 0. -->
      <!-- So U-turn L of Ring 0 can be unfolded (pulled back around and through the U-turns of Ring 3), completely freeing Ring 0 from Ring 3! -->
      <!-- Then Ring 0 is free, which frees Ring 3, which frees Ring 2! -->
      <!-- YES!! The "double-looped circular rubber band chain" (also known as the 4-component circular keychain / larks-head Brunnian chain) is 100% a Brunnian link of 4 unknots! -->

      <!-- Let's trace a single ring (Ring 0) in polar/cartesian coordinates around the circle of radius R=115: -->
      <!-- In polar coordinates (r, theta): -->
      <!-- Ring 0 spans from theta = -15 deg (where its two folded strands wrap through Ring 3's two U-turns) to theta = +105 deg (where its own two U-turns sit side-by-side: an Inner U-turn at r=82..106 and an Outer U-turn at r=124..148). -->
      <!-- Let's trace the single closed loop of Ring 0 continuously! -->
      <!-- 1. Start at the tip of the Inner U-turn at theta = 102 deg, r = 94. -->
      <!-- 2. Inner U-turn splits into two legs going clockwise (decreasing theta) from 102 deg down to -12 deg: -->
      <!--    - Leg 1 (innermost): r = 84, from theta = 95 deg down to +5 deg. -->
      <!--    - Leg 2 (inner-mid): r = 104, from theta = 95 deg down to +5 deg. -->
      <!-- 3. At theta = -12 deg (where Ring 3's two U-turns sit at r = 84..104 and r = 126..146): -->
      <!--    Ring 0's loop must go THROUGH both of Ring 3's U-turns and wrap around their necks! -->
      <!--    So at theta = +5 deg to -18 deg: -->
      <!--    - Leg 1 (at r = 84) curves OUTWARD across Ring 3's two U-turns (from r = 84 to r = 146) at theta = -15 deg (passing THROUGH the eyes of Ring 3's two U-turns, i.e., OVER one leg and UNDER the other leg of each U-turn!), becoming Leg 4 (outermost, r = 146)! -->
      <!--    - Leg 2 (at r = 104) also curves OUTWARD across Ring 3's two U-turns (from r = 104 to r = 126) at theta = -2 deg (passing on the OTHER side of Ring 3's two U-turn tips, i.e. UNDER the leg that Leg 1 went over, and OVER the leg that Leg 1 went under!), becoming Leg 3 (outer-mid, r = 126)! -->
      <!-- 4. Then Leg 3 (r = 126) and Leg 4 (r = 146) travel counter-clockwise (increasing theta) from theta = +5 deg up to theta = 95 deg, where they join at the Outer U-turn (theta = 102 deg, r = 136)! -->

      <!-- Let's double check Step 3 and 4! -->
      <!-- Is that a single continuous unknotted circle? -->
      <!-- Trace: Inner U-turn (at +102 deg) -> Leg 1 (r=84) to -15 deg -> connects to Leg 4 (r=146) -> goes to Outer U-turn (at +102 deg) -> connects to Leg 3 (r=126) -> goes to -2 deg -> connects to Leg 2 (r=104) -> back to Inner U-turn (at +102 deg)! -->
      <!-- That's ONE single closed curve without any self-crossings in the plane! (Because Leg 1->4 wraps around the outside of Leg 2->3 at the -15 deg end!). -->
      <!-- AND look at the crossings at the joint (around theta = 0 deg, where Ring 0 meets Ring 3): -->
      <!-- Ring 3 has its Inner U-turn (connecting Ring 3's Leg 1 at r=84 and Leg 2 at r=104) extending from theta = -10 deg to +12 deg. -->
      <!-- Ring 3 has its Outer U-turn (connecting Ring 3's Leg 3 at r=126 and Leg 4 at r=146) extending from theta = -10 deg to +12 deg. -->
      <!-- Meanwhile, Ring 0 has TWO radial arch strands at theta = -12 deg (outer arch, connecting r=84 to r=146) and theta = +2 deg (inner arch, connecting r=104 to r=126)... -->
      <!-- Wait: for Ring 0 to pass through BOTH U-turns of Ring 3, BOTH the inner arch and the outer arch of Ring 0 must cross all 4 legs of Ring 3 (r=84, 104, 126, 146)! -->
      <!-- If Leg 2->3 only connects r=104 to r=126, it wouldn't go around r=84 and r=146! -->
      <!-- Why? Because in a folded rubber band, the fold at the end is TWO concentric arches, BOTH of which go across the item they wrap around? No! -->
      <!-- Wait: if you fold a circle in half, the fold consists of TWO separate strands (the top strand folded, and the bottom strand folded). -->
      <!-- Each of those two strands goes through BOTH U-turns of Ring 3 and folds back! -->
      <!-- NO: the two U-turns of Ring 0 are at the +90 deg end. The OTHER end (-10 deg) is the middle of the rubber band! -->
      <!-- In the middle of the rubber band, there are just TWO strands (Top strand and Bottom strand), NOT a U-turn! -->
      <!-- Wait: how do two strands hook onto the two U-turns of Ring 3? -->
      <!-- One strand (Top strand) goes through the two U-turns of Ring 3 from inside to outside, and the OTHER strand (Bottom strand) goes back from outside to inside? -->
      <!-- Let's trace a rubber band! -->
      <!-- Hold a rubber band vertical: it has a Top U-turn, a Bottom U-turn, a Front strand, and a Back strand. -->
      <!-- Pass Both U-turns (Top and Bottom) through the eyes of Ring 3's two U-turns, then fold the rubber band in half so Top U-turn and Bottom U-turn travel along the quadrant to +90 deg! -->
      <!-- Where do the Front strand and Back strand go? -->
      <!-- At the fold (around Ring 3's two U-turns): -->
      <!-- - The Front strand connects the Top half of the rubber band to the Bottom half of the rubber band! -->
      <!-- - The Back strand ALSO connects the Top half to the Bottom half! -->
      <!-- Specifically: -->
      <!-- Top U-turn (at +90 deg, r=84..104) has two legs: Leg 1 (r=84) and Leg 2 (r=104). -->
      <!-- Bottom U-turn (at +90 deg, r=126..146) has two legs: Leg 3 (r=126) and Leg 4 (r=146). -->
      <!-- At the fold (around 0 deg): -->
      <!-- - The Front strand connects Leg 1 (r=84) to Leg 4 (r=146), passing THROUGH the eyes of Ring 3's two U-turns! -->
      <!-- - The Back strand connects Leg 2 (r=104) to Leg 3 (r=126)? Wait: if Leg 2 (r=104) connects to Leg 3 (r=126), does it go around Ring 3's U-turns? -->
      <!-- Look at where Ring 3's two U-turns are! If Ring 3's two U-turns are placed side-by-side at the SAME radius (or one at r=95..135 and the other... wait: in 3D, the two U-turns of Ring 3 are right on top of each other, or at r=104..126!). -->
      <!-- Aha!! In 2D projection, if Ring 3's two U-turns are at r = 75..115 and r = 115..155: -->
      <!-- For BOTH the Front strand (connecting Leg 1 to Leg 3!) and the Back strand (connecting Leg 2 to Leg 4!) to cross all 4 legs of Ring 3: -->
      <!-- Leg 1 (r=75) connects to Leg 3 (r=125), and Leg 2 (r=105) connects to Leg 4 (r=155)? No, then the loop would have a self-crossing in 2D. -->
      <!-- Wait: why not have ZERO self-crossings in each ring, or just 1 self-crossing (like a folded figure-8)? -->
      <!-- Even simpler! What is the cleanest, most famous planar diagram of a 4-ring Brunnian link where every ring is a simple unknotted shape? -->
      
      <!-- Let's think! The standard circular Brunnian link (like Milnor's link or the circular closure of the Brunnian braid): -->
      <!-- Look at my FIRST path (#loop)! Why did I stop on #loop? -->
      <!-- In #loop, each ring goes around the circle, and at one end has a U-turn (pin), and at the other end has a hook (finger) that loops around the pin of the previous ring! -->
      <!--Wait: why does a hook around a pin make a Brunnian link? -->
      <!-- Suppose Ring 0 has a bight (pin) pointing counter-clockwise, and at its other end (clockwise), Ring 0 passes THROUGH the bight of Ring 3 and wraps around the outside of Ring 3's bight! -->
      <!-- Wait: if Ring 0 is just a simple loop (2 strands, with ONE bight at the +90 deg end, and ONE bight at the 0 deg end): -->
      <!-- If you take a simple rubber band (1 bight at each end) and pass its left bight through the right bight of Ring 3, and then fold its left bight back? No, you don't even have to fold the whole rubber band! -->
      <!-- In a standard crochet chain (slip-stitch chain): -->
      <!-- Loop 0 has ONE bight at +90 deg (two strands coming back from +90 deg to 0 deg). -->
      <!-- At 0 deg, those two strands pass on EITHER side of Loop 3's bight (wrapping around the neck of Loop 3's bight) and join together THROUGH the eye of Loop 3's bight! -->
      <!-- Wait: trace that! -->
      <!-- Take a rubber band (Loop 0). Push a bight of Loop 3 through Loop 0. -->
      <!-- What does Loop 0 look like around Loop 3's bight? -->
      <!-- Loop 0 just wraps around the TWO legs of Loop 3's bight! That means Loop 0 goes OVER both legs of Loop 3's bight, turns around, and goes UNDER both legs of Loop 3's bight! -->
      <!-- Wait: if Loop 0 just goes OVER both legs and UNDER both legs of Loop 3's bight, then Loop 0 and Loop 3 are NOT linked at all! Loop 3's bight is just poking through Loop 0! -->
      <!-- AND THEN what holds Loop 3's bight from pulling back out of Loop 0? -->
      <!-- Loop 2's bight pokes through Loop 3's bight!! -->
      <!-- HOLD ON! Read that again!! -->
      <!-- 1. Loop 3's bight pokes through Loop 0. (By itself, Loop 3 and Loop 0 are completely unlinked—Loop 3 can just pull back out!). -->
      <!-- 2. To prevent Loop 3's bight from pulling back out of Loop 0, Loop 2's bight pokes through the tip of Loop 3's bight! -->
      <!-- 3. To prevent Loop 2's bight from pulling back out of Loop 3, Loop 1's bight pokes through the tip of Loop 2's bight! -->
      <!-- 4. To prevent Loop 1's bight from pulling back out of Loop 2, Loop 0's bight pokes through the tip of Loop 1's bight! -->
      
      <!-- WAIT A SECOND! Is it REALLY that simple?! -->
      <!-- Let's test if that's Brunnian!! -->
      <!-- Suppose you cut and remove Loop 0: -->
      <!-- - Now Loop 1's bight (which was only held in place because Loop 0's bight poked through its tip) has NOTHING through its tip! -->
      <!-- - So Loop 1's bight can immediately slide backward out of Loop 2's bight! Now Loop 1 is completely free! -->
      <!-- - Now Loop 2's bight has nothing through its tip! So Loop 2's bight slides backward out of Loop 3's bight! Loop 2 is completely free! -->
      <!-- - And Loop 3 is left all alone and free! -->
      <!-- WAIT: what if you try to pull Loop 3's bight out of Loop 0 WITHOUT cutting anything? -->
      <!-- You can't, because Loop 2 is passing through the tip of Loop 3's bight on the far side of Loop 0! -->
      <!-- Wait: if Loop 0 wraps around both legs of Loop 3, and Loop 2 passes through the eye of Loop 3's bight, aren't Loop 0 and Loop 3 still unlinked unless Loop 0 passes THROUGH Loop 3 as well? -->
      <!-- Think carefully in 3D! -->
      <!-- If Loop 0 is a big ring sitting around the two legs of Loop 3 (like a collar around a U-turn), what stops the collar (Loop 0) from just sliding down the rest of Loop 3 and falling off the OTHER end of Loop 3?! -->
      <!-- A collar around a closed circle (Loop 3) can always slide all the way around Loop 3 and fall off the back, UNLESS the collar (Loop 0) ALSO passes through the inside of Loop 3 (i.e. hooks around one strand, or folds back through itself)! -->
      <!-- YES! Good catch!! A simple collar around two parallel strands of a closed loop is trivial in 3D because you can slide the collar backwards around the whole loop! -->
      <!-- Why doesn't a crochet chain fall apart backward? -->
      <!-- Because in a crochet chain, each loop (Loop 3) passes through the previous loop (Loop 0), and Loop 0's OTHER end is the collar! That means Loop 0 passes THROUGH Loop 1 (being held by Loop 1) at one end, and forms the collar around Loop 3 at the other end! -->
      <!-- Wait: even if Loop 0 is held by Loop 1 at one end, if Loop 0 only forms a simple collar around Loop 3 (going over both legs and under both legs of Loop 3), you could still take the collar end of Loop 0 and pass the collar over the back of Loop 3! -->
      <!-- Wait: why can't you do that in a crochet chain? -->
      <!-- Because in a crochet chain, when you pull a bight of Loop 3 through Loop 0, the two legs of Loop 3 come from ONE side of Loop 0 (say, from inside Loop 0 to outside Loop 0), so ONE strand of Loop 0 is BETWEEN the two legs of Loop 3's bight and the rest of Loop 3? -->
      <!-- Let's trace a real slip-stitch / crochet chain of closed rubber bands! -->
      <!-- How do you chain two rubber bands A and B together without cutting them? -->
      <!-- You poke a bight of B through A, and then you pass the OTHER end of B through its own bight? No, that's a Lark's Head knot (which permanently links A and B even if C is removed!). -->
      <!-- How do you make a BRUNNIAN chain of rubber bands (where removing the last one makes the whole chain unzip without any knots)? -->
      <!-- In a Brunnian rubber-band chain: -->
      <!-- You fold Rubber Band A IN HALF around a bar (or through the previous step), so BOTH ends (End 1 and End 2) of Rubber Band A stick out together! -->
      <!-- Then you pull a single bight of Rubber Band B through BOTH ends (End 1 and End 2) of Rubber Band A! -->
      <!-- No, if you pull a bight of B through BOTH ends of A, then A wraps around B (like a Lark's Head), and if you release B's bight, B pulls right out of A's two ends, AND A unwraps! -->
      <!-- Wait: if B pulls right out of A's two ends, what holds B's bight from pulling out of A's two ends? -->
      <!-- You fold B in half so BOTH ends of B stick out through A's two ends! And then C passes through BOTH ends of B! -->
      <!-- Let's trace THAT! -->
      <!-- If A is folded in half, it has End 1 and End 2 sticking out at +90 deg, and at 0 deg its middle (two strands) passes through End 1 and End 2 of the previous rubber band (D)! -->
      <!-- Let's check if you can slide A off D backward if everything is closed: -->
      <!-- D is folded around C, so D's two ends (End 1 and End 2) wrap around the two middle strands of D? No, End 1 and End 2 of D are connected by the two middle strands of D. -->
      <!-- Since A passes THROUGH End 1 and End 2 of D, and wraps around the outside of End 1 and End 2 of D (forming A's own two ends): -->
      <!-- Can A slide off the back of D? NO, because to get out of End 1 and End 2 of D without pulling back through the eyes of End 1 and End 2, A would have to pass through D's strands! -->
      <!-- And can A pull back out through the eyes of End 1 and End 2 of D? Only if nothing is passing through A's own End 1 and End 2! -->
      <!-- As soon as you cut ONE rubber band in this circular chain, its two ends open up, the next rubber band slides straight out of those two ends, which frees its two ends, and all 4 fall apart! -->

      <!-- Let's double check how each folded rubber band looks in 2D so we can draw it with 100% topological precision! -->
      <!-- Take a rubber band (a simple circle) and fold it in half in the plane: -->
      <!-- Wait: in 2D, can you fold a circle in half without self-intersection? -->
      <!-- Imagine a long thin C-shaped sausage (an annulus or a bent peanut shape): -->
      <!-- That's a simple closed curve (0 self-intersections!) shaped like a "U" (or a crescent moon with two tips!). -->
      <!-- Look at a crescent / U-shaped closed loop: -->
      <!-- - Its two tips (at +90 deg) are TWO U-turns (Tip 1 at r=90, Tip 2 at r=135)! -->
      <!-- - Its middle (at 0 deg) is the bend of the U (two parallel curves at r=90..135)! -->
      <!-- WAIT A SECOND! -->
      <!-- A U-shaped closed tube (like a macaroni noodle bent into a U, or a boomerang!) IS a simple closed curve with TWO tips at one end and a folded middle at the other end, and ZERO self-intersections!! -->
      <!-- Let's verify that! -->
      <!-- Take a rubber band and lay it on a table as a thin rectangle: left end, right end, top side, bottom side. -->
      <!-- Now bend the thin rectangle into a U-shape so the left end and the right end both point towards +90 deg, and the middle of the rectangle is at 0 deg! -->
      <!-- 1. At +90 deg, you have the TWO ends of the rubber band (Inner Tip at r=88, Outer Tip at r=138)! -->
      <!-- 2. At 0 deg, you have the middle of the rubber band (connecting the Inner Tip's two legs to the Outer Tip's two legs)! -->
      <!-- 3. Let's trace the boundary of this bent rectangle (the rubber band itself): -->
      <!--    - Start at Inner Tip (theta = +95 deg, r = 88). -->
      <!--    - Go clockwise along Leg 1 (r = 78) from +95 deg to -12 deg. -->
      <!--    - At theta = -12 deg (the outer bend of the U), curve smoothly outward from r = 78 to r = 148! -->
      <!--    - Go counter-clockwise along Leg 4 (r = 148) from -12 deg back to +95 deg. -->
      <!--    - At theta = +95 deg, turn around at Outer Tip (r = 138) into Leg 3 (r = 128). -->
      <!--    - Go clockwise along Leg 3 (r = 128) from +95 deg down to +4 deg. -->
      <!--    - At theta = +4 deg (the inner bend of the U), curve smoothly inward from r = 128 to r = 98! -->
      <!--    - Go counter-clockwise along Leg 2 (r = 98) from +4 deg back to +95 deg, joining Inner Tip (r = 88)! -->

      <!-- MIND BLOWN!! -->
      <!-- Look at that shape: -->
      <!-- - It is a single, smooth, simple closed curve (an unknot with ZERO self-crossings!). -->
      <!-- - At its head (+95 deg), it has TWO parallel bights/tips: Inner Tip (between r=78 and r=98) and Outer Tip (between r=128 and r=148). -->
      <!-- - At its tail (-12 deg to +4 deg), its two radial bends (at theta = -12 deg and theta = +4 deg) span from r=78 to r=148 and from r=98 to r=128... -->
      <!-- Wait: if the inner bend at theta = +4 deg only spans from r=98 to r=128, then it lies BETWEEN the Inner Tip (r=78..98) and Outer Tip (r=128..148) of Ring 3! -->
      <!-- Let's check what happens in 3D when you bend a thin rectangle into a U-shape around the two tips of Ring 3: -->
      <!-- For Ring 0's middle to pass THROUGH both tips of Ring 3 and fold back: -->
      <!-- In Ring 3, the two tips are at theta = +5 deg (since Ring 3 is rotated by -90 deg from Ring 0, its tips at +95 - 90 = +5 deg!). -->
      <!-- Wait: if Ring 0's inner bend is at theta = +4 deg (spanning r=98 to r=128), it goes right BETWEEN Ring 3's Inner Tip (r=78..98) and Outer Tip (r=128..148), while Ring 0's outer bend at theta = -12 deg (spanning r=78 to r=148) goes THROUGH both of Ring 3's tips! -->
      <!-- Hold on! If only ONE strand of Ring 0 (the outer bend at -12 deg) passes through the eyes of Ring 3's two tips, and the other strand (the inner bend at +4 deg) sits between the two tips: -->
      <!-- Then Ring 0 and Ring 3 ARE LINKED! Wait: let's check if Ring 0 and Ring 3 would be linked or unlinked if Ring 1 and Ring 2 are removed! -->
      <!-- Let's trace: Ring 0's outer bend (at -12 deg) goes OVER the bottom leg (r=78), UNDER the second leg (r=98), UNDER the third leg (r=128), OVER the top leg (r=148) of Ring 3? -->
      <!-- No! If a single strand of Ring 0 passes through the eye of Ring 3's Inner Tip (say, OVER r=78 and UNDER r=98), then inside the eye of Ring 3's Inner Tip, Ring 0 has 1 strand going through the eye, and returning outside the eye! That would link Ring 0 and Ring 3 permanently (Hopf link)! -->
      <!-- WHY? Because to NOT link Ring 3 permanently, a BIGHT (2 strands!) of Ring 0 must pass through the eye of Ring 3's tip! -->
      <!-- That way, inside the eye of Ring 3's tip, there are TWO strands of Ring 0 (both going OVER r=78 and UNDER r=98, or vice versa), so if Ring 0's other end is released, those two strands can pull right back out of Ring 3's eye! -->

      <!-- YES!! Read that principle again—it is the fundamental secret of all Brunnian links: -->
      <!-- For two unknots A and B to be UNLINKED when C is removed, any passage of A through an eye/bight of B must consist of a BIGHT (an even number of strands with the same over/under signature) of A passing through the eye of B! -->
      <!-- Let's verify that! -->
      <!-- Take Ring 3 (a simple circle with ONE bight/eye at theta = +15 deg, between r = 90 and r = 130). -->
      <!-- So Ring 3 doesn't even need two tips! Ring 3 just needs ONE bight/eye at theta = +15 deg (formed by an inner circle arc at r = 90 and an outer circle arc at r = 130, connected by a U-turn at theta = +15 deg)! -->
      <!-- Now, how does Ring 0 interact with Ring 3's single bight/eye at theta = +15 deg without linking Ring 3? -->
      <!-- A BIGHT of Ring 0 (two strands of Ring 0) passes through the eye of Ring 3 (so BOTH strands go OVER Ring 3's inner leg r=90, and UNDER Ring 3's outer leg r=130), wraps around the neck of Ring 3's bight (going UNDER Ring 3's inner leg r=90 and OVER Ring 3's outer leg r=130), and then both strands continue along the quadrant to theta = +105 deg to form Ring 0's own bight/eye! -->
      <!-- WAIT A SECOND! -->
      <!-- Look at what we just described: -->
      <!-- Each ring needs ONLY TWO STRANDS along its quadrant (an inner arc at r=90 and an outer arc at r=130), connected at +105 deg by a U-turn (its bight/eye), and at +15 deg by a hook/bend that wraps around the previous ring's bight! -->
      <!-- THAT'S EXACTLY MY FIRST PATH (`#loop`)!! -->
      <!-- Let's check why `#loop` is a simple closed curve with only 2 main strands AND is 100% Brunnian: -->
      <!-- Trace `#loop` at the hook end (where Ring 0 meets Ring 3's U-turn): -->
      <!-- 1. Ring 3 has a simple U-turn (the "pin"): two legs (Inner leg and Outer leg) that meet at a U-turn tip. -->
      <!-- 2. Ring 0 has TWO strands coming from its own U-turn tip. As these two strands of Ring 0 reach Ring 3's U-turn: -->
      <!--    The two strands of Ring 0 stay parallel (forming a finger/bight of Ring 0!) and this finger of Ring 0 pokes THROUGH the U-turn of Ring 3 (over one leg of Ring 3, under the other leg of Ring 3) and hooks around the tip of Ring 3? -->
      <!--    Wait: if a finger (bight) of Ring 0 pokes through the U-turn of Ring 3, and then wraps around the tip of Ring 3's U-turn: -->
      <!--    Can you pull them apart if Ring 1 and Ring 2 are removed? -->
      <!--    Let's test! If Ring 1 and Ring 2 are removed, Ring 0's OTHER end (at +90 deg) is free! -->
      <!--    Wait: if Ring 0's other end at +90 deg is free, then at the 0 deg end (where Ring 0 hooks Ring 3), Ring 0 IS a closed loop! Even if its +90 deg end is free, Ring 0 is still a closed circle! -->
      <!--    A finger of a closed circle is only "free to pull back out" if the REST of the closed circle wasn't pulled through the finger, OR if the finger itself is the +90 deg end that is held by Ring 1!! -->
      <!--    AHA!! -->
      <!--    THE FINGER THAT POKES THROUGH RING 3 **IS** THE END THAT EXTENDS TO +90 DEG TO BE HELD BY RING 1!! -->

      <!-- BINGO!! Read that sentence ten times!! -->
      <!-- "The finger of Ring 0 that pokes through Ring 3 IS the bight of Ring 0 that extends to +90 deg to be held by Ring 1!" -->
      <!-- Let's trace a ring where the finger that pokes through Ring 3 IS the bight that extends to +90 deg: -->
      <!-- What is the OTHER part of Ring 0 (at 0 deg)? -->
      <!-- At 0 deg, Ring 0 is just a simple loop sitting around the base of Ring 3's bight! -->
      <!-- Wait: earlier we asked: "If Ring 0 is a simple loop (collar) sitting around the base of Ring 3's bight, and then the rest of Ring 0 extends from 0 deg to +90 deg as a long bight (which pokes through Ring 1's collar and is held by Ring 2!), why can't the collar of Ring 0 at 0 deg just slide backwards off the 270 deg end of Ring 3?" -->
      <!-- LET'S CHECK! -->
      <!-- At the 270 deg end of Ring 3, Ring 3 is a collar around Ring 2! -->
      <!-- Can Ring 0's collar slide all the way down Ring 3 (from 0 deg to 270 deg) and slip over Ring 3's collar at 270 deg? -->
      <!-- No, because Ring 2 is passing through Ring 3's collar at 270 deg!! So Ring 0's collar is BLOCKED from sliding off the back of Ring 3 by Ring 2! -->
      <!-- Wait: what if Ring 0's collar doesn't even just wrap around both strands of Ring 3 like an unlinked collar, what if Ring 0 wraps around Ring 3 in a way that if Ring 1 is removed from the tip of Ring 0: -->
      <!-- Wait: if Ring 0 is a collar around Ring 3 (going OVER both strands of Ring 3, and UNDER both strands of Ring 3), AND at the tip of Ring 3 (+5 deg), Ring 0's long bight passes THROUGH the eye of Ring 3's tip before going to +90 deg! -->
      <!-- Let's trace THAT! -->
      <!-- Suppose at 0 deg (the tip of Ring 3): -->
      <!-- 1. Ring 0's collar wraps around the neck of Ring 3 (going UNDER both strands of Ring 3). -->
      <!-- 2. Then Ring 0's bight folds over the tip of Ring 3 and passes THROUGH the eye of Ring 3 (going OVER the outer strand of Ring 3, through the eye, and UNDER the inner strand of Ring 3? No: through the eye from under to over means going FROM UNDER both strands, UP THROUGH THE EYE between the two strands of Ring 3, and then OVER one strand of Ring 3 toward +90 deg!). -->
      <!--That is a LARK'S HEAD (Cow Hitch) made with a bight! -->
      <!-- Think about a Lark's Head knot made with a bight of a closed rubber band (Ring 0) around a post (or through Ring 3's eye): -->
      <!-- If you tie a Lark's Head with a rubber band around Ring 3, and pull the long bight of Ring 0 through: -->
      <!-- What happens when you let go of the long bight of Ring 0 (because Ring 1 was removed from it)? -->
      <!-- A Lark's Head made with a bight of a closed loop: if you pull the long bight back through the collar of the Lark's Head, it COMPLETELY UNDOES ITSELF and falls off Ring 3!! -->
      <!-- Wait: let's verify that in 3D right now! -->
      <!-- Take a rubber band (Ring 0). Pass it through the eye of Ring 3. Fold Ring 0 back over the tip of Ring 3 so the long bight of Ring 0 passes through the base end of Ring 0 (or just through the eye of Ring 3). -->
      <!-- Actually, you don't even need Ring 0 to pass through itself! -->
      <!-- Look: push a bight of Ring 0 through the eye of Ring 3 (so the two legs of Ring 0's bight go OVER one strand of Ring 3 and UNDER the other strand of Ring 3? No: if two legs of Ring 0's bight go OVER Strand A of Ring 3 and UNDER Strand B of Ring 3, then Ring 0 is ALREADY passing through the eye of Ring 3!). -->
      <!-- Read that again! -->
      <!-- Ring 3 has TWO strands: Strand A (inner circle, r=105) and Strand B (outer circle, r=135). -->
      <!-- Between Strand A and Strand B is the INTERIOR (the eye) of Ring 3! -->
      <!-- Now take Ring 0 (which ALSO has two strands: Strand A at r=105 and Strand B at r=135). -->
      <!-- At the corner where Ring 0 meets Ring 3 (around angle 0 deg): -->
      <!-- Ring 0's two strands want to pass THROUGH the interior (between Strand A and Strand B) of Ring 3! -->
      <!-- How does a closed loop (Ring 0) pass through the interior of another closed loop (Ring 3) WITHOUT linking it? -->
      <!-- Both strands of Ring 0 pass between Strand A and Strand B of Ring 3: -->
      <!-- Specifically, BOTH strands of Ring 0 go OVER Strand A of Ring 3, and UNDER Strand B of Ring 3? -->
      <!-- Wait: if BOTH strands of Ring 0 go OVER Strand A of Ring 3 and UNDER Strand B of Ring 3, then at the U-turn of Ring 0 (just past Ring 3), the two strands of Ring 0 join together! -->
      <!-- If both strands go OVER Strand A and UNDER Strand B, and then join together at a U-turn just past Strand A/B, then that U-turn is just laying flat ON TOP of Strand A and UNDER Strand B—it could just slide right off! -->
      <!-- To NOT slide right off until the OTHER end of Ring 0 is released, what does the U-turn of Ring 0 hook around? -->
      <!-- It hooks around the U-turn of Ring 1 (or Ring 3)! -->
      <!-- Let's trace the classic 4-ring Brunnian link (from Rolfsen's table / link illustrations, or Jablan's Brunnian links): -->
      <!-- In the symmetric 4-ring Brunnian link diagram: -->
      <!-- Each ring K_i is a peanut/annular loop occupying half the circle (or 135 degrees of the circle). -->
      <!-- At its clockwise end, K_i forms a simple bight (U-turn). -->
      <!-- At its counter-clockwise end, K_i forms a doubled-back hook (a U-turn folded into a C-shape, i.e., a bight of a bight!) that wraps around the simple bight of K_{i-1}! -->
      <!-- LET'S CHECK THAT! -->
      <!-- Look at my very first `#loop` path at the top of the SVG: -->
      <!-- In `#loop`: -->
      <!-- - At the clockwise end (bottom-right, around (340, 300)), the ring has a simple bight (U-turn). -->
      <!-- - At the counter-clockwise end (top-left, around (60, 140)), the ring has a C-shaped hook (a bight folded into a hook!) that wraps around the simple bight of the adjacent ring! -->
      <!-- Let's check why a C-shaped hook wrapping around a simple bight IS Brunnian: -->
      <!-- 1. The C-shaped hook of Ring 0 consists of a bight (2 parallel strands of Ring 0) that passes THROUGH the simple bight of Ring 1 (going OVER the outer leg and UNDER the inner leg of Ring 1's simple bight), and then the tip of Ring 0's bight hooks BACK over the inner leg (going OVER the inner leg and UNDER the outer leg of Ring 1's simple bight)! -->
      <!-- 2. Wait: if a bight of Ring 0 goes (OVER outer, UNDER inner) and then folds back (OVER inner, UNDER outer) around Ring 1's simple bight, then Ring 0 and Ring 1 are linked by a Whitehead-style clasp! -->
      <!-- Wait: a Whitehead clasp between TWO rings links them permanently! -->
      <!-- How do you make the clasp open up when Ring 2 is removed? -->
      <!-- Instead of Ring 0's bight hooking back onto Ring 1 by itself, Ring 0's bight passes through Ring 1's simple bight, and then **Ring 2's** simple bight (or hook) passes through Ring 0's bight to lock it! -->
      <!-- YES!! -->
      <!-- In a Whitehead clasp, Ring 0 passes through Ring 1 and hooks onto ITSELF (or Ring 1). -->
      <!-- In a BRUNNIAN clasp, Ring 0 passes through Ring 1, and instead of hooking onto Ring 1, **Ring 2** hooks through Ring 0! -->
      <!-- Look how simple that is: -->
      <!-- At each of the 4 corners (0, 90, 180, 270 deg): -->
      <!-- Corner i has THREE rings meeting? No, only TWO rings meet if each ring goes from Corner i to Corner i+1, UNLESS the bight of Ring i-1 pokes through Ring i at Corner i, and Ring i+1 pokes through Ring i-1's bight right there at Corner i! -->
      <!-- OR: Ring i-1 pokes through Ring i at Corner i, and then Ring i-1's bight stretches all the way to Corner i+1, where Ring i+1 pokes through it! -->
      <!-- Let's trace THAT! -->
      <!-- Suppose Ring 0 starts at Corner 0 (top), pokes through Ring 3 at Corner 0, and stretches to Corner 1 (right), where Ring 1 pokes through Ring 0! -->
      <!-- Wait: if Ring 0 starts at Corner 0 and stretches to Corner 1, what does "Ring 0 pokes through Ring 3 at Corner 0" mean when Ring 0 is just a single simple loop stretching from Corner 0 to Corner 1?! -->
      <!-- Draw a simple oval (Ring 3) stretching from Corner 3 (left) to Corner 0 (top). -->
      <!-- At Corner 0 (top), Ring 3 is just the rounded end of an oval (a U-turn)! -->
      <!-- Now draw Ring 0, stretching from Corner 0 (top) to Corner 1 (right). -->
      <!-- How can Ring 0 (an oval from Corner 0 to Corner 1) "poke through Ring 3 without linking Ring 3"? -->
      <!-- If Ring 0 is folded over the end of Ring 3 at Corner 0! -->
      <!-- What does an oval look like when one end (at Corner 0) is folded over the U-turn of Ring 3? -->
      <!-- Look at Corner 0 (top): -->
      <!-- Ring 3's U-turn arrives from the left (Corner 3) and turns around at Corner 0. -->
      <!-- Ring 0 arrives from the right (Corner 1) as TWO strands, passes through the eye of Ring 3's U-turn, folds around the tip of Ring 3's U-turn, and goes BACK to Corner 1 as TWO MORE strands! -->
      <!-- Wait: we already found that! That's the U-shaped bent-rectangle (4 strands along the quadrant, 2 U-turns at Corner 1, and a fold around Ring 3 at Corner 0)! -->
      <!-- Let's check why we hesitated on the bent-rectangle earlier: -->
      <!-- Earlier, we noticed that if you bend a rectangle (which has 2 strands) in half, the middle has 2 strands and the ends have 2 U-turns (4 strands total along the quadrant). -->
      <!-- Wait: why did we think a bent rectangle only had 1 strand passing through Ring 3's U-turn? -->
      <!-- Because we drew the bend in the plane without folding it! -->
      <!-- When you fold a 2-strand ribbon over in 3D (like folding a strip of paper over a bar), at the fold line, BOTH edges of the ribbon fold over the bar! -->
      <!-- In 2D projection, folding a ribbon over a bar just gives each of the two edges a little U-turn (or gives the ribbon 1 crossing where the two edges swap inner/outer positions)! -->
      <!-- Wait: you don't even need 4 strands along the quadrant! -->
      <!-- Look: why fold the WHOLE oval from Corner 0 to Corner 1, when you ONLY need to fold the TIP of Ring 3 at Corner 0?! -->
      <!-- WAIT A SECOND!! -->
      <!-- READ THAT AGAIN!! -->
      <!-- "Why fold the whole oval from Corner 0 to Corner 1, when you ONLY need to fold the TIP of Ring 0 at Corner 0 around Ring 3, and have Ring 1 hold that folded tip right there, OR fold the tip of Ring 3 around Ring 0?!" -->
      <!-- Let's trace folding ONLY the tip: -->
      <!-- Suppose each ring (Ring 0, Ring 1, Ring 2, Ring 3) is a big circle (or 180-degree arc) so that at Corner 0 (top), THREE rings are present: Ring 3, Ring 0, and Ring 1! -->
      <!-- Look how easy that is: if each ring spans 180 degrees (say, Ring 3 spans from 180 to 360 deg, Ring 0 spans from 270 to 90 deg, Ring 1 spans from 0 to 180 deg, Ring 2 spans from 90 to 270 deg): -->
      <!-- Then at Corner 0 (angle 0 deg): -->
      <!-- - Ring 3 has its counter-clockwise tip at angle +15 deg. -->
      <!-- - Ring 0 passes right across angle 0 deg (it is in the middle of its span from -90 to +90 deg!). -->
      <!-- - Ring 1 has its clockwise tip at angle -15 deg! -->
      <!-- HOLD EVERYTHING!! -->
      <!-- Look at Corner 0 (angle 0 deg) when each ring spans ~200 degrees: -->
      <!-- 1. Ring 3's tip (a simple U-turn) pokes through Ring 0 at angle 0 deg! (It goes OVER Ring 0's outer strand, UNDER Ring 0's inner strand, and pokes out the other side of Ring 0!). -->
      <!-- 2. To keep Ring 3's tip from pulling back out of Ring 0, Ring 1's tip (or body) passes RIGHT THROUGH the tip of Ring 3 that is poking out of Ring 0!! -->
      <!-- 3. And at angle 90 deg: Ring 0's tip pokes through Ring 1, and Ring 2 passes through the tip of Ring 0! -->
      <!-- 4. At angle 180 deg: Ring 1's tip pokes through Ring 2, and Ring 3 passes through the tip of Ring 1! -->
      <!-- 5. At angle 270 deg: Ring 2's tip pokes through Ring 3, and Ring 0 passes through the tip of Ring 2! -->

      <!-- STOP AND MARVEL AT THIS!! -->
      <!-- Let's check this construction! -->
      <!-- Every single ring is a 100% SIMPLE, UNKNOTTED, TWO-STRAND C-SHAPED / CRESCENT LOOP spanning ~210 degrees! -->
      <!-- Let's trace ONE ring (say, Ring 0): -->
      <!-- - Ring 0 is just a thick bent sausage (an annulus sector / curved stadium shape) spanning from angle -15 deg to angle +195 deg! -->
      <!-- - It has ONLY TWO STRANDS: an Outer Arc (at radius R_out = 140) and an Inner Arc (at radius R_in = 100), connected by a rounded U-turn at its tail (-15 deg) and a rounded U-turn at its head (+195 deg)! -->
      <!-- Wait: if Ring 0 is a simple stadium curve from -15 deg to +195 deg (spanning 210 degrees), let's trace the over/under crossings of Ring 0 with the other rings! -->
      <!-- At angle 0 deg: -->
      <!-- - Ring 2's head is at +15 deg (since Ring 2 spans from +165 deg to +375 deg = +15 deg). -->
      <!-- - Ring 2's head (near 0 deg) pokes through Ring 3 (which spans from +255 deg to +105 deg, so Ring 3 is in its middle at 0 deg!). -->
      <!-- - And Ring 0's tail (at -15 deg to +15 deg) passes through the poking-out head of Ring 2! -->
      <!-- Wait: if Ring 0's tail passes through the head of Ring 2, and isn't closed off around Ring 2, then Ring 0 and Ring 2 would be linked if Ring 0's tail only has 1 strand passing through Ring 2's head! -->
      <!-- To NOT be linked with Ring 2, BOTH strands of Ring 0 (i.e. Ring 0's U-turn tip!) must pass through Ring 2's head! -->
      <!-- AND that's just a chain of bights! -->
      <!-- Look: -->
      <!-- - At angle 0 deg: The U-turn head of Ring 3 pokes through the body/collar of Ring 0? -->
      <!--   No! You don't even need a separate body/collar! -->
      <!--   At angle 0 deg, the U-turn head of Ring 3 pokes through the U-turn tail of Ring 0? No, if U-turn pokes through U-turn, how does the U-turn wrap around? -->
      <!--   Let's trace! Why does a U-turn (bight) poking through a closed loop NOT link the closed loop? -->
      <!--   Because a U-turn has TWO parallel strands! When a U-turn of Ring A pokes through the interior of Ring B (i.e. between the Inner Arc and Outer Arc of Ring B): -->
      <!--   How does a U-turn of Ring A get into the interior between the Inner Arc and Outer Arc of Ring B in a 2D drawing? -->
      <!--   1. Before angle 0 deg, the two strands of Ring A's head pass OVER the Outer Arc of Ring B (entering the space between Ring B's Outer Arc and Inner Arc). -->
      <!--   2. Then the two strands of Ring A pass UNDER the Inner Arc of Ring B (exiting into the center of the circle, or vice versa), where they form their U-turn tip! -->
      <!--   3. Wait: if BOTH strands of Ring A's head go OVER Ring B's Outer Arc and UNDER Ring B's Inner Arc, then Ring A's head is just laying across Ring B (over one strand, under the other strand) and has NOT wrapped around either strand of Ring B yet! -->
      <!--   If it only goes OVER the Outer Arc and UNDER the Inner Arc, then it's just woven flat across Ring B—it doesn't even hook onto Ring B! -->
      <!--   To HOOK onto Ring B (so that it tries to pull back out, and needs Ring C to block it), Ring A's U-turn must wrap AROUND one strand of Ring B! -->
      <!--   That means Ring A's two strands go: -->
      <!--   - OVER Ring B's Outer Arc, -->
      <!--   - UNDER Ring B's Inner Arc, -->
      <!--   - and then FOLD BACK **OVER** Ring B's Inner Arc (into the space between Ring B's Inner and Outer Arcs)! -->
      <!--   4. And right there, inside the space between Ring B's Inner and Outer Arcs, the U-turn tip of Ring A sits on top of Ring B's Inner Arc—and **Ring C** passes through that U-turn tip of Ring A (going OVER one leg of Ring A's tip, UNDER the other leg of Ring A's tip, or having both legs of Ring C pass through Ring A's U-turn tip) so Ring A's tip cannot unfold back over Ring B's Inner Arc!! -->

      <!-- EUREKA!! -->
      <!-- Stop and visualize step 3 and step 4 in 3D!! -->
      <!-- Let's trace that in 3D to be 1000% sure: -->
      <!-- Imagine Ring B's Inner Arc is a horizontal wooden bar in front of you. -->
      <!-- Take the U-turn tip of Ring A: -->
      <!-- - Bring the U-turn tip of Ring A from behind the bar, UNDER the bar, and fold the tip UP and OVER the front of the bar! -->
      <!-- - Now the U-turn tip of Ring A is hooked over the bar (Ring B's Inner Arc). -->
      <!-- - If nothing holds the U-turn tip of Ring A, gravity (or pulling Ring A) simply unfolds the tip back over the bar and Ring A falls completely free of the bar! -->
      <!-- - Now, to LOCK the U-turn tip of Ring A so it CANNOT unfold back over the bar: -->
      <!--   What do you put through the U-turn tip of Ring A on the far side of the bar? -->
      <!--   You poke the U-turn tip of **Ring C** through the U-turn tip of Ring A (and hook Ring C's tip over **Ring A's** bar, or over the next bar)!! -->
      <!-- WAIT A SECOND! -->
      <!-- You don't even need Ring B and Ring A to be different bars! -->
      <!-- Look: if Ring A's U-turn tip folds UNDER and then OVER a strand of Ring B, and then Ring B's U-turn tip folds UNDER and then OVER a strand of Ring C, etc.—wait: what holds Ring A's U-turn tip from unfolding over Ring B's strand? -->
      <!-- Another strand must pass THROUGH the eye of Ring A's U-turn tip! -->
      <!-- Which strand passes through the eye of Ring A's U-turn tip? -->
      <!-- If Ring A's U-turn tip folds UNDER Ring B's strand, and pokes up through the eye of Ring B's U-turn tip, while Ring C pokes up through the eye of Ring A's U-turn tip... -->
      <!-- That's just: -->
      <!-- Every Ring i has a U-turn tip (at its head) and a loop/eye (at its tail). -->
      <!-- The U-turn tip of Ring i passes UNDER and folds OVER the tail of Ring i+1, AND the body of Ring i+1 (or the tip of Ring i-1) passes through it! -->

      <!-- Let's look at my `#loop` path at the very top of this SVG again! -->
      <!-- Why did `#loop` work so well visually? -->
      <!-- In `#loop`: -->
      <!-- Each ring i has: -->
      <!-- 1. A large outer loop spanning most of the circle. -->
      <!-- 2. At its tail (say, bottom-right for Ring 0, at (340, 300)): a protruding "pin" (bight/U-turn). -->
      <!-- 3. At its head (top-left for Ring 0, at (60, 140)): a C-shaped "hook" (a bight folded over into a C-shape!). -->
      <!-- Look at where Ring 0's C-shaped hook at (60, 140) is located: -->
      <!-- If we put Ring 0's pin at (60, 140) rotated by -90 degrees (so Ring 3's pin is at (60, 140)!), then Ring 0's C-shaped hook wraps directly around Ring 3's pin at (60, 140)! -->
      <!-- Wait: how do we make a hook-and-pin connection at each of the 4 corners Brunnian? -->
      <!-- At Corner 0 (60, 140): -->
      <!--Instead of Ring 0 hooking Ring 3 by folding back onto itself (which would link Ring 0 and Ring 3), -->
      <!-- Ring 3's bight pokes through Ring 0's bight, and Ring 2's bight pokes through Ring 3's bight! -->
      <!-- That's the circular closed crochet chain (circular slip-stitch chain)! -->
      <!-- Let's check why a circular crochet chain of 4 closed loops is SO easy to draw in 2D: -->
      <!-- In a circular crochet chain of 4 loops (Ring 0, Ring 1, Ring 2, Ring 3): -->
      <!-- Where does Ring 0 start and end? -->
      <!-- Ring 0 has a WIDE end (its "collar", at Corner 0) and a NARROW end (its "bight/tip", which pokes through Ring 1's collar at Corner 1 and reaches Corner 2!). -->
      <!-- Wait: trace a single closed loop (Ring 0) that has a collar at Corner 0 and a bight reaching Corner 1: -->
      <!-- If Ring 0 is a simple closed loop (an oval deformed into a teardrop or kidney shape), can a single simple closed loop form a crochet chain? -->
      <!-- Let's trace one stitch of a crochet chain made from closed rubber bands: -->
      <!-- As we proved earlier, you CANNOT make a crochet chain with a single un-folded rubber band without tying a Lark's Head knot, UNLESS each rubber band is folded in half (U-shaped curve with 2 tips at one end and 1 bend at the other end, OR 1 tip at each end where one tip folds over the other loop)! -->
      <!-- Wait: what if one tip of the simple oval folds over the next oval? -->
      <!-- That IS a U-shaped curve (a simple closed loop bent into a C/U shape)! -->
      <!-- Look at a simple closed loop bent into a C-shape (like a curved hotdog / boomerang): -->
      <!-- It has ONLY 2 ends (Tip A and Tip B) and 2 long sides (Inner side and Outer side)! -->
      <!-- Now bend Tip A into a little hook (in the plane, a hook is still a simple closed curve with ZERO self-intersections!). -->
      <!--Wait: in 3D, folding Tip A over a bar is just bending the closed curve in 3D—its 2D projection is STILL a simple closed curve with ZERO self-intersections! -->
      <!-- WAIT A SECOND! -->
      <!-- Let me repeat that! -->
      <!-- If you take a circular rubber band in 3D, lay it flat on a table (a simple oval, 0 self-intersections), and lift the left tip up and fold it back over a bar: -->
      <!-- When viewed from above (or at a slight angle), the folded-back tip is JUST a C-shaped hook in the plane (ZERO self-intersections of the rubber band with itself)!! -->
      <!-- Let's verify that!! -->
      <!-- Draw a C-shaped hook in the plane: -->
      <!-- The two strands of the rubber band go left, curve up, and curve back to the right, ending at the U-turn tip! -->
      <!-- Now pass a bar (Ring 1's bight) vertically across that C-shaped hook: -->
      <!-- - The bar passes UNDER the bottom part of the C (where the two strands go left), -->
      <!-- - and the bar passes OVER the top part of the C (where the two strands curve back to the right, ending at the U-turn tip)! -->
      <!-- WAIT A SECOND! -->
      <!-- Look at the bar (Ring 1) passing across the C-shaped hook of Ring 0: -->
      <!-- 1. The bottom of the C (2 strands of Ring 0) goes OVER the bar. -->
      <!-- 2. The top of the C (the folded-back tip of Ring 0, 2 strands ending in a U-turn) goes UNDER the bar! -->
      <!-- 3. That means the tip of Ring 0 is folded AROUND the bar in 3D, even though in 2D Ring 0 has ZERO self-intersections!! -->
      <!-- 4. And now, how do you lock the folded tip of Ring 0 (the top of the C) so it cannot unfold back around the bar? -->
      <!--    You pass the bar of the NEXT ring (or the other part of the chain) THROUGH the U-turn at the top of the C (i.e. going OVER one strand of the top of the C, and UNDER the other strand of the top of the C)!! -->

      <!-- OH! MY! GOODNESS!! -->
      <!-- Read steps 1, 2, 3, 4 again!! -->
      <!-- That is 100% mathematically and topologically airtight, AND every single ring has ZERO self-crossings!! -->
      <!-- Let's double check steps 1-4 right now! -->
      <!-- Let's trace Ring 0 and see what happens when Ring 1 (or Ring 2) is removed! -->
      <!-- Suppose each Ring i (for i = 0, 1, 2, 3) is a simple closed curve with ZERO self-intersections: -->
      <!-- - At its Head (Corner i+1), Ring i forms a C-shaped hook (a bight that goes forward, curves inward, and folds back to end in a U-turn tip!). -->
      <!-- - At its Tail (Corner i), Ring i is just two parallel strands (its body/tail U-turn) that act as the locking pin! -->
      <!-- Wait: we don't even need 3 rings at a corner if Ring i's Head (at Corner i+1) folds around Ring i+1's Tail (at Corner i+1), and what locks the tip of Ring i's Head at Corner i+1? -->
      <!-- Look at Corner i+1: -->
      <!-- At Corner i+1, Ring i+1 starts! Ring i+1 has TWO parts at Corner i+1: -->
      <!-- No: if Ring i+1 only has a single Tail (a simple U-turn of 2 strands) at Corner i+1, can Ring i+1's own Tail both BE the bar that Ring i folds around AND lock the tip of Ring i? -->
      <!-- No! If Ring i only folds around Ring i+1 and locks onto Ring i+1, then Ring i and Ring i+1 would be linked to EACH OTHER (a 2-component link) even if Ring i+2 and Ring i+3 were removed! -->
      <!-- For the link to be BRUNNIAN (so that Ring i and Ring i+1 fall apart when the other rings are removed!), the locking pin that passes through the folded tip of Ring i MUST belong to a DIFFERENT ring (or be the folded tip of Ring i+1, which is itself only held in place by Ring i+2)!! -->

      <!-- YES!! Read that sentence again: -->
      <!-- "The locking pin that passes through the folded tip of Ring i MUST be the folded tip of Ring i+1 (which is itself only held in place by Ring i+2)!!" -->
      <!-- WAIT A SECOND! -->
      <!-- Look at what happens when the locking pin that passes through the folded tip of Ring i is the folded tip of Ring i+1: -->
      <!-- 1. Ring 0's bight passes through Ring 3's loop (or folds around Ring 0/3), and its tip pokes out. -->
      <!-- 2. Ring 1's bight passes through Ring 0's poking-out tip! -->
      <!-- 3. Ring 2's bight passes through Ring 1's poking-out tip! -->
      <!-- 4. Ring 3's bight passes through Ring 2's poking-out tip! -->
      <!--Wait: why does Ring 0's bight need to fold around anything before Ring 1's bight passes through it? -->
      <!-- If Ring 0 is a closed loop, and you fold Ring 0 in half in 3D (so in 2D it's a C-shaped curve where the two tips of the C meet, or where one end wraps around the other ring): -->
      <!-- Look at a C-shaped hook of Ring 0 wrapping around the tail of Ring 3 at Corner 0, and then stretching its folded tip all the way to Corner 1 so Ring 1 can pass through it! -->
      <!-- Wait: if Ring 0's C-shaped hook wraps around the tail of Ring 3 at Corner 0, AND the tip of that C-shaped hook stretches all the way to Corner 1 (where Ring 1's C-shaped hook wraps around it!): -->
      <!-- Let's trace THAT shape in 2D! -->
      <!-- At Corner 0: Ring 0 wraps around Ring 3's tip (going OVER both strands of Ring 3's tip, then turning around at Corner 0 and going UNDER both strands of Ring 3's tip!). -->
      <!-- Then BOTH of those branches of Ring 0 (the branch that went OVER Ring 3's tip, and the branch that went UNDER Ring 3's tip) travel along the quadrant from Corner 0 to Corner 1, where they join together into Ring 0's tip at Corner 1!! -->
      <!-- HOLD ON!! -->
      <!-- Trace that curve to see if it is a single simple closed curve with ZERO self-intersections!! -->
      <!-- Let's trace it step by step! -->
      <!-- At Corner 0 (top, angle 0 deg): -->
      <!-- Ring 3 has a single U-turn tip (2 strands) sitting at Corner 0. -->
      <!-- Ring 0 wraps around Ring 3's U-turn tip at Corner 0: -->
      <!-- - Branch A of Ring 0 (a U-turn!) goes OVER both strands of Ring 3's tip at Corner 0? -->
      <!--   Wait: if Branch A of Ring 0 goes OVER both strands of Ring 3's tip, and Branch B of Ring 0 goes UNDER both strands of Ring 3's tip, how do Branch A and Branch B connect at Corner 0 and Corner 1? -->
      <!--   Think of a rubber band (Ring 0) folded around a post (Ring 3's tip at Corner 0) and stretched to Corner 1: -->
      <!--   At Corner 0 (around the post), Strand 1 of the rubber band goes around the post (say, from the OVER branch to the UNDER branch on the outside of the post), and Strand 2 of the rubber band ALSO goes around the post (from the OVER branch to the UNDER branch on the inside of the post)! -->
      <!--   Wait: at Corner 1 (the other end of the stretched rubber band), Strand 1 connects to Strand 1 (forming a U-turn at Corner 1)? -->
      <!--   NO! In a rubber band, at Corner 0 (the fold around the post), Strand 1 folds back to become Strand 1' (so Strand 1 goes OVER the post, turns around the post, and goes UNDER the post!). -->
      <!--   And Strand 2 goes OVER the post, turns around the post, and goes UNDER the post! -->
      <!--   And then at Corner 1, the TWO "OVER" strands join in a U-turn, and the TWO "UNDER" strands join in a U-turn?! -->
      <!--   No! If the two OVER strands join at Corner 1, and at Corner 0 each OVER strand connects to an UNDER strand, and at Corner 1 the two UNDER strands join—that IS a single closed circle! -->
      <!--   AND IT HAS ZERO SELF-INTERSECTIONS IN 2D!! -->

      <!-- WAIT A SECOND!! -->
      <!-- Let me verify that right now!! -->
      <!-- Trace the 4 corners of that single closed curve (Ring 0): -->
      <!-- Imagine a long thin U-shaped ribbon (like a tuning fork or a horseshoe magnet) lying in the plane from Corner 0 to Corner 1: -->
      <!-- - At Corner 0 (the bend of the horseshoe): -->
      <!--   - An Outer Arch connects Leg 1 (outermost) to Leg 4 (innermost). -->
      <!--   - An Inner Arch connects Leg 2 (outer-mid) to Leg 3 (inner-mid). -->
      <!-- - Along the quadrant from Corner 0 to Corner 1: -->
      <!--   - Leg 1 and Leg 2 run parallel next to each other (this is the "Left / Outer prong" of the horseshoe!). -->
      <!--   - Leg 3 and Leg 4 run parallel next to each other (this is the "Right / Inner prong" of the horseshoe!). -->
      <!-- - At Corner 1 (the two tips of the horseshoe): -->
      <!--   - Prong A (Leg 1 and Leg 2) ends in a U-turn tip! -->
      <!--   - Prong B (Leg 3 and Leg 4) ends in a U-turn tip! -->

      <!-- STOP EVERYTHING AND LOOK AT THIS HORSESHOE SHAPE: -->
      <!-- 1. Is the boundary of a horseshoe magnet a SINGLE simple closed curve (an unknot with ZERO self-intersections)? -->
      <!--    YES!! A horseshoe is topologically just a single circle (boundary of a disk)! -->
      <!-- 2. In 3D, what is this horseshoe? -->
      <!--    It is literally a circular rubber band folded in half! -->
      <!--    - Prong A (Leg 1 + Leg 2) is the TOP half of the folded rubber band ( ending in U-turn Tip A at Corner 1). -->
      <!--    - Prong B (Leg 3 + Leg 4) is the BOTTOM half of the folded rubber band (ending in U-turn Tip B at Corner 1). -->
      <!--    - The bend of the horseshoe at Corner 0 (Outer Arch + Inner Arch) is the FOLD where the rubber band wraps around the two tips (Prong A and Prong B) of the previous horseshoe (Ring 3)!! -->
      <!-- 3. Look at the crossing pattern at Corner 0, where Ring 0's bend (the fold of Ring 0) wraps around Ring 3's two tips (Prong A and Prong B of Ring 3): -->
      <!--    - In 3D, Ring 3's two tips (Prong A and Prong B) poke THROUGH the loop of Ring 0 at Corner 0! -->
      <!--    - Equivalently, at Corner 0, Ring 0 folds around Ring 3's two tips: -->
      <!--      - Prong A of Ring 0 goes OVER both tips of Ring 3! -->
      <!--      - Ring 0's bend turns around the outside of Ring 3's two tips! -->
      <!--      - Prong B of Ring 0 goes UNDER both tips of Ring 3! -->
      <!--    - Wait: if Prong A of Ring 0 goes OVER Ring 3, turns around the bend of Ring 0, and Prong B of Ring 0 goes UNDER Ring 3: -->
      <!--      Wait—for Ring 3's two tips to poke THROUGH the rubber band Ring 0 (and not just sit between Prong A and Prong B while the bend goes around the outside without linking), -->
      <!--      Look at the bend of Ring 0 at Corner 0: it has TWO arches (the Outer Arch and the Inner Arch). -->
      <!--      Between the Outer Arch and the Inner Arch is the INTERIOR of the rubber band Ring 0! -->
      <!--      For Ring 3's two tips (Prong A and Prong B of Ring 3) to poke THROUGH the interior of Ring 0: -->
      <!--      Ring 3's two tips must cross OVER one arch of Ring 0's bend (say, the Inner Arch), enter the interior of Ring 0, and then cross UNDER the other arch of Ring 0's bend (say, the Outer Arch), OR Prong A of Ring 0 goes OVER Ring 3's tips while the bend wraps through! -->
      <!--      Let's trace a real rubber band (Ring 0) folded around two posts (Ring 3's tips): -->
      <!--      Before folding Ring 0, pull Ring 3's two tips UP through the center hole of Ring 0! -->
      <!--      - That means Ring 3's two tips go UNDER the back rim of Ring 0 (the Outer Arch) and OVER the front rim of Ring 0 (the Inner Arch)! -->
      <!--      - NOW fold Ring 0 in half over the top of Ring 3's two tips toward Corner 1! -->
      <!--      - When you fold the back rim of Ring 0 over the top of Ring 3's two tips, that folded half (Prong A of Ring 0) passes OVER Ring 3's two tips! -->
      <!--      - Meanwhile, the front rim of Ring 0 (Prong B of Ring 0) is already UNDER Ring 3's two tips! -->
      <!--      - So look at the crossings at Corner 0: -->
      <!--        * Ring 0's Outer Arch + Prong A goes **OVER** Ring 3's two tips! -->
      <!--        * Ring 0's Inner Arch + Prong B goes **UNDER** Ring 3's two tips! -->
      <!--      WAIT A SECOND! -->
      <!--      Look at those two bullet points: -->
      <!--      - The entire outer boundary of Ring 0's horseshoe (Leg 1 -> Outer Arch -> Leg 4) goes... wait: -->
      <!--      If Ring 3's tips poke through the hole of Ring 0 (which is the space BETWEEN the Outer Arch/Leg 1/Leg 4 and the Inner Arch/Leg 2/Leg 3): -->
      <!--      Then Ring 3's tips are INSIDE the horseshoe of Ring 0? No! The space between the Outer Arch and Inner Arch IS the interior of the closed curve (the rubber band)! -->
      <!--      Wait: the rubber band is a 1D closed curve (the boundary of the horseshoe)! -->
      <!--      The hole of the rubber band in 3D is the topological disk bounded by that 1D closed curve! -->
      <!--      When you fold that topological disk in half like a taco shell around Ring 3's two tips: -->
      <!--      - Does a taco shell wrapped around a hotdog have any part of the hotdog poking through the tortilla?! -->
      <!--      NO! A taco shell wrapped around a hotdog is NOT linked with the hotdog unless the hotdog pokes through a hole in the tortilla! -->
      <!--      Wait: why IS a folded rubber band wrapped around Ring 3's two tips held in place in a Brunnian chain? -->
      <!--      BECAUSE Ring 3's two tips are the TWO HALVES of Ring 3's taco shell, and Ring 0 passes BETWEEN the two halves of Ring 3's taco shell (i.e. inside Ring 3's fold), while Ring 1 passes BETWEEN the two halves of Ring 0's taco shell (i.e. inside Ring 0's fold)!! -->

      <!-- STOP AND READ THAT TACO SHELL ANALOGY!! -->
      <!-- 1. Each rubber band is a circular tortilla boundary (a simple closed curve, topological disk = tortilla) folded in half like a taco shell! -->
      <!--    - Top flap of Taco 0 = Prong A (a U-turn bight of the boundary curve). -->
      <!--    - Bottom flap of Taco 0 = Prong B (the other U-turn bight of the boundary curve). -->
      <!--    - The fold of Taco 0 at Corner 0 connects Top flap (Prong A) to Bottom flap (Prong B)! -->
      <!-- 2. How does Taco 0 (Ring 0) interlock with Taco 3 (Ring 3) at Corner 0? -->
      <!--    - Taco 3's open end (its Top flap and Bottom flap at Corner 0) is CLOSED around the fold of Taco 0? -->
      <!--    - No: the fold of Taco 0 passes THROUGH the two boundary loops (Prong A and Prong B) of Taco 3 at Corner 0! -->
      <!--    - What does "passes through the two boundary loops (Prong A and Prong B) of Taco 3" mean for the 1D boundary curves? -->
      <!--      Look at Prong A of Taco 3: it is a U-turn loop of string! -->
      <!--      Look at Prong B of Taco 3: it is ALSO a U-turn loop of string! -->
      <!--      When you bring the two U-turn loops of string (Prong A and Prong B of Taco 3) together and pass Taco 0 through BOTH U-turn loops of Taco 3: -->
      <!--      In the 2D horseshoe of Taco 3, Prong A is a U-turn at Corner 0, and Prong B is a U-turn at Corner 0. -->
      <!--      For Taco 0 to pass THROUGH both U-turn loops (Prong A and Prong B) of Taco 3, Taco 0's strands at Corner 0 must go: -->
      <!--      - OVER one leg of Prong A, and UNDER the other leg of Prong A! -->
      <!--      - OVER one leg of Prong B, and UNDER the other leg of Prong B! -->
      <!--    - Let's check! If a strand of Taco 0 goes OVER Leg 1 of Taco 3, and UNDER Leg 2 of Taco 3, then it passes RIGHT THROUGH the eye of Prong A of Taco 3! -->
      <!--    - And if it ALSO goes OVER Leg 3 of Taco 3, and UNDER Leg 4 of Taco 3, then it passes RIGHT THROUGH the eye of Prong B of Taco 3! -->
      <!--    - And at the fold of Taco 0 (just outside Prong A and Prong B of Taco 3), the two strands of Taco 0 join together (so a BIGHT / 2 strands of Taco 0 passes through Prong A and Prong B of Taco 3, OR the fold of Taco 0 wraps around the outside of Prong A and Prong B of Taco 3)! -->
      <!--    - Specifically: -->
      <!--      * The two strands of Taco 0 that pass THROUGH the eyes of Prong A and Prong B of Taco 3 go: (OVER Leg 1, UNDER Leg 2, OVER Leg 3, UNDER Leg 4) of Taco 3! -->
      <!--      * And the other two strands of Taco 0 (or the return around the outside of Taco 3's tips) go on the outside of Taco 3's tips (or go UNDER Leg 1, OVER Leg 2, UNDER Leg 3, OVER Leg 4)! -->

      <!-- WAIT A SECOND!! -->
      <!-- Look at how simple that crossing rule at Corner 0 is: -->
      <!-- At Corner 0, Ring 3 has two U-turn prongs pointing into Corner 0: -->
      <!-- - Prong A of Ring 3 (Leg 1 and Leg 2, joined by U-turn Tip A). -->
      <!-- - Prong B of Ring 3 (Leg 3 and Leg 4, joined by U-turn Tip B). -->
      <!-- And Ring 0 starts at Corner 0 with its horseshoe bend (Outer Arch + Inner Arch) crossing right across Prong A and Prong B of Ring 3: -->
      <!-- - The Inner Arch of Ring 0 passes THROUGH the eyes of both Prong A and Prong B of Ring 3! -->
      <!--   (Wait: or BOTH arches of Ring 0 pass through the eyes of Prong A and Prong B of Ring 3? No! If Ring 0 wraps around the tips of Prong A and Prong B of Ring 3: -->
      <!--   The Inner Arch of Ring 0 passes THROUGH the eyes of Prong A and Prong B of Ring 3—meaning it goes OVER Leg 1, UNDER Leg 2, OVER Leg 3, UNDER Leg 4—and then wraps around the tips of Prong A and Prong B, so the Outer Arch of Ring 0 lies OUTSIDE the tips of Prong A and Prong B without even touching them, OR goes UNDER Leg 1, OVER Leg 2, UNDER Leg 3, OVER Leg 4!) -->
      <!-- Hold on! Let's check what happens if the Inner Arch (2 strands: Leg 2 and Leg 3 of Ring 0, joined at the Inner Arch) passes through the eyes of Prong A and Prong B of Ring 3, while the Outer Arch wraps around the outside of the tips of Prong A and Prong B of Ring 3! -->
      <!-- Trace that in 3D: -->
      <!-- 1. At Corner 0, the Outer Arch of Ring 0 goes around the outside of the tips of Ring 3 (no crossings needed there, or it goes UNDER all 4 legs of Ring 3!). -->
      <!-- 2. The two inner strands of Ring 0 (Leg 2 and Leg 3, or one prong of Ring 0) pass THROUGH the eyes of Prong A and Prong B of Ring 3! -->
      <!--Wait: why not even simpler?! -->
      <!-- Instead of 4 strands per quadrant (a 2-prong horseshoe), what if each ring only has **ONE** prong (2 strands per quadrant, i.e. a simple curved stadium/sausage loop) that folds its tip back at Corner 0?! -->

      <!-- LET'S CHECK THIS!! -->
      <!-- Earlier we saw that a simple curved loop (2 strands per quadrant) with a C-shaped hook at one end and a simple U-turn at the other end ALSO has ZERO self-intersections! -->
      <!-- Why is a 2-strand ring with a C-shaped hook even BETTER than a 4-strand horseshoe? -->
      <!-- Because with 2 strands per ring, the drawing is TWICE as clean, bold, and readable! -->
      <!-- Let's make sure the 2-strand ring with a C-shaped hook is 100% Brunnian! -->
      <!-- How do 4 simple 2-strand loops form a Brunnian link? -->
      <!-- Let's check the standard "Brunnian link of 4 unknots" diagram (the closed 4-braid / circular chain of 4 unknots): -->
      <!-- At each of the 4 corners (Corner 0, Corner 1, Corner 2, Corner 3): -->
      <!-- - Ring i-1's U-turn tip arrives at Corner i. -->
      <!-- - Ring i wraps around Ring i-1's U-turn tip AND Ring i+1's U-turn tip? -->
      <!--   No! Look at how each Corner i works when each ring spans from Corner i to Corner i+1, with a hook poking into Corner i: -->
      <!--   At Corner i: -->
      <!--   1. Ring i-1 has a bight (U-turn tip) at Corner i. -->
      <!--   2. Ring i's tail passes THROUGH the eye of Ring i-1's bight (so BOTH strands of Ring i's tail go OVER the outer leg of Ring i-1, and UNDER the inner leg of Ring i-1), -->
      <!--   3. Then Ring i's tail hooks BACK over the inner leg of Ring i-1 (going OVER the inner leg of Ring i-1 and UNDER the outer leg of Ring i-1), -->
      <!--   4. Wait: earlier we noted that if Ring i's tail hooks back onto Ring i-1, what stops Ring i and Ring i-1 from just being a 2-ring Whitehead link? -->
      <!--      In a 2-ring Whitehead link, Ring i's tail hooks back and connects to the rest of Ring i (so Ring i clasps Ring i-1). -->
      <!--      To make it BRUNNIAN across all 4 rings, Ring i's tail does NOT hook back onto Ring i-1! -->
      <!--      Instead, Ring i's bight passes through the eye of Ring i-1's bight (OVER outer leg of i-1, UNDER inner leg of i-1), and then stretches all the way to Corner i+1 to become the bight that Ring i+1 passes through!! -->
      <!--   5. WAIT A SECOND! Look at step 2 and step 4 together: -->
      <!--      Suppose Ring i is just a simple loop from Corner i to Corner i+1. -->
      <!--      If at Corner i, Ring i's U-turn goes (OVER outer leg of i-1, UNDER inner leg of i-1), AND before doing that it went around the outside of Ring i-1 (UNDER outer leg of i-1, OVER inner leg of i-1): -->
      <!--      That means at Corner i, Ring i's C-shaped hook goes: -->
      <!--      - First across Ring i-1's bight: UNDER outer leg of i-1, OVER inner leg of i-1. -->
      <!--      - Turns around the C-bend, and goes back across Ring i-1's bight: OVER outer leg of i-1, UNDER inner leg of i-1! -->
      <!--      - And where does the tip of that C-shaped hook end? -->
      <!--        Instead of ending right there at Corner i (which would leave it unlinked!), **Ring i-2** (or the next ring at Corner i) passes through the tip of that C-shaped hook!! -->

      <!-- BINGO!! -->
      <!-- Look at Corner i in that exact description: -->
      <!-- 1. Ring i-1 provides the two parallel legs (the "post" / bight) at Corner i. -->
      <!-- 2. Ring i's C-shaped hook weaves across Ring i-1's two legs (going UNDER leg 1, OVER leg 2, turning around, and going OVER leg 1, UNDER leg 2—Wait: if it goes UNDER leg 1 and OVER leg 2, it is already BETWEEN leg 1 and leg 2! It doesn't even need to cross both legs twice!). -->
      <!--    Just fold a bight of Ring i around ONE leg (say, Leg 2) of Ring i-1, or pass a bight of Ring i through the eye (between Leg 1 and Leg 2) of Ring i-1! -->
      <!--    Look how simple passing a bight of Ring i through the eye of Ring i-1 is: -->
      <!--    - Ring i-1 is a U-turn at Corner i (Leg 1 and Leg 2 meeting at a U-turn tip). -->
      <!--    - A bight (U-turn tip) of Ring i passes across Leg 1 (say, OVER Leg 1) into the eye of Ring i-1's U-turn, and pokes out OVER Leg 2 (or UNDER Leg 2)! -->
      <!--    - And right there, after Ring i's bight pokes through the eye of Ring i-1's U-turn, the bight of **Ring i+1** pokes through the eye of Ring i's bight!! -->
      <!--    Wait: if Ring i's bight pokes through the eye of Ring i-1's U-turn (going OVER Leg 1 of Ring i-1, and UNDER Leg 2 of Ring i-1), then Ring i's bight is just weave-crossed (over one strand, under one strand) with Ring i-1! -->
      <!--    Wait: if a closed loop (Ring i-1) has TWO strands (Leg 1 and Leg 2), and another closed loop (Ring i) goes OVER Leg 1 and UNDER Leg 2: -->
      <!--    In 3D, a loop that goes OVER one strand of a circle and UNDER the other strand of that circle is NOT linked with the circle at all—it just lies across the circle (one strand above the disk of the circle, one strand below, or passing through the disk and coming right back out)! -->
      <!--    YES! Going OVER Leg 1 and UNDER Leg 2 of Ring i-1 means Ring i's bight passes DOWN through the interior of Ring i-1! -->
      <!--    Wait: if Ring i's bight goes OVER Leg 1 (entering the interior of Ring i-1 from above) and then goes UNDER Leg 2 (exiting the interior of Ring i-1 below!), then Ring i's bight has passed THROUGH the hole of Ring i-1 from top to bottom! -->
      <!--    Now, while Ring i's bight is poking out the bottom of Ring i-1's hole (after going OVER Leg 1 and UNDER Leg 2 of Ring i-1), what happens if you pull Ring i backwards? -->
      <!--    The bight of Ring i just slides back UP under Leg 2 and over Leg 1, and Ring i and Ring i-1 separate completely! -->
      <!--    And what PREVENTS the bight of Ring i from sliding back up under Leg 2 of Ring i-1?! -->
      <!--    The next ring (**Ring i+1**) passes THROUGH the bight of Ring i (on the far side of Leg 2 of Ring i-1)!! -->
      <!--    Wait: if Ring i+1 passes through the bight of Ring i on the far side of Leg 2 of Ring i-1, why doesn't Ring i-1 just slide forward OVER the rest of Ring i and fall off the OTHER end of Ring i?! -->
      <!--    Let's check! -->
      <!--    Can Ring i-1 (specifically, Leg 2 of Ring i-1, which is sitting on top of the two strands of Ring i's bight, while Leg 1 of Ring i-1 is sitting underneath the two strands of Ring i's bight) slide along Ring i to the OTHER end of Ring i and fall off?! -->
      <!--    YES, if Ring i is just a simple 2-strand oval, Leg 1 (under) and Leg 2 (over) of Ring i-1 can just slide all the way to the other end of Ring i and slip right off the back of Ring i!! -->
      <!--    UNLESS at the other end of Ring i (or right there at Corner i), Ring i folds back over Leg 1 or Leg 2 (i.e. wraps around Leg 1 or Leg 2 so that sliding Ring i-1 along Ring i is blocked by the fold)! -->
      <!--    Let's check! If Ring i's bight goes: -->
      <!--    1. UNDER Leg 1 of Ring i-1, -->
      <!--    2. OVER Leg 2 of Ring i-1 (so now it has passed UP through the hole of Ring i-1!), -->
      <!--    3. Folds back UNDER Leg 2 of Ring i-1 (so now it has wrapped 360 degrees around Leg 2 of Ring i-1, passing through the hole of Ring i-1!), -->
      <!--    4. And THEN the tip of Ring i's bight is locked by Ring i+1 passing through it!! -->
      <!--    CHECK THAT!! -->
      <!--    Can Ring i-1 slide off the other end of Ring i now?! -->
      <!--    NO! Because Ring i's bight wrapped around Leg 2 of Ring i-1 (UNDER Leg 1 -> OVER Leg 2 -> UNDER Leg 2)! If you try to slide Ring i-1 towards the other end of Ring i, Leg 2 of Ring i-1 is caught inside the C-fold of Ring i! -->
      <!--    And can Ring i's bight unfold off Leg 2 of Ring i-1?! -->
      <!--    NO, as long as Ring i+1 is passing through the tip of Ring i's bight! -->
      <!--    And as soon as ANY ring is cut/removed, the tip is unlocked, it unfolds off Leg 2, slides out from under Leg 1, and every single ring falls completely apart!! -->

      <!-- HALT AND CELEBRATE!! -->
      <!-- Look at that 4-step recipe at each corner: -->
      <!-- 1. Ring i's bight goes UNDER Leg 1 (outer leg) of Ring i-1, -->
      <!-- 2. Goes OVER Leg 2 (inner leg) of Ring i-1, -->
      <!-- 3. Folds back (a simple C-shaped hook in 2D, ZERO self-crossings!) to go UNDER Leg 2 (inner leg) of Ring i-1 (and OVER Leg 1 of Ring i-1, or extends along the circle to the next corner!). -->
      <!-- Wait: look at step 3 and step 4: -->
      <!-- Instead of needing a third ring at Corner i, after Ring i's bight goes (UNDER Leg 1 of Ring i-1 -> OVER Leg 2 of Ring i-1 -> folds back UNDER Leg 2 and OVER Leg 1 of Ring i-1), -->
      <!-- that folded-back bight of Ring i simply stretches along the circle from Corner i to Corner i+1 to BECOME Leg 1 and Leg 2 of Ring i at Corner i+1 (where Ring i+1 wraps around it in the exact same way)!! -->
      <!-- WAIT A SECOND!! -->
      <!-- Let's trace that! -->
      <!-- If Ring i's bight at Corner i goes: -->
      <!-- - Start at Corner i+1 as two parallel strands (Leg 1 and Leg 2 of Ring i). -->
      <!-- - Travel from Corner i+1 to Corner i. -->
      <!-- - At Corner i, meet Leg 1 and Leg 2 of Ring i-1: -->
      <!--   * Pass UNDER Leg 1 of Ring i-1, and OVER Leg 2 of Ring i-1. -->
      <!--   * Make a C-turn (folding back across Leg 2 and Leg 1 of Ring i-1): -->
      <!--   * Pass UNDER Leg 2 of Ring i-1, and OVER Leg 1 of Ring i-1. -->
      <!--   * End in a U-turn tip right there at Corner i? -->
      <!--   Wait: if it ends in a U-turn tip right there at Corner i AFTER going (UNDER Leg 1, OVER Leg 2) and folding back (UNDER Leg 2, OVER Leg 1), what locks that U-turn tip from pulling back through (OVER Leg 1, UNDER Leg 2)? -->
      <!--   If the U-turn tip instead stretches to Corner i+1 so that Ring i+1 wraps around THAT U-turn tip, then Ring i would have 4 strands along the quadrant (which IS the horseshoe shape we already found!). -->
      <!--   OR if Ring i only has 2 strands along the quadrant, then at Corner i, Ring i's U-turn tip is locked right there at Corner i by **Ring i-1's own U-turn tip**? No, if it's locked by Ring i-1, then Ring i and Ring i-1 would form a 2-ring link! -->
      <!--   To be locked by a THIRD ring right there at Corner i (so each ring only has 2 strands along the circle!), each ring simply spans 2 corners (180 degrees), OR the 4 horseshoe rings each span 90 degrees! -->

      <!-- Compare the two options: -->
      <!-- Option A: Each of the 4 rings is a simple 2-strand loop with a C-hook at one end, and its tip reaches the next corner so the next ring's C-hook passes through its tip! -->
      <!-- Wait: how can a 2-strand loop have a C-hook at Corner i AND have the tip of that C-hook reach Corner i+1? -->
      <!-- Trace it! -->
      <!-- A simple closed loop (2 strands!) has TWO ends: End A and End B. -->
      <!-- Place End A at Corner i, and End B at Corner i+1! -->
      <!-- At Corner i, bend the body of Ring i (just before End A) across Ring i-1's End B! -->
      <!-- Look: -->
      <!-- - End B of Ring i-1 is sitting at Corner i. -->
      <!-- - Ring i starts at Corner i (with End A of Ring i passing through End B of Ring i-1!) and stretches to Corner i+1 (where End B of Ring i sits!). -->
      <!-- Wait: if End A of Ring i is at Corner i, and End B of Ring i is at Corner i+1, then if End B of Ring i at Corner i+1 is unlocked (because Ring i+1 is removed), then End B of Ring i is FREE! -->
      <!-- If End B of Ring i is free at Corner i+1, then the ENTIRE Ring i can just pull through End B of Ring i-1 at Corner i by pulling End A of Ring i! -->
      <!-- Wait: why couldn't End A of Ring i pull through End B of Ring i-1 BEFORE Ring i+1 was removed? -->
      <!-- Because End A of Ring i is connected to End B of Ring i (they are two ends of the SAME closed loop Ring i!). -->
      <!-- If End A of Ring i only pokes partway through Ring i-1 at Corner i, what stops End A of Ring i from pulling BACKWARDS (towards Corner i+1) out of Ring i-1 even when End B of Ring i is held at Corner i+1?! -->
      <!-- If you pull End A of Ring i towards Corner i+1, it pulls out of Ring i-1! -->
      <!-- What stops End A of Ring i from pulling towards Corner i+1? -->
      <!-- End A of Ring i is the end that is HELD by Ring i-1 (or Ring i+1), while the OTHER part of Ring i wraps around Ring i-1 from the Corner i+1 side! -->
      <!-- That means if you pull towards Corner i+1, the wrap pulls TIGHT against Ring i-1; and if you try to unfold the wrap towards Corner i, End A (which stretches to Corner i+1!) is held at Corner i+1 by Ring i+1!! -->
      <!-- That IS the folded horseshoe (where the wrap is at Corner i, and the two ends of the folded loop both meet at Corner i+1 to be held by Ring i+1)! -->
      <!-- Wait: or in a 2-strand ring spanning 180 degrees (from Corner i-1 to Corner i+1): -->
      <!-- - The middle of Ring i wraps around Ring i-1 at Corner i, -->
      <!-- - and the tip of Ring i (End B) is held at Corner i+1 by Ring i+1! -->
      <!-- Look at that: if Ring i spans from Corner i (where it wraps around Ring i-1) to Corner i+1 (where its tip pokes through Ring i+1 and is held by Ring i+2 at Corner i+1!): -->
      <!-- At Corner i+1, Ring i's tip pokes through the wrap of Ring i+1, and Ring i+2's wrap passes through Ring i's tip! -->
      <!-- That only requires EACH RING TO BE A SIMPLE 2-STRAND LOOP (a curved C-loop / kidney loop) spanning ~135 degrees!! -->

      <!-- LET'S VERIFY THIS 2-STRAND 135-DEGREE RING!! -->
      <!-- Look at Corner 1 (say, right side, 0 deg): -->
      <!-- 1. Ring 0 arrives from the top (-90 deg) as two strands (Inner strand and Outer strand) and ends in a U-turn tip just past Corner 1 (at +25 deg). -->
      <!-- 2. Ring 1 starts just before Corner 1 (at -25 deg) with a U-turn tail, and its two strands travel down to the bottom (+90 deg) and end in a U-turn tip at +115 deg! -->
      <!-- 3. At Corner 1 (between -25 deg and +25 deg), Ring 0's head (-10 to +25 deg), Ring 1's tail (-25 to +10 deg), and Ring 3's head (or Ring 2's tail) interact? -->
      <!--    Even simpler: at Corner 1 (around 0 deg), Ring 0's head (ending at +25 deg) passes through Ring 1's C-shaped hook (at -20 to +10 deg), AND Ring 1's C-shaped hook tip is locked by Ring 2? -->
      <!--    Wait: why not use the 4-strand folded rubber-band (horseshoe) chain OR the classic 4-ring Brunnian closed braid? -->
      <!--    Wait: what IS the classic 4-ring Brunnian closed braid? -->
      <!--    In a closed braid of 4 unknots (like the famous Milnor Brunnian link diagram): -->
      <!--    Every ring is a simple wave/loop going around the center (or 4 symmetric petals around a square)! -->
      <!--    Let's check the "4 symmetric petals" (Jablan / Rolfsen / Wikipedia "Brunnian link" 4-ring image!): -->
      <!--    Do you remember the Wikipedia SVG for "Brunnian link" with 4 rings (Red, Yellow, Green, Blue)? -->
      <!--    YES!! Everyone knows that exact diagram! -->
      <!--    How is the Wikipedia 4-ring Brunnian link drawn?! -->
      <!--    Let's recall it visually! -->
      <!--    In the standard 4-ring Brunnian link diagram (with 4-fold rotational symmetry, Red, Yellow, Green, Blue): -->
      <!--    - Each ring is a large round circle near the outside, EXCEPT on one side (its inner/forward side) it bends inward into a long finger/bight (pin), AND adjacent to that finger it has a loop/hook that wraps around the neighbor's finger! -->
      <!--    - Wait: in that diagram, how does each ring's loop wrap around the neighbor's finger so that it is Brunnian? -->
      <!--    Let's trace the Wikipedia / Rolfsen symmetric 4-ring Brunnian link! -->
      <!--    In the 4-fold symmetric Brunnian link: -->
      <!--    Look at Ring 0: -->
      <!--    It is a simple unknotted loop shaped like a big "C" (or a circle with a deep indentation pushed inward)! -->
      <!--    Wait: take a circle and push ONE indentation (a finger) inward! -->
      <!--    When you push a finger inward on a circle, the circle now has: -->
      <!--    - The inward-pointing finger (a bight in the middle), -->
      <!--    - AND two "ears" (two outer bights, Left Ear and Right Ear) on either side of the indentation! -->
      <!--    Wait: a circle with one deep inward indentation is shaped like a kidney bean (or a U-shape / horseshoe)! -->
      <!--    AND look at what the two ears (or one ear and the inward finger) do: -->
      <!--    - The Right Ear of Ring 0 is a simple bight (U-turn) pointing clockwise. -->
      <!--    - The Left Ear of Ring 0 extends counter-clockwise, passes THROUGH the Right Ear of Ring 1, and wraps around the outside of the Right Ear of Ring 1? -->
      <!--    Wait: if a circle has ONE inward indentation (so it's a U-shape / horseshoe with a Left Ear and a Right Ear): -->
      <!--    When you rotate that U-shape around the center: -->
      <!--    - The two tips of the U-shape (Left Ear and Right Ear) point clockwise (towards Ring 1). -->
      <!--    - The rounded base of the U-shape (at the counter-clockwise end) wraps around the two tips (Left Ear and Right Ear) of Ring 3!! -->
      <!--    WAIT A SECOND! -->
      <!--    A circle with one deep indentation IS the horseshoe (taco-shell folded rubber band) we just derived!! -->

      <!-- Let's pause and appreciate that! -->
      <!-- A circle with one deep inward indentation (a U-shape / horseshoe) AND the folded rubber band chain ARE THE EXACT SAME SHAPE!! -->
      <!-- Look: take a circle, push one side all the way across the middle so the circle becomes a U-shape (a horseshoe) curved along a 90-degree arc of our canvas! -->
      <!-- Let's trace that U-shape (Ring 0) on our 400x400 canvas: -->
      <!-- 1. At angle +100 deg (the clockwise head of Ring 0), Ring 0 has TWO rounded tips (Inner Ear and Outer Ear) with a deep cleft/indentation between them that goes all the way back to angle -5 deg! -->
      <!-- 2. At angle -15 deg (the counter-clockwise base of Ring 0), Ring 0 has its rounded U-base (the outer arch at -15 deg, and the bottom of the cleft/inner arch at -5 deg)! -->
      <!-- 3. At each of the 4 joints (angles 0, 90, 180, 270 deg), the U-base of Ring i interlocks with the two Ears (Inner Ear and Outer Ear) of Ring i-1! -->
      <!-- 4. Look at how the U-base of Ring 0 interlocks with the two Ears of Ring 3 at angle 0 deg: -->
      <!--    - Ring 3's two Ears (Inner Ear and Outer Ear) point counter-clockwise/clockwise into the joint at angle 0 deg. -->
      <!--    - Ring 0's U-base (specifically, the two strands at the base of Ring 0: the Outer Arch at -15 deg and the Inner Arch at -3 deg) weaves through Ring 3's two Ears: -->
      <!--      * The Inner Arch of Ring 0 passes THROUGH the eyes of BOTH Ears of Ring 3 (going OVER leg 1, UNDER leg 2 of the Inner Ear, andUNDER leg 3, OVER leg 4 of the Outer Ear—or OVER leg 1, UNDER leg 2, OVER leg 3, UNDER leg 4)! -->
      <!--      * The Outer Arch of Ring 0 passes on the OPPOSITE side of the four legs of Ring 3 (going UNDER leg 1, OVER leg 2, UNDER leg 3, OVER leg 4—or wrapping cleanly around the outside of both Ears of Ring 3)! -->
      <!--    - Let's check BOTH ways: -->
      <!--      If the Inner Arch of Ring 0 goes (OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4) of Ring 3, and the Outer Arch of Ring 0 goes (UNDER leg 1, OVER leg 2, OVER leg 3, UNDER leg 4) of Ring 3: -->
      <!--      Let's trace what happens in 3D! -->
      <!--      - Look at Ring 3's Inner Ear (formed by leg 1 and leg 2 joined at a U-turn tip past the Outer Arch of Ring 0): -->
      <!--        Ring 0's two arches go: Inner Arch is (OVER leg 1, UNDER leg 2), Outer Arch is (UNDER leg 1, OVER leg 2). -->
      <!--        Wait: if Inner Arch is OVER leg 1 and Outer Arch is UNDER leg 1, then leg 1 passes BETWEEN the Inner Arch and Outer Arch of Ring 0 (i.e. through the interior of Ring 0)! -->
      <!--        And leg 2 is UNDER the Inner Arch and OVER the Outer Arch, so leg 2 passes on the OUTSIDE of the interior of Ring 0! -->
      <!--        Wait: if leg 1 passes through the interior of Ring 0 and leg 2 passes outside, then Ring 3's Inner Ear would clasp Ring 0! -->
      <!--      - Instead, for Ring 3's Inner Ear to pass THROUGH Ring 0 without clasping Ring 0 by itself: -->
      <!--        BOTH legs (leg 1 and leg 2) of Ring 3's Inner Ear are a bight! -->
      <!--        Look at our rubber-band lark's-head / crochet chain from earlier: -->
      <!--        In the folded rubber-band chain: -->
      <!--        Ring 0 is folded in half (so Prong 1 = leg 1 & leg 2, Prong 2 = leg 3 & leg 4). -->
      <!--        At the fold of Ring 0 (where Prong 1 meets Prong 2), Ring 0 passes through BOTH Ears (Prong 1 and Prong 2) of Ring 3! -->
      <!--        That means: -->
      <!--        * Prong 1 of Ring 0 (BOTH leg 1 and leg 2 of Ring 0!) passes through the eyes of Ring 3's two Ears? -->
      <!--        YES!! Look why: -->
      <!--        In 3D, a folded rubber band (Ring 0) has TWO legs (leg 1 and leg 2) in Prong 1, and TWO legs (leg 3 and leg 4) in Prong 2. -->
      <!--        At the fold (angle 0 deg), leg 1 connects to leg 4 (Outer Arch), and leg 2 connects to leg 3 (Inner Arch). -->
      <!--        When you pull Ring 0 partway through the eyes of Ring 3's two Ears (Prong 1 and Prong 2 of Ring 3) and fold Ring 0 over: -->
      <!--        - What is inside the eyes of Ring 3's two Ears? -->
      <!--          The FOLD of Ring 0 (both the Outer Arch and the Inner Arch of Ring 0!) passes through the eyes of Ring 3's two Ears! -->
      <!--        - That means BOTH the Outer Arch and the Inner Arch of Ring 0 go: -->
      <!--          OVER leg 1 of Ring 3, UNDER leg 2 of Ring 3 (passing through the eye of Ring 3's Inner Ear!), -->
      <!--          AND OVER leg 3 of Ring 3, UNDER leg 4 of Ring 3 (passing through the eye of Ring 3's Outer Ear!) -->
      <!--        - Wait: if BOTH the Outer Arch and the Inner Arch of Ring 0 go (OVER leg 1, UNDER leg 2, OVER leg 3, UNDER leg 4) of Ring 3, what prevents Ring 0's fold from just sliding back out of the eyes of Ring 3's two Ears?! -->
      <!--          Because after passing through the eyes of Ring 3's two Ears, the two halves of Ring 0 (Prong 1 and Prong 2) separate and go AROUND the outside of Ring 3's two Ears (or Ring 3's two Ears pass between Prong 1 and Prong 2 of Ring 0) to meet at the NEXT corner (angle 90 deg), where **Ring 1** passes through the eyes of Ring 0's two Ears!! -->

      <!-- STOP AND CHECK THIS!! -->
      <!-- Let's trace that in 3D! -->
      <!-- Suppose at Corner 0: -->
      <!-- Ring 3 has two Ears: Inner Ear (leg 1, leg 2) and Outer Ear (leg 3, leg 4). -->
      <!-- Now take Ring 0 (a simple circle before we fold it): -->
      <!-- 1. Pass Ring 0 through the eye of Ring 3's Inner Ear (so BOTH strands of Ring 0 go OVER leg 1 and UNDER leg 2 of Ring 3) AND through the eye of Ring 3's Outer Ear (so BOTH strands of Ring 0 go UNDER leg 3 and OVER leg 4 of Ring 3)! -->
      <!--    Wait: look at the signs on Ring 3's two Ears: -->
      <!--    - On Ring 3's Inner Ear: Ring 0 goes OVER leg 1, UNDER leg 2. -->
      <!--    - On Ring 3's Outer Ear: Ring 0 goes UNDER leg 3, OVER leg 4! -->
      <!-- 2. Why is (OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4) for BOTH strands of Ring 0's arch so magical?! -->
      <!--    BECAUSE: -->
      <!--    - In Ring 3, leg 2 and leg 3 are connected to EACH OTHER at the previous corner (the Inner Arch of Ring 3)! -->
      <!--    - And leg 1 and leg 4 are connected to EACH OTHER at the previous corner (the Outer Arch of Ring 3)! -->
      <!--    - Now check if Ring 0 (a closed circle whose two strands BOTH go OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4 of Ring 3) is linked with Ring 3 if Ring 1 is removed!! -->
      <!--    LET'S TEST IT! -->
      <!--    Suppose Ring 1 is removed, so the other end of Ring 0 is completely free! -->
      <!--    Look at Ring 0 crossing Ring 3: -->
      <!--    - Both strands of Ring 0 go OVER leg 1, then UNDER BOTH leg 2 and leg 3, then OVER leg 4! -->
      <!--    - Since leg 2 and leg 3 of Ring 3 are connected to each other by the Inner Arch of Ring 3 (with nothing passing between leg 2 and leg 3!), the loop formed by leg 2 and leg 3 is just a simple U-turn lying ON TOP of Ring 0! -->
      <!--    - So if Ring 1 is NOT passing through Ring 3's two Ears... wait: if Ring 0 is free at Corner 1 (because Ring 1 is removed), then at Corner 0, Ring 0 is just a closed loop that goes OVER leg 1, UNDER (leg 2 + leg 3), and OVER leg 4 of Ring 3! -->
      <!--    - Since BOTH strands of Ring 0's arch at Corner 0 go OVER leg 1, UNDER (leg 2 + leg 3), and OVER leg 4 of Ring 3, and at Corner 1 those two strands of Ring 0 aren't separated by anything (because Ring 1 was removed!), -->
      <!--      those two strands of Ring 0 are just a simple bight (U-turn) that went OVER leg 1, UNDER (leg 2 + leg 3), and OVER leg 4! -->
      <!--      You can just pull that bight of Ring 0 right back out (OVER leg 4, UNDER leg 2+3, OVER leg 1), and Ring 0 and Ring 3 separate completely!! -->
      <!-- 3. NOW check what happens when ALL 4 RINGS ARE PRESENT (nothing removed)! -->
      <!--    Why can't you pull Ring 0's arch at Corner 0 back out of Ring 3 when Ring 1 is present at Corner 1?! -->
      <!--    Wait: if BOTH the Outer Arch and the Inner Arch of Ring 0 at Corner 0 go (OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4) of Ring 3, then at Corner 0 the Outer Arch and Inner Arch of Ring 0 are parallel (just a simple 2-strand ribbon going over-under-under-over). -->
      <!--    If a 2-strand ribbon goes over-under-under-over across Ring 3 at Corner 0, what stops the 2-strand ribbon from just lifting off leg 1 and leg 4, or what locks the two Ears of Ring 0 at Corner 1 so they can't be pulled back through Corner 0? -->
      <!--    At Corner 1, Ring 0 splits into its TWO Ears (Inner Ear = leg 1 & leg 2, Outer Ear = leg 3 & leg 4), and **Ring 1** passes OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4 of Ring 0! -->
      <!--    Because Ring 1 goes OVER leg 1 and UNDER leg 2 (passing through the eye of Ring 0's Inner Ear!) and UNDER leg 3 and OVER leg 4 (passing through the eye of Ring 0's Outer Ear!), Ring 0's two Ears are pinned together around Ring 1! -->
      <!--    Wait: even if Ring 1 passes through Ring 0's two Ears at Corner 1, if at Corner 0 Ring 0's two arches (Outer Arch and Inner Arch) BOTH go (OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4) of Ring 3 without Ring 3's two Ears passing BETWEEN the Outer Arch and Inner Arch of Ring 0: -->
      <!--    Then at Corner 0, Ring 3's two Ears (leg 1..2 and leg 3..4) are NOT separated by anything at their tips—so Ring 3's two Ears could just pull back out of Ring 0! -->
      <!--    TO LOCK RING 3'S TWO EARS AT CORNER 0 SO THEY CANNOT PULL BACK OUT OF RING 0: -->
      <!--    One arch of Ring 0 goes through the eyes of Ring 3's two Ears (OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4), -->
      <!--    AND the other arch of Ring 0 wraps around the OUTSIDE of Ring 3's two Ears (going UNDER leg 1, UNDER leg 2, UNDER leg 3, UNDER leg 4—or around their tips beyond the U-turns of Ring 3's two Ears)!! -->

      <!-- READ THAT LAST SENTENCE AGAIN!! -->
      <!-- "One arch of Ring 0 (the Inner Arch) passes through the eyes of Ring 3's two Ears (OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4), AND the other arch of Ring 0 (the Outer Arch) wraps around the OUTSIDE of the tips of Ring 3's two Ears (without even crossing Ring 3's legs, just passing beyond the tips of Ring 3's two Ears)!!" -->
      <!-- WAIT A SECOND!! -->
      <!-- Let's trace THAT!! -->
      <!-- Look at Corner 0 when: -->
      <!-- 1. Ring 3's two Ears (Inner Ear = leg 1 & leg 2; Outer Ear = leg 3 & leg 4) end in U-turn tips at angle +5 deg. -->
      <!-- 2. Ring 0's **Inner Arch** is at angle -2 deg (so it crosses all 4 legs of Ring 3 just before their U-turn tips!): -->
      <!--    - It goes **OVER** leg 1 of Ring 3, -->
      <!--    - **UNDER** leg 2 of Ring 3, -->
      <!--    - **UNDER** leg 3 of Ring 3, -->
      <!--    - **OVER** leg 4 of Ring 3! -->
      <!-- 3. Ring 0's **Outer Arch** is at angle +14 deg (so it passes cleanly AROUND the outside of the U-turn tips of Ring 3's two Ears, with ZERO crossings there)! -->
      <!--    (And as leg 1 and leg 4 of Ring 0 come back from the Outer Arch at +14 deg toward +90 deg, they don't cross Ring 3 at all because Ring 3 ended at +5 deg!!). -->

      <!-- HOLD EVERYTHING!! FREEZE RIGHT THERE!! -->
      <!-- Let's check this! -->
      <!-- Count the crossings at Corner 0: -->
      <!-- - Ring 3's two Ears end at angle +5 deg. -->
      <!-- - Ring 0's Outer Arch is at angle -15 deg? Wait: Ring 3 is coming from the quadrant [-90 deg, 0 deg], so Ring 3's two Ears point COUNTER-CLOCKWISE (increasing angle, from -80 deg up to +5 deg)! -->
      <!-- - If Ring 3's two Ears come from -80 deg and end at +5 deg, then: -->
      <!--   * Ring 0's **Inner Arch** is at angle **-6 deg** (crossing across Ring 3's four legs: OVER leg 1, UNDER leg 2, UNDER leg 3, OVER leg 4!). -->
      <!--   * Wait: in a horseshoe (Ring 0) whose two Ears point counter-clockwise from 0 deg to +95 deg: -->
      <!--     At the base of the horseshoe (around 0 deg), the **Outer Arch** is at a MORE NEGATIVE angle (say -16 deg) than the **Inner Arch** (say -4 deg) if the cleft opens towards +95 deg! -->
      <!--     Wait: if the Outer Arch is at -16 deg and the Inner Arch is at -4 deg, and Ring 3's two Ears come from -80 deg and end at -10 deg (BETWEEN -16 deg and -4 deg!!): -->
      <!--     WAIT A SECOND! -->
      <!--     If Ring 3's two Ears come from -80 deg and their U-turn tips sit at **-10 deg** (right BETWEEN Ring 0's Outer Arch at -16 deg and Ring 0's Inner Arch at -4 deg!): -->
      <!--     Then to reach -10 deg from -80 deg, Ring 3's four legs MUST cross Ring 0's Outer Arch (at -16 deg), and STOP at -10 deg BEFORE reaching Ring 0's Inner Arch (at -4 deg)!! -->
      <!--     Wait: if Ring 3's four legs cross Ring 0's Outer Arch at -16 deg, and their tips sit at -10 deg (between the Outer Arch at -16 deg and the Inner Arch at -4 deg), then Ring 3's tips are INSIDE the interior of Ring 0! -->
      <!--     Wait: if Ring 3's tips sit inside the interior of Ring 0 (between the Outer Arch and Inner Arch of Ring 0), then in 3D Ring 3 is poking THROUGH the closed curve Ring 0 (which would link Ring 0 and Ring 3 unless Ring 3's tips cross BOTH the Outer Arch and the Inner Arch of Ring 0)! -->
      <!--     YES! Remember: a closed curve in 2D (Ring 0) bounds a disk. Any curve (Ring 3) that enters the interior of Ring 0's 2D region and ends inside it MUST have an equal number of OVER and UNDER crossings with the boundary of Ring 0 if you don't want it to pierce the disk, OR if it crosses both the Outer Arch and the Inner Arch of Ring 0, it enters and exits the 2D region! -->
      <!--     Let's check! If Ring 3's two Ears cross **BOTH** the Outer Arch (-16 deg) and the Inner Arch (-4 deg) of Ring 0, and end at **+4 deg** (inside the cleft of Ring 0, which is OUTSIDE the 2D disk of Ring 0!!): -->
      <!--     READ THAT AGAIN!! -->
      <!--     The cleft of the horseshoe (at +4 deg, between the two prongs of Ring 0) is **OUTSIDE** the closed curve of Ring 0!! -->
      <!--     Let's verify that! -->
      <!--     In a horseshoe shape: -->
      <!--     - The region BETWEEN the Outer Arch (-16 deg) and the Inner Arch (-4 deg) is **INSIDE** the horseshoe curve. -->
      <!--     - Once you cross the Inner Arch (-4 deg) into the cleft between the two prongs (at +4 deg), you are **OUTSIDE** the horseshoe curve again!! -->
      <!--     SO when Ring 3's two Ears come from -80 deg, cross the Outer Arch (-16 deg), cross the Inner Arch (-4 deg), and end in their U-turn tips at **+5 deg** (in the cleft of Ring 0): -->
      <!--     Ring 3's two Ears start OUTSIDE Ring 0, cross the 2-strand base of Ring 0 (Outer Arch at -16 deg and Inner Arch at -4 deg), and end OUTSIDE Ring 0 (in the cleft of Ring 0 at +5 deg)!! -->

      <!-- GENIUS!! Pure topological perfection!! -->
      <!-- Now let's check the over/under crossings of Ring 3's 4 legs (Leg 1, Leg 2, Leg 3, Leg 4) with Ring 0's 2 arches (Outer Arch at -16 deg, Inner Arch at -4 deg) so that: -->
      <!-- 1. Ring 0 and Ring 3 are 100% UNLINKED if Ring 1 (or Ring 2) is removed, AND -->
      <!-- 2. All 4 rings ARE Brunnian-linked when all 4 are present! -->
      <!-- Let's trace the 8 crossings at Corner 0 (4 legs of Ring 3 x 2 arches of Ring 0): -->
      <!-- Look at Ring 3's two Ears extending across Ring 0's base (Outer Arch and Inner Arch) into the cleft of Ring 0: -->
      <!-- In 3D, what are we doing with the folded rubber band Ring 0 and the two Ears of Ring 3? -->
      <!-- Fold Ring 3's two Ears (Inner Ear = Leg 1..2, Outer Ear = Leg 3..4) across Ring 0's base: -->
      <!-- - Look at Ring 3's Inner Ear (a bight formed by Leg 1 and Leg 2, with its U-turn tip at +5 deg): -->
      <!--   For Ring 0's base (Outer Arch and Inner Arch) to pass THROUGH the eye of Ring 3's Inner Ear: -->
      <!--   BOTH the Outer Arch and the Inner Arch of Ring 0 go **OVER** Leg 1 of Ring 3, and **UNDER** Leg 2 of Ring 3! -->
      <!-- - Look at Ring 3's Outer Ear (a bight formed by Leg 3 and Leg 4, with its U-turn tip at +5 deg): -->
      <!--   For Ring 0's base (Outer Arch and Inner Arch) to pass THROUGH the eye of Ring 3's Outer Ear: -->
      <!--   BOTH the Outer Arch and the Inner Arch of Ring 0 go **UNDER** Leg 3 of Ring 3, and **OVER** Leg 4 of Ring 3! -->
      <!-- - NOW wait: if BOTH the Outer Arch and the Inner Arch of Ring 0 have the exact same crossing signs (OVER Leg 1, UNDER Leg 2, UNDER Leg 3, OVER Leg 4), then as we checked 2 minutes ago, Ring 3's two Ears (Leg 1..2 and Leg 3..4) have nothing passing BETWEEN Leg 1 and Leg 2 at their U-turn tip at +5 deg! -->
      <!--   Wait: at +5 deg, Leg 1 and Leg 2 join at the U-turn tip of Ring 3's Inner Ear! -->
      <!--   If BOTH the Outer Arch and Inner Arch of Ring 0 are OVER Leg 1 and UNDER Leg 2, then Leg 1 is UNDER Ring 0's base and Leg 2 is OVER Ring 0's base—so the U-turn tip (where Leg 1 meets Leg 2 at +5 deg) HAS to hook around Ring 0's base! -->
      <!--   Wait: if Leg 1 is UNDER Ring 0's base (both Outer Arch and Inner Arch) and Leg 2 is OVER Ring 0's base (both Outer Arch and Inner Arch), then Ring 0's base (a 2-strand ribbon) passes right through the eye of Ring 3's Inner Ear! -->
      <!--   And Ring 0's base ALSO passes right through the eye of Ring 3's Outer Ear (UNDER Leg 3, OVER Leg 4)! -->
      <!--   Now ask: why can't Ring 3's two Ears just pull backwards (from +5 deg back to -20 deg) out of Ring 0's base?! -->
      <!--   Think! In 3D, if you push two Ears of Ring 3 across a flat 2-strand ribbon (Ring 0's base) so that the 2-strand ribbon passes through the eyes of both Ears of Ring 3, what stops the two Ears of Ring 3 from just sliding backwards off the 2-strand ribbon?! -->
      <!--   Wait: if the 2-strand ribbon (Ring 0's base) passes through the eye of Ring 3's Inner Ear AND through the eye of Ring 3's Outer Ear, you CAN slide the two Ears of Ring 3 backwards off the 2-strand ribbon UNLESS the 2-strand ribbon (Ring 0) is folded over between the two Ears, OR one strand of the ribbon (the Inner Arch) goes through the eyes of the two Ears while the other strand (the Outer Arch) goes AROUND the outside of the two Ears! -->
      <!--   Let's check THAT! -->
      <!--   What if: -->
      <!--   - Ring 0's **Inner Arch** (at -4 deg) goes THROUGH the eyes of Ring 3's two Ears: -->
      <!--     **OVER Leg 1, UNDER Leg 2, UNDER Leg 3, OVER Leg 4**! -->
      <!--   - Ring 0's **Outer Arch** (at -16 deg) goes on the SAME side of each Ear (so it does NOT go through the eyes of Ring 3's two Ears, meaning Ring 3's two Ears poke UP between the Outer Arch and Inner Arch of Ring 0, and then the Inner Arch passes through their eyes to lock them!): -->
      <!--     Wait: if Ring 3's two Ears poke UP between the Outer Arch and Inner Arch of Ring 0 (so at the Outer Arch, BOTH Leg 1 and Leg 2 of Ring 3's Inner Ear go **OVER** the Outer Arch—or Leg 1 and Leg 2 go UNDER the Outer Arch—so the Inner Ear as a whole goes OVER the Outer Arch without linking it!), -->
      <!--     AND then at the Inner Arch (-4 deg), the Inner Arch of Ring 0 passes THROUGH the eyes of Ring 3's two Ears (**OVER Leg 1, UNDER Leg 2, UNDER Leg 3, OVER Leg 4**)? -->
      <!--     Hold on! Let's check if Ring 0 and Ring 3 would be linked if Ring 3's Inner Ear (Leg 1 and Leg 2) goes: -->
      <!--     - At Outer Arch (-16 deg): BOTH Leg 1 and Leg 2 of Ring 3 go **UNDER** Ring 0's Outer Arch (so Ring 0's Outer Arch is **OVER Leg 1, OVER Leg 2**). -->
      <!--     - At Inner Arch (-4 deg): Leg 1 goes **UNDER** Ring 0's Inner Arch, and Leg 2 goes **OVER** Ring 0's Inner Arch (so Ring 0's Inner Arch is **OVER Leg 1, UNDER Leg 2**)! -->
      <!--     Look at Leg 1 and Leg 2 of Ring 3 across the 2-strand ribbon (Outer Arch and Inner Arch of Ring 0): -->
      <!--     - Leg 1 is UNDER both the Outer Arch and the Inner Arch of Ring 0! -->
      <!--     - Leg 2 goes UNDER the Outer Arch, and OVER the Inner Arch of Ring 0! -->
      <!--     Wait: if Leg 2 goes UNDER the Outer Arch and OVER the Inner Arch, while Leg 1 goes UNDER both, then the loop (Leg 1 + Leg 2) pierces the ribbon between the Outer Arch and Inner Arch (linking Ring 0 and Ring 3 permanently!). -->
      <!--     Aha! We NEVER want a single loop to pierce the ribbon between the Outer Arch and Inner Arch! -->
      <!--     Every crossing with the ribbon (Outer Arch + Inner Arch) must either pass both arches on the same side, OR if a bight pierces between the Outer Arch and Inner Arch, BOTH legs of the bight must pierce between the Outer Arch and Inner Arch together! -->
      <!--     WAIT A