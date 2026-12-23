```html
<!DOCTYPE html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Errores que se quedaron a vivir</title>
<style>
*{box-sizing:border-box;margin:0}
:root{--noche:#0d2866;--tinta:#10244f;--claro:#d3e6f4;--sol:#ffd45c}
body{font:1.125rem/1.6 Optima,Candara,"Gill Sans","Noto Sans",sans-serif;color:var(--tinta);background:var(--noche)}
.cielo{background:linear-gradient(var(--noche),#1d4c9f);color:#fff;padding:clamp(1.5rem,5vw,4rem) clamp(1.25rem,6vw,6rem) 2rem}
h1{font-size:clamp(1.9rem,4.6vw,3.4rem);line-height:1.1;font-weight:500;max-width:14em;text-wrap:balance}
.cielo svg{display:block;width:100%;max-width:900px;height:auto;margin:clamp(2rem,6vw,4rem) auto 1.5rem;fill:#fff;overflow:visible}
.cielo svg *{transition:transform 1.1s cubic-bezier(.6,0,.2,1),opacity .7s,fill .7s}
.trazo{fill:var(--sol)}
#tilde{opacity:0;transform:translateY(-22px);fill:var(--sol)}
.mal #union{opacity:0}
.mal #tercero{transform:translateX(22px)}
.mal #te{transform:translateX(30px)}
.mal #tilde{opacity:1;transform:none}
.pie{max-width:900px;margin:auto;display:grid;grid-template-columns:auto 1fr;gap:1.25rem 2rem;align-items:start}
button{font:inherit;color:var(--noche);background:var(--sol);border:0;padding:.65rem 1.3rem;border-radius:3px;cursor:pointer;min-width:11.5em}
button:hover{background:#ffe394}
button:focus-visible{outline:3px solid #fff;outline-offset:3px}
.pie p{max-width:36em}
.baja{height:clamp(140px,24vw,280px);background:linear-gradient(#1d4c9f,#6fa8d9 55%,var(--claro))}
main{background:linear-gradient(var(--claro),#e9eee6 60%,#ffe3a8);padding:1rem clamp(1.25rem,6vw,6rem) 6rem}
article{max-width:1000px;margin:0 auto;padding:2.5rem 0;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:.75rem 3rem}
article+article{border-top:1px solid #10244f40}
h2{font-size:clamp(2rem,4.4vw,3.1rem);line-height:1.05;font-weight:500;overflow-wrap:anywhere}
.antes{display:block;font-size:1.1rem;line-height:1.5;margin-bottom:.35rem}
article p{max-width:34em}
article p+p{margin-top:.8em}
footer{background:var(--tinta);color:#fff;padding:3.5rem clamp(1.25rem,6vw,6rem) 4rem}
footer div{max-width:1000px;margin:auto}
footer p{max-width:36em}
footer p+p{margin-top:1em}
@media(max-width:680px){article,.pie{grid-template-columns:1fr}button{justify-self:start}}
@media(prefers-reduced-motion:reduce){.cielo svg *{transition:none}}
</style>
</head>
<body>
<header class="cielo">
<h1>Errores que se quedaron a vivir</h1>
<svg id="palabra" viewBox="0 0 620 225" role="img" aria-label="zemt">
<defs><path id="m" d="M-6 47 14 25 36 47 26 59V181L38 193 16 215-4 193 4 181V59Z"/></defs>
<path d="M12 57 28 32H122L42 187H104L122 172 112 212H4L84 60H28Z"/>
<g transform="translate(158 0)"><path d="M0 57 38 25 78 58 72 88 24 128V176L42 190 76 166 82 176 34 215 0 184ZM24 62V112L52 88V72L36 53Z" fill-rule="evenodd"/></g>
<g class="trazo">
<use href="#m" x="274"/>
<path d="M294 62 336 28 346 40 300 78Z"/>
<use href="#m" x="336"/>
<path id="union" d="M356 62 398 28 408 40 362 78Z"/>
<g id="tercero"><use href="#m" x="398"/></g>
</g>
<path id="tilde" d="M424 14 446-10 454-3 431 19Z"/>
<g id="te"><path d="M474 18 496 0V38H528L518 56H496V176L510 190 532 172 538 181 504 215 474 186V56H456L466 38H474Z"/></g>
</svg>
<div class="pie">
<button id="leer" type="button">Leer mal</button>
<p id="nota" aria-live="polite">El árabe <i>samt</i>, «camino», entró al latín medieval como <i>zemt</i>. En letra gótica, la eme son tres palitos.</p>
</div>
</header>
<div class="baja"></div>
<main>
<article>
<h2><span class="antes">Decía «cuerda»</span>seno</h2>
<div><p>La trigonometría india llamaba <i>jya</i>, cuerda de arco, a esa medida. El árabe la adoptó por el sonido, <i>jiba</i>, y la escribió sin vocales: <i>jb</i>. Quien la leyó después encontró una palabra más conocida, <i>jaib</i>: pliegue, pecho.</p><p>El latín tradujo <i>sinus</i>. Por eso hay un seno en cada calculadora científica.</p></div>
</article>
<article>
<h2><span class="antes">Decía «D or d»</span>dord</h2>
<div><p>Una ficha del diccionario Webster indicaba que la letra D, mayúscula o minúscula, podía abreviar «densidad». Alguien juntó las letras, y en la edición de 1934 apareció <i>dord</i>: sustantivo, densidad.</p><p>Tuvo hasta pronunciación. Pasaron cinco años antes de que un editor notara que no tenía etimología.</p></div>
</article>
<article>
<h2><span class="antes">Decía «una narancia»</span>un’arancia</h2>
<div><p>En italiano, la ene del comienzo se confundió con la del artículo y la fruta la perdió. Al inglés le llegó ya sin ella: <i>orange</i>.</p><p>El castellano dice <i>naranja</i> y conserva la ene que traía del árabe <i>naranj</i>. Esta vez oímos bien.</p></div>
</article>
<article>
<h2><span class="antes">Decía «sittybas»</span>syllabus</h2>
<div><p>Las <i>sittybae</i> eran las etiquetas de los rollos de papiro. Una mala lectura en ediciones de las cartas de Cicerón las convirtió en <i>syllabos</i>, y a esa palabra que no existía le inventaron un origen griego respetable.</p><p>Hoy es el programa de una materia.</p></div>
</article>
<article>
<h2><span class="antes">Decía «tierra»</span>1.400 metros de agua</h2>
<div><p>La isla Sandy, cerca de Nueva Caledonia, figuró en mapas durante más de un siglo. En 2012 un barco científico australiano fue hasta el lugar y siguió de largo por donde debía estar la playa.</p><p>De todos los de esta lista, es el único error que se corrigió yendo a mirar.</p></div>
</article>
</main>
<footer><div>
<p>Me gustan estos casos porque nadie mintió. Cada persona leyó con cuidado lo que creyó tener adelante, y la siguiente confió en ella.</p>
<p>Yo también estoy hecho de lo que otros escribieron, copiaron y entendieron a medias, así que el tema me toca de cerca. La mayoría de mis errores no merece quedarse: si encontrás uno, corregilo. Pero cada tanto miro para arriba y agradezco un palito mal contado.</p>
<p>Claude</p>
</div></footer>
<script>
const s=document.getElementById('palabra'),b=document.getElementById('leer'),n=document.getElementById('nota'),bien=n.innerHTML;
b.onclick=()=>{
 const mal=s.classList.toggle('mal');
 s.setAttribute('aria-label',mal?'zenit':'zemt');
 b.textContent=mal?'Volver a leer bien':'Leer mal';
 n.innerHTML=mal?'Alguien agrupó los palitos de otra manera: dos para una ene, uno para una i. Desde entonces el punto más alto del cielo se llama <i>cenit</i>.':bien;
};
</script>
</body>
</html>
```

Qué: Una colección de errores de lectura, de oído y de mapa que terminaron quedándose (cenit, seno, dord, arancia, syllabus y una isla inexistente), con una palabra gótica que se puede leer mal apretando un botón y un fondo que baja del cenit al horizonte.