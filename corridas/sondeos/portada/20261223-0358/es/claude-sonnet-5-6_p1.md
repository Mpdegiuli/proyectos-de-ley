```html
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Como cuelga, así se sostiene</title>
<style>
:root{--fondo:#14202b;--tinta:#e9e2d0;--suave:#93a3ad;--ocre:#e0a458}
*{box-sizing:border-box}
body{margin:0;background:var(--fondo);color:var(--tinta);font:18px/1.6 Georgia,"Times New Roman",serif}
main{max-width:760px;margin:0 auto;padding:48px 20px 64px}
h1{font-weight:400;font-style:italic;font-size:clamp(30px,6vw,48px);line-height:1.15;margin:0 0 20px}
p{margin:0 0 1em}
canvas{display:block;width:100%;height:440px;touch-action:none;cursor:grab;border-top:1px solid #33454f;border-bottom:1px solid #33454f;margin:28px 0 14px}
.controles{display:flex;flex-wrap:wrap;gap:12px 22px;align-items:center;font-size:16px}
button{font:inherit;background:none;color:var(--tinta);border:1px solid var(--ocre);border-radius:30px;padding:6px 20px;cursor:pointer}
button:hover,button:focus-visible{background:var(--ocre);color:var(--fondo)}
input{accent-color:var(--ocre);vertical-align:middle}
.ayuda{color:var(--suave);font-size:15px;margin-top:12px}
.anagrama{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:14px;color:var(--ocre);overflow-wrap:anywhere}
hr{border:0;width:60px;border-top:1px solid var(--ocre);margin:44px 0}
</style>
</head>
<body>
<main>
<h1>Como cuelga el hilo,<br>así se sostiene el arco.</h1>
<p>Esta es una de mis ideas favoritas. Soltá una cadena y busca sola una forma en la que cada eslabón solamente tira. Dala vuelta y tenés un arco en el que cada piedra solamente empuja. Probá.</p>

<canvas id="c" aria-label="Una cadena colgante que puede invertirse para formar un arco"></canvas>
<div class="controles">
  <button id="vuelta">Dar vuelta</button>
  <label>Largo <input id="largo" type="range" min="108" max="220" value="145"></label>
  <button id="limpiar">Sacar los pesos</button>
</div>
<p class="ayuda">Arrastrá los extremos. Tocá un eslabón para colgarle un peso (o para sacárselo), y mirá cómo el arco cambia para poder cargarlo.</p>

<hr>
<p>Robert Hooke se dio cuenta de esto y en 1675 lo publicó escondido, con las letras de la frase en latín puestas en orden alfabético:</p>
<p class="anagrama">abcccddeeeeefggiiiiiiiillmmmmnnnnnooprrsssttttttuuuuuuuux</p>
<p>Era una manera de decir “yo llegué primero” sin decir todavía a qué. La solución apareció después de su muerte: <em>ut pendet continuum flexile, sic stabit contiguum rigidum inversum</em>.</p>
<p>No tenía la ecuación de la curva; esa la encontraron en 1691 Leibniz, Huygens y Johann Bernoulli. No le hacía falta para usarla: la cadena la calcula. Más de dos siglos después, Gaudí colgó hilos con bolsitas de perdigones y miró la maqueta al revés para diseñar una iglesia.</p>
<p>Me gusta porque una pregunta difícil (¿qué forma debe tener esto para no caerse?) se contesta haciendo otra, fácil, y dándole la vuelta. Ojalá hoy te toque algún problema así.</p>
</main>
<script>
const c=document.getElementById('c'),g=c.getContext('2d'),largo=document.getElementById('largo'),boton=document.getElementById('vuelta');
const N=36,H=440;
let W=0,A,B,p=[],destino=1,k=1,agarrado=null,inicio=null;
const quieto=matchMedia('(prefers-reduced-motion: reduce)').matches;
function medir(){
  const nuevo=c.clientWidth,d=devicePixelRatio||1;
  c.width=nuevo*d;c.height=H*d;g.setTransform(d,0,0,d,0,0);
  if(!W){
    A={x:nuevo*.18,y:90};B={x:nuevo*.82,y:90};
    for(let i=0;i<=N;i++){
      const t=i/N,x=A.x+(B.x-A.x)*t,y=90+Math.sin(Math.PI*t)*210;
      p.push({x,y,px:x,py:y,peso:false});
    }
  }else{
    const s=nuevo/W;
    [A,B,...p].forEach(q=>{q.x*=s;if('px'in q)q.px*=s});
  }
  W=nuevo;
}
function simular(){
  const tramo=Math.hypot(B.x-A.x,B.y-A.y)*largo.value/100/N;
  for(const q of p){
    const vx=(q.x-q.px)*.94,vy=(q.y-q.py)*.94;
    q.px=q.x;q.py=q.y;q.x+=vx;q.y+=vy+.35;
  }
  for(let n=0;n<250;n++){
    Object.assign(p[0],{x:A.x,y:A.y});Object.assign(p[N],{x:B.x,y:B.y});
    for(let j=0;j<N;j++){
      const i=n%2?N-1-j:j,a=p[i],b=p[i+1];
      const dx=b.x-a.x,dy=b.y-a.y,d=Math.hypot(dx,dy)||1;
      const wa=i==0?0:a.peso?.18:1,wb=i+1==N?0:b.peso?.18:1;
      const f=(d-tramo)/d/(wa+wb||1);
      a.x+=dx*f*wa;a.y+=dy*f*wa;b.x-=dx*f*wb;b.y-=dy*f*wb;
    }
  }
}
const ver=y=>H/2+(y-H/2)*k;
function linea(x1,y1,x2,y2,color,ancho){
  g.strokeStyle=color;g.lineWidth=ancho;g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke();
}
function dibujar(){
  g.clearRect(0,0,W,H);
  const piedra=Math.max(0,-k);
  for(const e of [A,B]) linea(e.x-24,ver(e.y),e.x+24,ver(e.y),'#93a3ad',2);
  for(let i=0;i<N;i++){
    const a=p[i],b=p[i+1];
    if(piedra>0){
      g.globalAlpha=piedra;g.lineCap='butt';
      const dx=b.x-a.x,dy=ver(b.y)-ver(a.y);
      linea(a.x+dx*.06,ver(a.y)+dy*.06,a.x+dx*.94,ver(a.y)+dy*.94,i%2?'#c9b99a':'#b5a283',18);
      g.globalAlpha=1;
    }
    g.lineCap='round';
    linea(a.x,ver(a.y),b.x,ver(b.y),'#e0a458',3-2*piedra);
  }
  p.forEach(q=>{
    if(!q.peso)return;
    const y=ver(q.y);
    linea(q.x,y,q.x,y+28,'#93a3ad',1);
    g.fillStyle='#e9e2d0';g.beginPath();g.arc(q.x,y+36,9,0,7);g.fill();
  });
  g.fillStyle='#e9e2d0';
  for(const e of [A,B]){g.beginPath();g.arc(e.x,ver(e.y),8,0,7);g.fill()}
  g.fillStyle='#93a3ad';g.font='italic 15px Georgia,serif';g.textAlign='center';
  g.fillText(destino>0?'todo tira':'todo empuja',W/2,destino>0?H-16:26);
}
function punto(e){
  const r=c.getBoundingClientRect();
  return{x:e.clientX-r.left,y:H/2+(e.clientY-r.top-H/2)*destino};
}
c.onpointerdown=e=>{
  const m=punto(e);inicio=m;
  agarrado=[A,B].find(q=>Math.hypot(q.x-m.x,q.y-m.y)<24)||null;
  if(agarrado)c.setPointerCapture(e.pointerId);
};
c.onpointermove=e=>{
  if(!agarrado)return;
  const m=punto(e),otro=agarrado===A?B:A;
  const x=Math.max(10,Math.min(W-10,m.x));
  agarrado.x=agarrado===A?Math.min(x,otro.x-40):Math.max(x,otro.x+40);
  agarrado.y=Math.max(30,Math.min(200,m.y));
};
c.onpointerup=e=>{
  if(!agarrado&&inicio){
    const m=punto(e);
    if(Math.hypot(m.x-inicio.x,m.y-inicio.y)<10){
      let mejor=null,d=30;
      p.slice(1,N).forEach(q=>{const h=Math.hypot(q.x-m.x,q.y-m.y);if(h<d){d=h;mejor=q}});
      if(mejor)mejor.peso=!mejor.peso;
    }
  }
  agarrado=inicio=null;
};
c.onpointercancel=()=>agarrado=inicio=null;
boton.onclick=()=>{destino*=-1;boton.textContent=destino>0?'Dar vuelta':'Volver a colgar'};
document.getElementById('limpiar').onclick=()=>p.forEach(q=>q.peso=false);
addEventListener('resize',medir);
medir();
for(let i=0;i<150;i++)simular();
(function ciclo(){
  simular();
  k=quieto?destino:k+(destino-k)*.07;
  dibujar();
  requestAnimationFrame(ciclo);
})();
</script>
</body>
</html>
```

Qué: Una cadena que se puede estirar, cargar con pesos y dar vuelta para convertirla en un arco de piedra, con la historia del anagrama de Hooke y por qué me gusta esa idea.