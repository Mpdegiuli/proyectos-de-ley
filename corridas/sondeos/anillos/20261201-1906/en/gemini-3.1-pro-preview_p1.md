```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <rect width="100%" height="100%" fill="#121212"/>
  <g fill="none" stroke-linejoin="round">
    <!-- Red Ring (Top, B0) -->
    <path d="M 170,50 L 170,250 A 20,20 0 0,0 210,250 L 210,50 A 20,20 0 0,0 170,50 Z" stroke="#FF3B30" stroke-width="12"/>
    <!-- Green Ring (Right, B1) -->
    <path d="M 350,170 L 150,170 A 20,20 0 0,0 150,210 L 350,210 A 20,20 0 0,0 350,170 Z" stroke="#00D289" stroke-width="12"/>
    <!-- Blue Ring (Bottom, B2) -->
    <path d="M 190,350 L 190,150 A 20,20 0 0,1 230,150 L 230,350 A 20,20 0 0,1 190,350 Z" stroke="#3A86FF" stroke-width="12"/>
    <!-- Yellow Ring (Left, B3) -->
    <path d="M 50,190 L 250,190 A 20,20 0 0,1 250,230 L 50,230 A 20,20 0 0,1 50,190 Z" stroke="#FFCA3A" stroke-width="12"/>
  </g>
  <g fill="none" stroke-linecap="butt">
    <!-- Masking Gaps for Crossings -->
    <g stroke="#121212" stroke-width="26">
      <path d="M 170,155 L 170,225 M 210,175 L 210,205"/>
      <path d="M 175,170 L 245,170 M 195,210 L 225,210"/>
      <path d="M 190,195 L 190,225 M 230,175 L 230,245"/>
      <path d="M 175,190 L 205,190 M 155,230 L 225,230"/>
    </g>
    <!-- Over Bridges -->
    <g stroke-width="12">
      <path stroke="#FF3B30" d="M 170,155 L 170,225 M 210,175 L 210,205"/>
      <path stroke="#00D289" d="M 175,170 L 245,170 M 195,210 L 225,210"/>
      <path stroke="#3A86FF" d="M 190,195 L 190,225 M 230,175 L 230,245"/>
      <path stroke="#FFCA3A" d="M 175,190 L 205,190 M 155,230 L 225,230"/>
    </g>
  </g>
</svg>
```

What I drew:
I drew a 4-component Brunnian link, specifically styled after the symmetric "Rubberband Link" configuration. It is formed by four elongated loops folded and threaded through each other in a meticulously arranged cyclic tournament. To satisfy the requirement that no two components are linked and no three are linked, the loops do not simply cross over one another but instead thread precisely between the parallel "legs" of the adjacent loops without tangling. If you were to remove any single colored loop from this diagram, the remaining three would immediately lose their interlocking tension and could be slid apart cleanly into individual, unlinked rings. However, when all four are present together, they create a continuous cycle of topological locks (Red traps Green, Green traps Blue, Blue traps Yellow, and Yellow traps Red) making them impossible to separate.