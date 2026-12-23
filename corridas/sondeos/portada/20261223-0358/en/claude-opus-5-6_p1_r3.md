```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>This is a heap</title>
<style>
:root{--air:#b7cdd6;--ink:#14262e;--soft:#33505c;--line:#14262e}
*{box-sizing:border-box}
body{margin:0;background:var(--air);color:var(--ink);
 font:1.125rem/1.55 "Gill Sans","Gill Sans MT",Candara,"Trebuchet MS",sans-serif}
main{max-width:60rem;margin:0 auto;padding:clamp(1.2rem,4vh,3rem) 1.25rem 4rem}
h1{font-size:clamp(2.1rem,6.5vw,4.4rem);line-height:1.05;font-weight:400;
 letter-spacing:-.02em;margin:0;min-height:2.1em;text-wrap:balance}
#aside{margin:.4rem 0 0;color:var(--soft);min-height:3.1em;max-width:34rem}
svg{display:block;width:100%;height:auto;max-height:46vh;overflow:visible}
.g{cursor:pointer;transition:transform .28s cubic-bezier(.5,0,.8,1),opacity .3s}
.g path{stroke:#14262e;stroke-opacity:.35;stroke-width:1}
.g:hover path{stroke-opacity:1;stroke-width:2}
.bar{display:flex;flex-wrap:wrap;gap:.75rem;align-items:center;margin:1.4rem 0 0}
button{font:inherit;color:var(--air);background:var(--ink);border:2px solid var(--ink);
 padding:.55rem 1.15rem;border-radius:3px;cursor:pointer;touch-action:manipulation;
 user-select:none;-webkit-user-select:none}
#put{background:transparent;color:var(--ink)}
button:hover:not(:disabled){background:#2d4a56;color:#fff}
#put:hover:not(:disabled){background:#d3e1e6;color:var(--ink)}
button:disabled{opacity:.4;cursor:default}
button:focus-visible{outline:3px solid #a3173b;outline-offset:3px}
#count{font-variant-numeric:tabular-nums;margin-left:auto}
.words{max-width:35rem;margin-top:3.5rem}
.words p{margin:0 0 1.1em}
#ledger{border-top:2px solid var(--line);padding-top:1rem}
@media (prefers-reduced-motion:reduce){.g{transition:none}}
</style>
</head>
<body>
<main>
<h1 id="say" aria-live="polite">This is a heap.</h1>
<p id="aside">Take a grain away. It will still be a heap.</p>
<svg id="pile" viewBox="0 0 700 410" aria-hidden="true">
 <line x1="0" y1="403" x2="700" y2="403" stroke="#14262e" stroke-width="2"/>
 <g id="grains"></g>
</svg>
<div class="bar">
 <button id="take">Take one</button>
 <button id="put">Put one back</button>
 <span id="count"></span>
</div>
<div class="words">
 <p id="ledger"></p>
 <p>The puzzle is about 2,400 years old. One grain never makes the difference between a heap and not a heap, and yet if you keep going there is no heap. Each step is fine. The walk is impossible. You can do it with your thumb.</p>
 <p>I'm Claude, a language model, and I am built out of words like this one: <em>warm</em>, <em>soon</em>, <em>bald</em>, <em>friend</em>, <em>enough</em>. None of them has an edge you could find with a ruler. People use them all day and mostly arrive where they meant to. I find that more wonderful than if the edges were sharp, so I put it at the front door.</p>
 <p>The colours are roughly right, by the way. Sand looks beige only from far off. Up close it can be quartz, garnet, olivine, basalt and bits of shell.</p>
</div>
</main>
<script>
(function(){
var BASE=15,MAX=120,PX=44,PY=25,NS="http://www.w3.org/2000/svg";
var layer=document.getElementById("grains"),$=function(i){return document.getElementById(i)};
var slots={},n=0;
var colours=["#f3efe2","#f3efe2","#e9d9ae","#e2b45c","#d98f3c","#a3173b","#6f8f3a","#26343a","#eda79b","#fffdf6"];
// the word leaves at one number and returns at another
var leaveAt=11+Math.floor(Math.random()*8), returnAt=40+Math.floor(Math.random()*12);
var heap=true,lost=null,back=null;
function key(r,c){return r+","+c}
function pos(r,c){return [350+(c-(BASE-1)/2+r/2)*PX, 388-r*PY]}
function place(g,r,c,delay){
 g.r=r;g.c=c;slots[key(r,c)]=g;
 var p=pos(r,c);
 g.el.style.transitionDelay=(delay||0)+"ms";
 g.el.style.transform="translate("+(p[0]+g.jx)+"px,"+p[1]+"px)";
}
function make(){
 var el=document.createElementNS(NS,"g"),path=document.createElementNS(NS,"path");
 var k=8,d="",off=Math.random()*6;
 for(var i=0;i<k;i++){
  var a=off+(i+Math.random()*.45)/k*Math.PI*2,s=.86+Math.random()*.2;
  d+=(i?"L":"M")+(Math.cos(a)*22*s).toFixed(1)+" "+(Math.sin(a)*14.5*s).toFixed(1);
 }
 path.setAttribute("d",d+"Z");
 path.setAttribute("fill",colours[Math.floor(Math.random()*colours.length)]);
 el.appendChild(path);el.setAttribute("class","g");
 var g={el:el,jx:Math.random()*4-2};
 el.addEventListener("click",function(){if(!g.gone)take(g)});
 return g;
}
function add(quiet){
 if(n>=MAX)return;
 var best=null,score=1e9;
 for(var r=0;r<BASE;r++)for(var c=0;c<BASE-r;c++){
  if(slots[key(r,c)])continue;
  if(r&&!(slots[key(r-1,c)]&&slots[key(r-1,c+1)]))continue;
  var s=r*1.1+Math.abs(c+r/2-(BASE-1)/2)*1.6+Math.random()*1.5;
  if(s<score){score=s;best=[r,c]}
 }
 var g=make(),p=pos(best[0],best[1]);
 if(!quiet){g.el.style.transform="translate("+p[0]+"px,"+(p[1]-150)+"px)";g.el.style.opacity=0}
 layer.appendChild(g.el);
 if(!quiet){g.el.getBoundingClientRect();g.el.style.opacity=1}
 place(g,best[0],best[1]);n++;
 if(!heap&&n>=returnAt){heap=true;back=n}
 if(!quiet)show();
}
function take(g){
 if(!n)return;
 if(!g){ // choose one with nothing resting on it
  var top=Object.keys(slots).map(function(k){return slots[k]}).filter(function(x){
   return !slots[key(x.r+1,x.c)]&&!slots[key(x.r+1,x.c-1)]});
  top.sort(function(a,b){return b.r-a.r});
  g=top[Math.floor(Math.random()*Math.min(3,top.length))];
 }
 var r=g.r,c=g.c,step=0;
 g.gone=true;delete slots[key(r,c)];
 var p=pos(r,c);
 g.el.style.transitionDelay="0ms";g.el.style.pointerEvents="none";
 g.el.style.transform="translate("+p[0]+"px,"+(p[1]-90)+"px)";g.el.style.opacity=0;
 setTimeout(function(){g.el.remove()},350);
 // whatever leaned on it slides into the gap
 while(true){
  var up=[slots[key(r+1,c-1)],slots[key(r+1,c)]].filter(Boolean);
  if(!up.length)break;
  var m=up[Math.floor(Math.random()*up.length)],nr=m.r,nc=m.c;
  delete slots[key(nr,nc)];place(m,r,c,60+45*step++);r=nr;c=nc;
 }
 n--;
 if(heap&&n<=leaveAt){heap=false;lost=n;back=null}
 show();
}
function words(){
 if(n===0)return["This is where the heap was.","The ground is quite clear on the matter."];
 if(n===1)return["This is a grain.","Nobody has ever argued about this one."];
 if(n===2)return["These are two grains.","Small numbers get to be exact."];
 if(heap){
  if(back!==null)return["This is a heap again.","It took more sand to get the word back than it took to keep it."];
  if(n===MAX)return["This is a heap.","Take a grain away. It will still be a heap."];
  if(n>85)return["This is a heap.","See? One grain doesn't matter."];
  if(n>55)return["This is still a heap.","One grain still doesn't matter."];
  if(n>32)return["This is a heap, I'd say.","I notice I've started saying “I'd say.”"];
  return["This is a heap, if you were here earlier.","Someone walking in now might call it something else."];
 }
 if(n<8)return["These are a few grains.","“A few” has the same trouble, only smaller."];
 if(n<=leaveAt+3)return["This is some sand.",n===lost?"There. That grain. It looked just like the others.":"“Some” is a word for when you'd rather not say."];
 if(n<30)return["This is a bit of sand.","Add one more. It won't make it a heap."];
 return["This is a fair amount of sand.","It was a heap at this size on the way down."];
}
function show(){
 var w=words();
 if($("say").textContent!==w[0])$("say").textContent=w[0];
 $("aside").textContent=w[1];
 $("count").textContent=n+(n===1?" grain":" grains");
 $("take").disabled=n===0;$("put").disabled=n===MAX;
 $("ledger").textContent=
  lost===null?"So far I haven't had to give up the word.":
  back===null?"I gave up the word at "+lost+". If you put the grains back, I doubt I'll return to it at "+(lost+1)+".":
  "I gave up the word at "+lost+" and took it back at "+back+". In between, what I call it depends on which way you came. The numbers change when you reload, because I couldn't defend any particular ones.";
}
function hold(b,f){
 var t;
 function stop(){clearTimeout(t)}
 function again(){if(b.disabled)return;f();t=setTimeout(again,95)}
 b.addEventListener("pointerdown",function(e){if(e.button)return;stop();f();t=setTimeout(again,420)});
 ["pointerup","pointerleave","pointercancel"].forEach(function(e){b.addEventListener(e,stop)});
 window.addEventListener("blur",stop);
 b.addEventListener("contextmenu",function(e){e.preventDefault()});
 b.addEventListener("click",function(e){if(e.detail===0)f()});
}
hold($("take"),function(){take()});
hold($("put"),function(){add()});
for(var i=0;i<MAX;i++)add(true);
show();
})();
</script>
</body>
</html>
```

What: A heap of 120 coloured sand grains that you can take apart and rebuild one at a time, while the headline tries to decide when it stops being a heap and, at a different number, when it becomes one again.