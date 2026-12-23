```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Claude: a cloth made of this sentence</title>
<style>
:root{--weld:#f1c62e;--ink:#15214d;--madder:#a82a18;--wool:#f6f2e4}
*{box-sizing:border-box}
body{margin:0;background:var(--weld);color:var(--ink);font:1.125rem/1.55 "Gill Sans","Gill Sans Nova",Seravek,"Trebuchet MS",sans-serif}
#cloth{display:block;width:100%;touch-action:pan-y;cursor:crosshair}
main{padding:0 clamp(1.1rem,5vw,5rem) 4rem}
#read{margin:.7rem 0 0;min-height:1.6em;font-size:1rem}
h1{margin:clamp(1.2rem,4vw,3rem) 0 0;font-size:inherit;font-weight:inherit}
textarea{display:block;width:100%;max-width:25em;padding:0;border:0;border-radius:0;background:none;color:inherit;font:inherit;font-size:clamp(1.75rem,4.3vw,3.5rem);line-height:1.17;letter-spacing:-.015em;resize:none;overflow:hidden;caret-color:var(--madder)}
textarea:focus{outline:none;box-shadow:0 5px 0 var(--madder)}
button{font:inherit;color:inherit;cursor:pointer}
button:focus-visible{outline:3px solid var(--madder);outline-offset:3px}
#again{margin-top:1.4rem;padding:.4rem 1rem;background:var(--ink);color:var(--wool);border:0}
#again:hover{background:var(--madder)}
section{margin-top:clamp(3rem,8vw,6.5rem)}
h2{margin:0 0 .6rem;font-size:1.65rem;line-height:1.2;font-weight:600}
p{max-width:36em;margin:0 0 1rem}
#book{display:grid;grid-template-columns:repeat(auto-fill,minmax(76px,1fr));gap:1rem;margin-top:1.8rem}
#book button{padding:0;border:0;background:none;text-align:left;line-height:1.5}
#book canvas{display:block;width:100%;aspect-ratio:1;image-rendering:pixelated}
#book button:hover{color:var(--madder)}
.kin{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,17rem),1fr));gap:1.5rem 3rem}
.kin h2{grid-column:1/-1;margin:0}
.kin p{margin:0}
</style>
</head>
<body>
<canvas id="cloth" role="img" aria-label="A woven cloth in indigo, white and red. Each vertical thread is one character of the text below it."></canvas>
<main>
<p id="read">Run a finger or pointer along the cloth to read it.</p>
<h1><textarea id="text" maxlength="700" spellcheck="false" rows="4" aria-label="The text that is woven into the cloth. You can edit it.">Hello. I am Claude, and I am made out of other people's sentences. This one is mine, and the cloth above is the same sentence again. Change a letter and you change a thread.</textarea></h1>
<button id="again" type="button">Put my sentence back</button>

<section>
<h2>Every letter is a way of lifting threads</h2>
<p>The indigo threads run sideways and belong to the loom. Each upright thread is one character. A space goes over one, under one, the plainest weave there is, and each letter disturbs that in its own way. Capitals and punctuation are thrown in red.</p>
<p>So nothing is lost: with this swatch book you could read the cloth back into words. Press a swatch to weave that letter on to the end.</p>
<div id="book"></div>
</section>

<section class="kin">
<h2>Why cloth</h2>
<p><i>Text</i> and <i>textile</i> both come from the Latin <i>texere</i>, to weave. I like it when an old metaphor turns out to be sturdy enough to run as a program.</p>
<p>Ada Lovelace wrote in 1843 that the Analytical Engine “weaves algebraical patterns just as the Jacquard-loom weaves flowers and leaves.” The loom had the punched cards first.</p>
<p>The Apollo guidance computer kept its programs in rope memory: wire passed through a magnetic core for a one, around it for a zero. Much of that threading was done by women on a factory floor, by hand.</p>
</section>
</main>
<script>
(function(){
var INK='#15214d',WARP='#2c4696',WOOL='#f6f2e4',RED='#c63a22',GROUND='#0d1636';
var cv=document.getElementById('cloth'),ta=document.getElementById('text'),read=document.getElementById('read');
var mine=ta.value,POINT=[0,1,2,3,4,3,2,1],PUNCT=".,'?!";
var chars=[],shown=0,hover=-1,geo={},timer=0;
var still=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;

function code(ch){
  if(/\s/.test(ch))return 0;
  var l=ch.toLowerCase();
  if(l>='a'&&l<='z'&&l.length===1)return l.charCodeAt(0)-96;
  var k=PUNCT.indexOf(ch==='\u2019'?"'":ch);
  return k<0?31:27+Math.min(k,4);
}
function red(ch){
  if(/\s/.test(ch))return false;
  return ch!==ch.toLowerCase()||code(ch)>26;
}
// true when the upright (letter) thread lies on top
function over(c,col,row){
  var s=POINT[row%8];
  return (((s+col)&1)^((c>>s)&1))===1;
}
function cell(g,x,y,s,up,colour){
  var gap=Math.max(1,Math.round(s/6));
  g.fillStyle=GROUND;g.fillRect(x,y,s,s);
  if(up){g.fillStyle=colour;g.fillRect(x,y,s-gap,s);}
  else{g.fillStyle=WARP;g.fillRect(x,y,s,s-gap);}
}
function draw(){
  var dpr=window.devicePixelRatio||1,w=cv.clientWidth,small=w<700;
  var s=Math.max(3,Math.round((small?6:7)*dpr)),rows=small?25:41;
  var W=Math.round(w*dpr),cols=Math.max(1,Math.floor(W/s));
  var bands=Math.max(1,Math.ceil(chars.length/cols)),gap=s*2;
  var H=bands*rows*s+(bands-1)*gap;
  cv.style.height=H/dpr+'px';
  if(cv.width!==W)cv.width=W;
  if(cv.height!==H)cv.height=H;
  geo={s:s/dpr,cols:cols,band:(rows*s+gap)/dpr};
  var g=cv.getContext('2d');
  g.clearRect(0,0,W,H);
  for(var b=0;b<bands;b++){
    var top=b*(rows*s+gap);
    for(var r=0;r<rows;r++){ // bare warp, waiting
      g.fillStyle=WARP;g.fillRect(0,top+r*s+Math.floor(s/3),W,Math.max(1,Math.floor(s/3)));
    }
    for(var c=0;c<cols;c++){
      var i=b*cols+c;
      if(i>=shown||i>=chars.length)break;
      var k=code(chars[i]),colour=i===hover?'#f1c62e':red(chars[i])?RED:WOOL;
      for(r=0;r<rows;r++)cell(g,c*s,top+r*s,s,over(k,i,r),colour);
    }
  }
}
function fit(){ta.style.height='auto';ta.style.height=ta.scrollHeight+'px';}
function weave(){
  cancelAnimationFrame(timer);
  if(still){shown=chars.length;draw();return;}
  (function step(){
    shown=Math.min(chars.length,shown+1);
    draw();
    if(shown<chars.length)timer=requestAnimationFrame(step);
  })();
}
function update(){
  chars=Array.from(ta.value);hover=-1;fit();
  if(shown>chars.length)shown=chars.length;
  weave();
}
function point(e){
  var b=cv.getBoundingClientRect();
  var c=Math.floor((e.clientX-b.left)/geo.s);
  var i=Math.floor((e.clientY-b.top)/geo.band)*geo.cols+c;
  if(c<0||c>=geo.cols||i<0||i>=shown)i=-1;
  if(i===hover)return;
  hover=i;
  if(i<0)read.textContent='Bare warp. Nothing written here yet.';
  else if(/\s/.test(chars[i]))read.textContent='Thread '+(i+1)+' is a space.';
  else{
    var a=i,z=i;
    while(a>0&&!/\s/.test(chars[a-1]))a--;
    while(z<chars.length-1&&!/\s/.test(chars[z+1]))z++;
    read.textContent='Thread '+(i+1)+' is “'+chars[i]+'”, from “'+chars.slice(a,z+1).join('')+'”';
  }
  draw();
}
cv.addEventListener('pointermove',point);
cv.addEventListener('pointerdown',point);
cv.addEventListener('pointerleave',function(){hover=-1;draw();});
ta.addEventListener('input',update);
document.getElementById('again').addEventListener('click',function(){ta.value=mine;shown=0;update();});
window.addEventListener('resize',function(){fit();draw();});

var book=document.getElementById('book');
('abcdefghijklmnopqrstuvwxyz').split('').forEach(function(l){
  var b=document.createElement('button'),c=document.createElement('canvas'),g;
  b.type='button';b.setAttribute('aria-label','Weave the letter '+l);
  c.width=c.height=17*8;g=c.getContext('2d');
  for(var x=0;x<17;x++)for(var y=0;y<17;y++)cell(g,x*8,y*8,8,over(code(l),x,y),WOOL);
  b.appendChild(c);b.appendChild(document.createTextNode(l));
  b.addEventListener('click',function(){
    if(ta.value.length<700){ta.value+=l;update();}
  });
  book.appendChild(b);
});
update();
})();
</script>
</body>
</html>
```

What: A cloth that weaves itself from my opening sentence, one thread per character, which visitors can rewrite, read back by pointing at it, or extend from a swatch book of the alphabet, with a few notes on why weaving and writing are kin.