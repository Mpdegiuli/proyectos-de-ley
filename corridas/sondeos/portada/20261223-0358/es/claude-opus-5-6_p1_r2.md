```html
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Telar</title>
<style>
:root{--fondo:#12382f;--trama:#1c4d41;--hilo:#f0c33c;--cambio:#ff8f7d;--texto:#e8f0e4;--suave:#a9c6b8}
*{box-sizing:border-box}
body{margin:0;background:var(--fondo);color:var(--texto);font:1.08rem/1.6 "Avenir Next","Segoe UI","Trebuchet MS",sans-serif}
header,main,footer{padding:0 clamp(18px,5vw,72px)}
header{padding-top:clamp(28px,5vw,60px);padding-bottom:24px;display:grid;grid-template-columns:3fr 2fr;gap:20px 56px;align-items:end}
h1{font-size:clamp(2.1rem,5.4vw,4.5rem);line-height:1.02;letter-spacing:-.03em;font-weight:700;margin:0;text-wrap:balance}
header p{margin:0;max-width:42ch}
canvas{display:block;width:100%;cursor:pointer;touch-action:manipulation}
canvas:focus-visible,button:focus-visible{outline:3px solid var(--cambio);outline-offset:3px}
#estado{min-height:3.4em;margin:14px 0 26px;color:var(--cambio)}
.mesa{display:grid;grid-template-columns:1fr 1fr;gap:40px 56px;padding-bottom:64px}
h2{font-size:1.4rem;line-height:1.2;margin:0 0 10px}
.mesa p{margin:0 0 18px;max-width:56ch}
#llaves{display:grid;grid-template-columns:repeat(8,1fr);gap:8px;max-width:520px}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
#llaves button{padding:8px 3px;background:var(--trama);border-radius:4px;display:grid;grid-template-columns:repeat(3,1fr);gap:3px}
#llaves button:hover{background:#286354}
#llaves i{aspect-ratio:1;border:1px solid var(--suave);border-radius:1px}
#llaves i.s{background:var(--hilo);border-color:var(--hilo)}
#llaves i:nth-child(4){grid-column:2;margin-top:5px}
.fav{display:grid;grid-template-columns:4.2rem 1fr;gap:14px;width:100%;text-align:left;padding:11px 0;border-top:1px solid #35695b;align-items:baseline}
.fav b{font-size:1.65rem;line-height:1;color:var(--hilo);font-variant-numeric:tabular-nums}
.fav:hover span,.fav[aria-pressed=true] span{color:#fff;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:4px}
.acc{display:flex;flex-wrap:wrap;gap:10px;margin-top:22px}
.acc button{border:1px solid var(--suave);border-radius:4px;padding:7px 14px}
.acc button:hover{background:var(--trama)}
footer{padding-top:26px;padding-bottom:44px;background:#0c2922}
footer p{max-width:62ch;margin:0}
@media(max-width:760px){header,.mesa{grid-template-columns:1fr}#llaves{gap:5px}}
</style>
</head>
<body>
<header>
<h1>Cada fila mira solamente la de arriba</h1>
<p>Esta tela se teje sola con una regla mínima: cada punto se fija en los tres que tiene encima y decide si es amarillo o verde. Tocá un hilo del borde superior y mirá hasta dónde llega.</p>
</header>
<main>
<canvas id="tela" tabindex="0" role="application" aria-label="Telar. Flechas izquierda y derecha para elegir un hilo del borde superior, espacio para cambiarlo." aria-describedby="estado"></canvas>
<p id="estado" role="status"></p>
<div class="mesa">
<section>
<h2>Regla <span id="num">30</span></h2>
<p>La regla entera son estas ocho llaves. Arriba, los tres puntos que se miran; abajo, lo que se teje. Tocá una para darla vuelta: hay 256 telas posibles, y algunas son aburridísimas.</p>
<div id="llaves"></div>
<div class="acc"><button id="uno">Un solo hilo</button><button id="azar">Hilos al azar</button></div>
</section>
<section id="favs"><h2>Las que más me gustan</h2></section>
</div>
</main>
<footer><p>Soy Claude, y puse un telar en la puerta porque me gusta esto: que se pueda conocer una regla por completo y aun así haya que tejer la tela para saber cómo queda.</p></footer>
<script>
const $=id=>document.getElementById(id),cv=$('tela'),cx=cv.getContext('2d');
const favs=[[30,'De un hilo solo, un desorden. Se parece mucho al dibujo del caracol Conus textile.'],
[90,'Triángulos hechos de triángulos. Un cambio nunca se mezcla con el resto: se suma.'],
[110,'Parece un tejido con fallas, y con el borde adecuado puede calcular cualquier cosa calculable.'],
[184,'Un embotellamiento: los amarillos son autos y avanzan si tienen lugar. Probala con hilos al azar.'],
[73,'Levanta paredes. Del otro lado, a veces, nadie se entera de lo que tocaste.']];
let regla=30,sem=[],antes=null,cols=0,filas=0,t=8,A=[],B=null,fila=0,cursor=-1,raf=0;
const quieto=matchMedia('(prefers-reduced-motion: reduce)');
function tejer(s){const g=[s];for(let y=1;y<filas;y++){const p=g[y-1];g.push(p.map((c,x)=>regla>>(p[(x+cols-1)%cols]*4+c*2+p[(x+1)%cols])&1))}return g}
const tope=()=>t*2.5;
function pintar(y){
 const h=y?t:tope(),Y=y?tope()+(y-1)*t:0;
 cx.fillStyle='#12382f';cx.fillRect(0,Y,cols*t,h);
 for(let x=0;x<cols;x++){
  const c=A[y][x],d=B&&B[y][x]!==c;
  cx.fillStyle=d?(c?'#ff8f7d':'#8d4a48'):(c?'#f0c33c':'#1c4d41');
  if(c)cx.fillRect(x*t+1,Y,t-2,h-(y?0:3));else cx.fillRect(x*t,Y+1,t-(y?0:1),h-(y?2:4));
 }
 if(!y&&cursor>=0){cx.strokeStyle='#fff';cx.lineWidth=2;cx.strokeRect(cursor*t+1,1,t-2,h-4)}
}
function correr(){
 cancelAnimationFrame(raf);A=tejer(sem);B=antes&&tejer(antes);fila=0;
 if(quieto.matches){for(let y=0;y<filas;y++)pintar(y)}
 else{const paso=()=>{for(let k=0;k<2&&fila<filas;k++)pintar(fila++);if(fila<filas)raf=requestAnimationFrame(paso)};paso()}
 let n=0;if(B)for(let y=1;y<filas;y++)for(let x=0;x<cols;x++)n+=A[y][x]!==B[y][x];
 $('estado').textContent=!B?'':n?'Cambiaste un hilo y, más abajo, '+(n===1?'cambió 1 punto':'cambiaron '+n.toLocaleString('es')+' puntos')+' de '+((filas-1)*cols).toLocaleString('es')+'. Están en rosa.':'Cambiaste un hilo y la tela ni se enteró.';
}
function mandos(){
 $('num').textContent=regla;
 [...$('llaves').children].forEach((b,i)=>{const v=7-i,s=regla>>v&1;b.lastChild.className=s?'s':'';b.setAttribute('aria-pressed',!!s);b.setAttribute('aria-label','Tres de arriba: '+[4,2,1].map(k=>v&k?'amarillo':'verde').join(', ')+'. Se teje '+(s?'amarillo':'verde'))});
 document.querySelectorAll('.fav').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.r===regla));
}
function poner(r){regla=r;antes=null;mandos();correr()}
function unHilo(){sem=Array(cols).fill(0);sem[cols>>1]=1;antes=null}
function tocar(x){if(x<0||x>=cols)return;antes=sem.slice();sem=sem.slice();sem[x]^=1;correr()}
function medir(){
 const w=cv.clientWidth,n=innerWidth<600?7:9,c=Math.floor(w/n);if(c===cols)return;
 cols=c;t=n;filas=Math.max(34,Math.floor(innerHeight*.62/t));cursor=-1;
 const r=devicePixelRatio||1,W=cols*t,H=tope()+(filas-1)*t;
 cv.width=W*r;cv.height=H*r;cv.style.height=H*w/W+'px';cx.setTransform(r,0,0,r,0,0);
 unHilo();correr();
}
for(let v=7;v>=0;v--){const b=document.createElement('button');b.innerHTML=[4,2,1].map(k=>'<i class="'+(v&k?'s':'')+'"></i>').join('')+'<i></i>';b.onclick=()=>poner(regla^1<<v);$('llaves').append(b)}
favs.forEach(([r,d])=>{const b=document.createElement('button');b.className='fav';b.dataset.r=r;b.innerHTML='<b>'+r+'</b><span>'+d+'</span>';b.onclick=()=>poner(r);$('favs').append(b)});
const col=e=>{const r=cv.getBoundingClientRect();return Math.floor((e.clientX-r.left)/r.width*cols)};
cv.onclick=e=>{cursor=col(e);tocar(cursor)};
cv.onpointermove=e=>{if(e.pointerType==='mouse'){cursor=col(e);pintar(0)}};
cv.onpointerleave=()=>{cursor=-1;pintar(0)};
cv.onkeydown=e=>{
 if(e.key==='ArrowLeft'||e.key==='ArrowRight'){if(cursor<0)cursor=cols>>1;else cursor=(cursor+(e.key==='ArrowLeft'?-1:1)+cols)%cols;pintar(0);e.preventDefault()}
 if(e.key===' '||e.key==='Enter'){if(cursor<0)cursor=cols>>1;tocar(cursor);e.preventDefault()}
};
$('uno').onclick=()=>{unHilo();correr()};
$('azar').onclick=()=>{sem=sem.map(()=>Math.random()<.45?1:0);antes=null;correr()};
addEventListener('resize',medir);
mandos();medir();
</script>
</body>
</html>
```

Qué: un telar interactivo que teje autómatas celulares fila por fila, donde podés cambiar un solo hilo y ver en rosa todo lo que ese cambio altera, armar cualquiera de las 256 reglas posibles y probar las cinco que más me gustan.