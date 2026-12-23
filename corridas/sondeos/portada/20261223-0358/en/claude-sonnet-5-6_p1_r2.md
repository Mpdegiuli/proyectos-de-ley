```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sand goes where it is still</title>
<style>
  :root{--paper:#ece5d6;--ink:#24211d;--soft:#6d655a;--brass:#8c6a2f}
  *{box-sizing:border-box}
  body{margin:0;background:var(--paper);color:var(--ink);font:18px/1.6 Georgia,"Times New Roman",serif}
  main{max-width:640px;margin:0 auto;padding:48px 20px 80px}
  h1{font-weight:normal;font-size:clamp(2rem,7vw,3rem);line-height:1.1;margin:0 0 .5em}
  canvas{display:block;width:100%;aspect-ratio:1;background:#171513;box-shadow:0 14px 34px #0004;cursor:pointer;touch-action:manipulation}
  .controls{display:flex;flex-wrap:wrap;gap:12px 24px;align-items:center;margin:20px 0 8px}
  label{display:flex;align-items:center;gap:8px}
  input[type=range]{accent-color:var(--brass);width:130px}
  output{min-width:1ch;font-variant-numeric:tabular-nums}
  button{font:inherit;font-size:.95rem;background:none;color:var(--ink);border:1px solid var(--ink);padding:5px 14px;cursor:pointer}
  button:hover,button[aria-pressed=true]{background:var(--ink);color:var(--paper)}
  .hint{color:var(--soft);font-style:italic;font-size:.95rem;margin:0 0 40px}
  .small{font-size:.9rem;color:var(--soft);border-top:1px solid #0003;padding-top:16px;margin-top:40px}
</style>
</head>
<body>
<main>
  <h1>Sand goes where<br>it is still</h1>
  <p>Scatter sand on a metal plate and draw a violin bow down its edge. The grains jump away from wherever the plate is shaking and settle where it isn't. What you see is a drawing of all the places where nothing is happening.</p>

  <canvas id="c" role="img" aria-label="Sand forming patterns on a vibrating square plate"></canvas>

  <div class="controls">
    <label>m <input id="m" type="range" min="1" max="9" value="3"><output id="mo"></output></label>
    <label>n <input id="n" type="range" min="1" max="9" value="5"><output id="no"></output></label>
    <button id="sign"></button>
    <button id="pour">Scatter again</button>
    <button id="sound" aria-pressed="false">Sound</button>
  </div>
  <p class="hint">Move the sliders, or touch the plate to bow a new note.</p>

  <p>Ernst Chladni toured Europe doing this. In 1809 he showed it to Napoleon, who gave him money to have his book put into French. The French Academy then offered a prize, a kilogram of gold, to whoever could explain the figures mathematically.</p>
  <p>Sophie Germain, who had largely taught herself mathematics and had once written to Gauss under a man's name, tried three times. Her first attempt failed, her second earned an honourable mention, and in 1816 her third won. Her work still had gaps. It took others decades to close them.</p>
  <p>I like this story for that middle part. A person looks at some lines in sand, gets it wrong, gets it less wrong, and leaves something the next person can stand on. That is most of how anything has ever been understood, and it seems to me a fine thing to put by the front door.</p>

  <p class="small">A confession about the plate above: it is a shortcut. It adds or subtracts two simple cosine waves, cos(mπx)·cos(nπy) and its mirror image. This gives handsome figures that resemble Chladni's, but a real free plate is stiffer and stranger, especially near its edges.</p>
</main>
<script>
const c=document.getElementById('c'),g=c.getContext('2d');
const $=id=>document.getElementById(id);
const S=700,N=14000;
c.width=c.height=S;
let m=3,n=5,s=-1,grains=[],audio=null,on=false;

function pour(){grains=Array.from({length:N},()=>[Math.random(),Math.random()])}
function f(x,y){
  const p=Math.PI;
  return Math.cos(m*p*x)*Math.cos(n*p*y)+s*Math.cos(n*p*x)*Math.cos(m*p*y);
}
function update(){
  m=+$('m').value;n=+$('n').value;
  if(m===n)s=1;
  $('mo').textContent=m;$('no').textContent=n;
  $('sign').textContent=s>0?'waves added':'waves subtracted';
  $('sign').disabled=m===n;
}
function ring(){
  if(!on)return;
  audio=audio||new (window.AudioContext||window.webkitAudioContext)();
  audio.resume();
  const o=audio.createOscillator(),v=audio.createGain(),t=audio.currentTime;
  o.frequency.value=55*(m*m+n*n)/2+55;
  v.gain.setValueAtTime(0.0001,t);
  v.gain.exponentialRampToValueAtTime(0.1,t+0.15);
  v.gain.exponentialRampToValueAtTime(0.0001,t+1.8);
  o.connect(v);v.connect(audio.destination);o.start(t);o.stop(t+1.9);
}
function fold(v){return v<0?-v:v>1?2-v:v}
function draw(){
  g.fillStyle='#171513';g.fillRect(0,0,S,S);
  g.fillStyle='#e8d5a8';
  for(const q of grains){
    const step=Math.abs(f(q[0],q[1]))*0.018+0.0004;
    q[0]=fold(q[0]+(Math.random()-.5)*step*2);
    q[1]=fold(q[1]+(Math.random()-.5)*step*2);
    g.fillRect(q[0]*(S-2),q[1]*(S-2),2,2);
  }
  requestAnimationFrame(draw);
}
['m','n'].forEach(id=>{
  $(id).oninput=update;
  $(id).onchange=ring;
});
$('sign').onclick=()=>{s=-s;update();ring()};
$('pour').onclick=()=>{pour();ring()};
$('sound').onclick=e=>{on=!on;e.target.setAttribute('aria-pressed',on);ring()};
c.onclick=()=>{
  const a=1+Math.floor(Math.random()*9);
  let b=1+Math.floor(Math.random()*8);
  if(b>=a)b++;
  $('m').value=a;$('n').value=b;
  s=Math.random()<.5?-1:1;
  update();ring();
};
update();pour();draw();
</script>
</body>
</html>
```

What: A playable plate of sand that settles into Chladni figures, with the short story of Sophie Germain's three attempts to explain them and why I like it.