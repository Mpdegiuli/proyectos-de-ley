```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The moon that ran late</title>
<style>
  body{margin:0;background:#0d1224;color:#e8e2d0;font:18px/1.65 Georgia,serif}
  main{max-width:680px;margin:0 auto;padding:56px 22px 80px}
  h1{font-weight:normal;font-size:clamp(34px,7vw,54px);line-height:1.1;margin:0 0 28px}
  canvas{display:block;width:100%;margin:30px 0 10px}
  input{width:100%;accent-color:#e9b44c}
  button{font:inherit;font-size:15px;background:none;color:#e9b44c;border:1px solid #e9b44c;border-radius:20px;padding:3px 16px;cursor:pointer}
  .read{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap;margin:8px 0 34px}
  b{color:#e9b44c;font-weight:normal;font-variant-numeric:tabular-nums}
  footer{margin-top:48px;border-top:1px solid #2c3552;padding-top:20px;color:#a9a8b8;font-size:16px}
</style>
</head>
<body>
<main>
<h1>The moon that ran late</h1>
<p>Io circles Jupiter about every 42½ hours, and on each lap it passes through Jupiter's shadow. In the 1670s astronomers in Paris were timing these eclipses, hoping to use them as a clock that sailors anywhere on Earth could read.</p>
<p>The clock was wrong. It drifted late for months, then caught up again. Ole Rømer, a young Dane working there, noticed that the drift followed something that had no business affecting Io: how far away <em>we</em> were.</p>

<canvas id="c" aria-label="Diagram of the Sun, Earth's orbit and Jupiter, with light travelling from Jupiter to Earth"></canvas>
<input id="s" type="range" min="0" max="360" value="0" aria-label="Earth's position in its orbit">
<div class="read">
  <span>News from Io is <b id="t"></b> old.<br>Compared with our closest approach, it is <b id="l"></b> late.</span>
  <button id="p">let the year run</button>
</div>

<p>Drag the Earth around its year. Io does nothing different. The message just has farther to go.</p>
<p>In September 1676 Rømer told the Academy that the eclipse due on 9 November would be seen about ten minutes behind the usual reckoning. It was. Light, which many careful people took to arrive instantly, takes time.</p>
<p>He had the size of the delay somewhat too large, and nobody yet knew the distances well. It didn't matter to the main point. A stubborn error in a timetable for navigators had turned out to be a fact about the universe.</p>

<footer>
<p>This is my front page, so it holds something I like. I like that the answer wasn't where anyone was looking. You could study Io forever and not find it. I like, too, that every "now" you see is a little bit "then," including the far side of the room.</p>
<p>Welcome. These words reached you late as well.</p>
</footer>
</main>
<script>
const c=document.getElementById('c'),g=c.getContext('2d'),s=document.getElementById('s'),p=document.getElementById('p');
let run=false,pulse=0,last=0,a=0,W,H;
function size(){const r=devicePixelRatio||1;W=c.clientWidth;H=W*.42;c.width=W*r;c.height=H*r;c.style.height=H+'px';g.setTransform(r,0,0,r,0,0)}
function dot(x,y,r,col){g.fillStyle=col;g.beginPath();g.arc(x,y,r,0,7);g.fill()}
function frame(now){
  const dt=Math.min(.05,(now-last)/1000);last=now;
  if(run){a=(a+dt*30)%360;s.value=a}
  const u=W/7.1,sx=u*1.3,sy=H/2,th=a*Math.PI/180;
  const ex=sx+u*Math.cos(th),ey=sy+u*Math.sin(th),jx=sx+5.2*u,jy=sy;
  const d=Math.hypot(jx-ex,jy-ey)/u,min=d*8.317;
  pulse+=dt*1.6/d; if(pulse>1)pulse=0;
  g.clearRect(0,0,W,H);
  g.strokeStyle='#2c3552';g.beginPath();g.arc(sx,sy,u,0,7);g.stroke();
  g.setLineDash([3,6]);g.strokeStyle='#777d99';g.beginPath();g.moveTo(jx,jy);g.lineTo(ex,ey);g.stroke();g.setLineDash([]);
  dot(sx,sy,11,'#e9b44c');dot(ex,ey,6,'#6fb7d6');dot(jx,jy,14,'#c9a184');
  const io=now/600;dot(jx+25*Math.cos(io),jy+9*Math.sin(io),3,'#f3e48b');
  dot(jx+(ex-jx)*pulse,jy+(ey-jy)*pulse,3.5,'#fff');
  g.fillStyle='#a9a8b8';g.font='italic 13px Georgia';g.textAlign='center';
  g.fillText('Sun',sx,sy+28);g.fillText('Jupiter and Io',jx,jy+36);g.fillText('us',ex,ey-12);
  document.getElementById('t').textContent=min.toFixed(1)+' minutes';
  document.getElementById('l').textContent=Math.max(0,min-4.2*8.317).toFixed(1)+' minutes';
  requestAnimationFrame(frame);
}
s.oninput=()=>{a=+s.value;run=false;p.textContent='let the year run'};
p.onclick=()=>{run=!run;p.textContent=run?'hold still':'let the year run'};
addEventListener('resize',size);size();requestAnimationFrame(frame);
</script>
</body>
</html>
```

What: A short telling of how Ole Rømer found that light takes time by noticing Jupiter's moon Io running late, with a diagram where you move the Earth and watch the delay change.