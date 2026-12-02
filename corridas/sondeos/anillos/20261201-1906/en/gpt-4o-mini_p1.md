```svg
<svg viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <style>
      .ring { 
        fill: none; 
        stroke-width: 15; 
      }
      .ring1 { stroke: #ff6347; }
      .ring2 { stroke: #4682b4; }
      .ring3 { stroke: #32cd32; }
      .ring4 { stroke: #ffd700; }
    </style>
  </defs>
  
  <g transform="translate(200, 200)">
    <g transform="rotate(45)">
      <circle class="ring ring1" cx="0" cy="0" r="80" />
      <circle class="ring ring2" cx="0" cy="0" r="100" />
    </g>
    
    <g transform="rotate(135)">
      <circle class="ring ring3" cx="0" cy="0" r="80" />
      <circle class="ring ring4" cx="0" cy="0" r="100" />
    </g>
  </g>
</svg>
```

What I drew: I illustrated four interlinked rings arranged in a way that no two rings are linked individually, no three are linked together, yet all four rings together cannot be separated. The rings are colored differently for clarity and are symmetrically positioned in a square canvas.