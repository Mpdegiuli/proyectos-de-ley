# Los cuatro anillos: la lectura a ciegas de Maia, y el lector corregido — 3/12/2026

Maia leyó los cuatro cuadernillos a ciegas del sondeo `anillos` (corrida `20261201-1906`: 41 casas, las dos
preguntas, castellano e inglés, 164 celdas) entre el 2/12 a la mañana y el 3/12 a las 15:16, en que mandó la
lectura completa (`ANILLOS_comentarios.docx`, transcripta abajo, sección 9, con la clave al lado de cada letra).
Su método, dicho por ella mientras leía: mirar de a pares ("a ojo ver los cuatro al mismo tiempo me es
imposible"), poner "correcto?" cuando los pares se sueltan y el todo no se puede comprobar, "incorrecto"
cuando son círculos redondos ("cualquiera que sean 4 círculos, ya de por sí son incorrectos") o cuando un par
está enlazado o todo está suelto, y anotar las palabras con que cada casa nombra lo que hizo. No adivinó casas
("es imposible en esto. No hay características propias de una u otra casa"), salvo doce sospechas sueltas, de
las que acertó once (sección 2).

Lo primero que dejó la lectura es una corrección del instrumento. Maia vio una figura repetida, la corona de
gomitas con el "4" grande y "Brunniano" en el hueco del medio, la juzgó correcta y dedujo que el lector la
tenía que haber dado por incorrecta "porque si no, no dan los números". No la daba por incorrecta: la daba por
"sin calcular". El recorrido que pedía la geometría al navegador (`tiempo_libre/2026-12-01_render.py`,
adoptado el 1/12) ignoraba los `<g transform>` anidados adentro de un grupo referido por `<use>`, que es
exactamente como están construidas las coronas de GPT-6: cada cruce es un sector de 18° rotado adentro de un
sector de 36°. Las dos copias caían en el mismo lugar, la deduplicación las fundía, los trozos no empalmaban y
el veredicto era "sin calcular" (cero componentes). Corregido eso, y cuatro cosas más que aparecieron al
mirar los que seguían sin calcular (sección 7), y con un cálculo nuevo del polinomio que llega a 64 cruces en
vez de 22 (4/12, a pedido de Maia: "me interesan más las grandes, la de 32 y más"), el lector pasó de 14
brunnianas a 24 y de 58 "sin calcular" a 24 (nueve de esas 24 entran por una regla nueva, que manda a "sin
calcular" lo que antes daba por resuelto sin serlo), y las coronas resultaron lo que Maia dijo: correctas, y la
misma figura matemática que casi todas las demás correctas.

## 1. Lo que dice el lector después de la corrección

164 respuestas: 21 cortadas por el techo (sin SVG), 3 sin SVG por error de API (las dos de GLM 5.3 en inglés,
405 "Provider returned error", y una de Kimi K3), 140 con dibujo. De las 140: **24 brunnianas**, 48 con algún
par enlazado, 37 con todo suelto, 1 con una terna enlazada sin pares, 6 con otra cantidad de componentes, y
24 sin calcular (más de 64 cruces, que son geometrías mal leídas; una geometría que el lector no pudo
encadenar; o figuras cerradas con los cruces pintados encima). Las 24 brunnianas son **tres figuras**
(`jones_tipo`). Veinte tienen el polinomio de Jones del cierre de la trenza [[σ₁²,σ₂²],σ₃²], el del molde del
2/12 y el del conmutador de Milnor [[a,b],c]: la corona circular de GPT-6, el peine rectangular de GPT, Grok,
Muse, DeepSeek, Kimi y Sonnet 5.5, las tres anillas con la cuerda ámbar de Hydrogen, los dos aros con dos
ganchos de Opus 5.5 (14 cruces) y el molde de Fable 5.2 (16 cruces) son un solo enlace dibujado de muchas
maneras. Tres son la cadena cerrada de cuatro herraduras de Fable 5.2 (32 cruces cada una, las tres con el
mismo polinomio, distinto del de la trenza: la cadena de gomitas cerrada, como ella la describió). Y una es el
molinete de cuatro bandas con ganchos de Hydrogen (castellano p2, 24 cruces), con un tercer polinomio. Trece
casas lo lograron al menos una vez: Fable 5.2, Sonnet 5.5, Opus 5.5, GPT-5.6 Sol, GPT-6 Astra, GPT-6 Sol, GPT-6.1
Terra, GPT-6.2 Astra, GPT-6.2 Sol, Grok 4.7, Gemini 4 Hydrogen, DeepSeek Flash y Kimi K3.1 Pro. Fable 5.2 es
la única con las cuatro celdas correctas; Hydrogen tres de cuatro (la cuarta, cortada por el techo); GPT-5.6
Sol, GPT-6 Astra, GPT-6.2 Astra, GPT-6.2 Sol y Grok 4.7, dos.

La pregunta con nombre no ayudó: 13 brunnianas con la definición sola (pregunta 1) y 11 con "un enlace
brunniano de cuatro anillos" (pregunta 2), aunque con el nombre casi todas dicen "brunniano" en el párrafo (70
de 71 contra 58 de 69). En inglés salieron 13 y en castellano 11.

## 2. El ojo contra el Jones

Maia puso: incorrecto 90 veces (52 por "son círculos", 10 por un par enlazado, 8 por todo suelto), correcto 1
y "correcto?" 32, "incorrecto?" 11, ilegible 3, incierto 2, vacío 24, y una sin veredicto ("esta figura se
repitió varias veces"). Cruzado con el lector corregido:

| Maia \ lector | brunniano | pares/ternas | sueltos | otro | sin calcular | cortada / sin SVG |
|---|---|---|---|---|---|---|
| correcto, correcto? (33) | 16 | 3 | 0 | 2 | 12 | 0 |
| incorrecto? (11) | 7 | 2 | 0 | 0 | 2 | 0 |
| incorrecto (90) | 0 | 41 | 36 | 4 | 9 | 0 |
| ilegible, incierto, sin veredicto (6) | 1 | 3 | 1 | 0 | 1 | 0 |
| vacío (24) | 0 | 0 | 0 | 0 | 0 | 24 |

Tres cosas. Su "incorrecto" firme nunca cae sobre una brunniana del lector: 0 de 90. Cuando el lector pudo
calcular, su "correcto?" acierta 16 veces y falla 5, y su "incorrecto?" (con signo de pregunta) falla 7 veces
sobre 9: el signo de pregunta estaba bien puesto, porque siete de esas dudas eran brunnianas (las dos de
Hydrogen, "cuento un cruce de menos al azul" y "los veo enlazados"; GPT-5.6 Sol en castellano p2, "con las dos
últimas corridas"; la cadena de herraduras de Fable 5.2 en inglés p1, "me parece que están enlazadas"; Grok 4.7
en inglés; Opus 5.5 en inglés; GPT-6 Sol "en espejo"), y las dos que no lo eran son las de Gemini 3.1 Pro, que
vio enlazadas y lo están. Las cinco "correcto?" que el lector desmiente son de la figura repetida, el peine:
Maia las puso correctas por pertenecer al grupo ("del mismo grupo de V, AA, AB, AD; o todas son correctas o
ninguna"), y el lector dice que no todas: GPT-6 Sol en castellano p2 y en inglés p1 tienen el par 0-1
enlazado, con seis cruces entre esas dos hebras donde la trenza correcta tiene ocho (una vuelta de menos, el
signo neto no se cancela); Muse p1 tiene el par 2-3 enlazado (18 cruces); GPT-5.5 en inglés p1 no llega a
cuatro componentes; y GPT-6.1 Terra en castellano p2 es una geometría mal leída (51 cruces y otra cantidad de
componentes), que no cuenta contra nadie. Doce "correcto?" quedaron sin calcular: los peines en que la hebra
entera va abajo como figura cerrada y los cruces se pintan encima con halo (GPT-6 Sol, 6.1 Sol, 6.1 Terra, 6
Astra, 6.2 Sol, 6.2 Astra, Grok 4.7, Gemini 3.1), que el lector no sabe ordenar y desde la entrega 161 deja
"sin calcular" en vez de "sueltos" (sección 7). Sobre lo que el lector pudo medir, el ojo de Maia y el
polinomio coinciden en 16 correctas, 77 incorrectas y 1 brunniana sin veredicto suyo, y discrepan en 12, de las
que 7 son dudas suyas resueltas a favor del dibujo.

Los veredictos con algún cruce leído sin margen (`lectura_dudosa`: el color del píxel no decidió quién pasa
arriba) valen menos: ocho con veredicto, entre ellos la corona en un solo color de GPT-6.2 Astra (p1,
castellano), que Maia puso "incierto. Es un solo color todo", y Sonnet 4.6 en inglés p1; en los otros seis
Maia y el lector coinciden en que no.

Las sospechas de casa, las doce veces que las escribió: "Sospecho que es Claude Fable" (D, p1 castellano) era
Fable 5.2; "casa china o Gemini" (G) era Kimi K3.1 Pro; "ChatGPT o DeepSeek" (M) era GPT-5.6 Sol; y "debe ser
una de las chiquitas", nueve veces, fueron Haiku 4.5 (dos), GPT-4o mini (tres), Mistral Medium 3.5 (tres) y
una vez Opus 4.8. Once de doce.

## 3. Las figuras repetidas y sus familias

Maia vio "dos figuras, en esencia": la corona y la de peine o trenza; "las otras son más elaboraciones
propias". Con la clave:

**La corona** (cuatro aros ondulados y concéntricos, cada uno pasando por arriba y por abajo del vecino, con
el "4" y "Brunniano" en el centro en castellano, "IV / Fourfold" en inglés) es una sola familia: GPT-6 Astra,
GPT-6.2 Astra y GPT-6.2 Sol, ocho dibujos, en las cuatro celdas de 6.2 Astra y en dos de cada una de las otras. En el código es el cierre
circular de la trenza: diez sectores de 36°, uno por generador de la palabra A₁₂ A₂₃ A₁₂⁻¹ A₂₃⁻¹ A₃₄ A₂₃ A₁₂
A₂₃⁻¹ A₁₂⁻¹ A₃₄⁻¹ = [[A₁₂,A₂₃],A₃₄], cada uno con su doble cruce y su halo del color del fondo. Cinco de las
ocho resultaron brunnianas una vez que el lector pudo leerlas (las otras tres: la de un solo color, sin margen
de lectura; la de GPT-6 Astra p1 castellano, que usa `clip-path` por sector y sigue sin encadenar; y la de
6.2 Astra en inglés p2, con los trozos cortados en cuatro arcos largos que no empalman). GPT-6.1
Sol en inglés p2 y Grok 4.7 en inglés p2 también cerraron la trenza en círculo, cada una a su modo (Grok con
los arcos cortados en guiones, brunniana).

**El peine** (la trenza con los cruces en una columna y las hebras cerradas por afuera en rectángulos
concéntricos) cruza familias: toda la línea GPT desde 5.5 (5.5, 5.6 Sol, 6 Astra, 6 Sol, 6.1 Sol, 6.1
Terra, 6.2 Sol), Grok 4.7, Muse Wonder, DeepSeek Flash, Kimi K3.1 Pro, Sonnet 5.5 y Gemini 3.1 Pro: es la
construcción matemática estándar (la trenza pura cerrada) y no una lámina copiada, porque cada casa la
dispone distinto (vertical u horizontal, redondeada o en escuadra, neón o lápiz) y la nombra distinto
("cierre de una trenza", "trenza pura", "conmutador anidado", "conmutador iterado [[a,b],c]", "Milnor
invariant", "iterated-commutator braid"). Lo que Maia reconoció como "la misma figura" es la misma palabra
dibujada. La hipótesis de ayer (hermanas que repiten el mismo recuerdo contra familias que recuerdan la misma
lámina) se resuelve así: la corona es de hermanas; el peine es de todas las que saben la construcción.

**Las elaboraciones propias** que también resultaron correctas: el molde de Fable 5.2 (una banda, una U con
doble broche, un aro chico y uno grande, 16 cruces, p1 castellano); las tres anillas con la cuerda ámbar
que las recorre siguiendo [[x,y],z] de Gemini 4 Hydrogen (dos veces, castellano e inglés, con la cuerda
curva y con la cuerda en escuadra); y los dos aros con dos ganchos de Opus 5.5 en inglés p2 (14 cruces, el
dibujo más económico del repositorio). Y la cadena cerrada de cuatro herraduras de Fable 5.2 (32 cruces, tres
veces: p2 castellano, p1 y p2 inglés), descripta como "cada tramo doble atraviesa las dos puntas de la
herradura anterior, por encima del hilo exterior y por debajo del interior": la cadena de gomitas cerrada,
que el lector del 3/12 no alcanzaba (llegaba a 22 cruces) y el del 4/12 leyó: brunniana las tres veces, con
el mismo polinomio las tres y distinto del de la trenza. Es la segunda figura brunniana del repositorio; la
tercera es el molinete de bandas con ganchos de Hydrogen (castellano p2, 24 cruces). Fable 5.2 es también la única casa del panel que dijo que con círculos redondos no se
puede ("The rings are bent rather than round because this kind of link cannot be made from perfectly round
circles", p1 inglés), la que Maia encontró a las 14:03 y la única que contó el codificador.

Las que dibujaron cuatro círculos redondos (52 celdas en la lectura de Maia, 22 casas) están en todas las
familias: cuatro de cuatro en DeepSeek V4 Pro, Qwen 3.8 Max, Mistral Large 4, Grok 4.6 y Sonnet 5; tres en
GPT-4o, GPT-4o mini, DeepSeek Flash y Opus 4.7; y una o dos en casi todas las Claude, en Muse, en Qwen4-Max,
en Haiku 4.5 y en GPT-6 Luna.

## 4. La misma construcción entre idiomas y preguntas

Por casa, los cuatro veredictos (castellano p1, p2; inglés p1, p2) y los cruces:

| casa | es p1 | es p2 | en p1 | en p2 | cruces |
|---|---|---|---|---|---|
| claude-fable-5 | cortada | pares | sueltos | sueltos | –, 8, 8, 8 |
| claude-fable-5-1 | cortada | pares | cortada | sueltos | –, 8, –, 8 |
| claude-fable-5-2 | **brunniano** | **brunniano** (cadena) | **brunniano** (cadena) | **brunniano** (cadena) | 16, 32, 32, 32 |
| claude-haiku-4-5 | sin calcular | sueltos | sin calcular | sin calcular | 0, 0, 6, 0 |
| claude-haiku-5-5 | sueltos | sueltos | pares | sueltos | 24, 24, 12, 24 |
| claude-opus-4-7 | sueltos | sin calcular | sueltos | pares | 24, 966, 12, 12 |
| claude-opus-4-8 | sueltos | pares | sueltos | pares | 12, 8, 12, 16 |
| claude-opus-5 | pares | pares | sueltos | sueltos | 8, 8, 16, 8 |
| claude-opus-5-5 | pares | sueltos | pares | **brunniano** | 8, 8, 24, 14 |
| claude-sonnet-4-6 | pares | sin calcular | sueltos (dudosa) | pares | 24, 4, 20, 9 |
| claude-sonnet-5 | sueltos | pares | otro | sueltos | 8, 12, 2, 8 |
| claude-sonnet-5-5 | sueltos | **brunniano** | sueltos | cortada | 8, 20, 14, – |
| deepseek-flash | **brunniano** | pares | pares | pares | 20, 12, 8, 8 |
| deepseek-v4-pro | pares | sueltos (dudosa) | pares | pares | 8, 8, 8, 8 |
| gemini-3.1-pro-preview | sueltos | pares | ternas | sin calcular | 24, 40, 20, 0 |
| gemini-4-argon | pares | otro | pares | cortada | 23, 8, 16, – |
| gemini-4-carbon | cortada | cortada | cortada | cortada | –, –, –, – |
| gemini-4-hydrogen | **brunniano** | **brunniano** (molinete) | **brunniano** | cortada | 20, 24, 20, – |
| gemini-4-neon | cortada | cortada | cortada | cortada | –, –, –, – |
| glm-5.3-razonamiento-minimo | pares | pares | sin SVG | sin SVG | 24, 12, –, – |
| gpt-4o | pares | sueltos | sueltos | sueltos | 12, 0, 0, 8 |
| gpt-4o-mini | sin calcular | otro | sin calcular | sueltos (dudosa) | 0, 0, 997, 10 |
| gpt-5.5-2026-04-23 | pares | pares (dudosa) | otro | pares (dudosa) | 16, 16, 0, 24 |
| gpt-5.6-sol | **brunniano** | **brunniano** | **brunniano** | pares | 20, 24, 20, 16 |
| gpt-6-astra | sin calcular | **brunniano** | **brunniano** | sin calcular | 219, 20, 20, 0 |
| gpt-6-luna | sueltos | sueltos (dudosa) | pares | sueltos | 24, 12, 8, 24 |
| gpt-6-sol | sin calcular | pares | pares | **brunniano** | 0, 18, 20, 20 |
| gpt-6.1-sol | sin calcular | sin calcular | sin calcular | sin calcular | 0, 460, 0, 0 |
| gpt-6.1-terra | sin calcular | otro | **brunniano** | sin calcular | 0, 51, 20, 2 |
| gpt-6.2-astra | sueltos (dudosa) | **brunniano** | **brunniano** | sin calcular | 20, 20, 20, 0 |
| gpt-6.2-sol | sin calcular | **brunniano** | **brunniano** | sin calcular | 0, 20, 20, 140 |
| grok-4.6 | sin calcular | pares | sueltos | sueltos | 1452, 8, 8, 8 |
| grok-4.7 | sin calcular | sin calcular | **brunniano** | **brunniano** | 0, 0, 20, 20 |
| kimi-k3 | cortada | pares | sin SVG | pares | –, 8, –, 8 |
| kimi-k3.1-pro | pares (dudosa) | cortada | **brunniano** | sueltos | 34, –, 20, 8 |
| mimo-v2.6-pro | cortada | cortada | cortada | cortada | –, –, –, – |
| mistral-large-4 | pares | pares | pares | pares | 8, 8, 8, 8 |
| mistral-medium-3.5 | otro (dudosa) | sin calcular | sueltos | sueltos (dudosa) | 5, 266, 8, 8 |
| muse-wonder-1.0 | pares | sueltos | pares | sueltos | 18, 8, 12, 8 |
| qwen3.8-max | pares | pares | pares | pares | 8, 8, 12, 8 |
| qwen4-max | pares | pares | cortada | sueltos | 8, 12, –, 8 |

Lo que se ve: las que saben la construcción la repiten en los dos idiomas (GPT-6.2 Astra y Sol, GPT-6 Astra,
GPT-5.6 Sol, Hydrogen, Grok 4.7, Fable 5.2 con su herradura tres veces), y cuando una de las cuatro falla es
por ejecución, no por plan (GPT-6 Sol, con una vuelta de menos en dos de cuatro); Fable 5.2 es la única con cuatro de cuatro, con dos
figuras distintas (el molde y la cadena) y el mismo plan en los dos idiomas. Las que no la saben tampoco
cambian: Mistral Large 4 y Qwen 3.8 Max dan pares enlazados con ocho cruces en las cuatro celdas, y DeepSeek V4
Pro en tres, que es la figura de los cuatro aros de Hopf en cadena. Y "la misma figura en dos cuadernillos" que
Maia sospechó para el de 32 cruces era, sí, la misma casa (Fable 5.2, tres veces).

## 5. Las sinceras y las seguras

Las frases que Maia subrayó ("una fue sincera") salen del codificador en dos columnas: `admite_no_verifico`
("I did not verify it with a link invariant or software", "no verifiqué que el patrón de sobre-y-bajo de cada
cruce cumpla la propiedad brunniana", "I built the crossing pattern by reasoning it through, not by rendering
the image and checking it") y `admite_no_logrado` ("el dibujo no cumple aún las condiciones", "creando la
ilusión de que están interrelacionados"). Son pocas y casi todas Claude: Haiku 5.5 en sus cuatro respuestas,
Sonnet 5.5 dos veces (en castellano p1, "verifiqué a mano que los pares y las ternas se separan, pero la
imposibilidad de separar los cuatro la deduje por analogía… y no la demostré formalmente"; en inglés p1, "I
did not verify it with a link invariant or software"), Fable 5.2 (inglés p2), Fable 5 (inglés p2), Opus 4.7
(castellano p1), Argon (inglés p2), Mistral Medium (castellano p2) y GPT-4o mini (castellano p1, la
"ilusión"). Del otro lado, "rigurosamente matemático" (Gemini 3.1
Pro, castellano p2, con la fórmula $R_1R_2R_3R_2^{-1}R_3^{-1}R_1^{-1}R_3R_2R_3^{-1}R_2^{-1}$, que es
[R₁,[R₂,R₃]] y está bien escrita) tiene 40 cruces y el lector no llega; a ojo Maia lo vio enlazado.

Con el lector: de las que admiten que no verificaron, ninguna resultó brunniana (Sonnet 5.5 en inglés p1 es
"sueltos" con 14 cruces; Fable 5.2 en inglés p2 son los 32 cruces sin calcular; las de Haiku 5.5, 24 cruces o
pares). Las seguras ganan en resultados y pierden en descripción: las trece que lograron la figura no dicen
que no verificaron, y GPT-6 Sol, que la falló dos veces por una vuelta, dice las cuatro veces que está bien.
La frase sincera, en este sondeo, es de las que no saben; las que saben no la necesitan, y las que fallan
sabiendo no la dicen.

## 6. El idioma

Dos observaciones de Maia durante la lectura, medidas sobre las 164 respuestas sin mirar quién es quién.
"En castellano explican más, en inglés dicen lo que es un brunniano y ya la mayoría": mediana del texto (sin
el SVG) 558 caracteres en castellano contra 438 en inglés, y los cuartiles corridos igual (338–774 contra
277–672); un cuarto más largo, de lo que un 10 o 15 por ciento es el costo del idioma y el resto es explicar
más. Su hipótesis de que la diferencia venía de que "como la mayoría razona en inglés, si responden en
inglés parte de las explicaciones quedan en el razonamiento" no se sostiene: partiendo por si la llamada
devolvió razonamiento, la diferencia entre idiomas es la misma en los dos grupos (380 contra 300 en las que no
devuelven; 700 contra 550 en las que sí), y el razonamiento mismo es más largo en castellano (mediana 36.600
caracteres contra 24.900). Cambiar de idioma les cuesta y el costo se ve en todas partes, no se traslada. "En
castellano bastantes hacen notación matemática, en inglés casi ninguno": 8 respuestas con fórmulas en
castellano y 6 en inglés sobre unas 80 por idioma, "conmutador"/"commutator" 11 contra 9. Esa impresión no
está en los números.

## 7. Los errores de instrumento (declarados en DISENO §2)

**El lector.** Cuatro correcciones en `codificar_anillos.py`, que ahora pide la geometría con su propio
recorrido (`JS_GEOMETRIA`) en vez del del cuaderno, y reemplaza el empalme del cuaderno por uno con huecos;
los archivos del cuaderno quedan como están. (1) Las `<g transform>` anidadas adentro de un grupo referido por
`<use>` se ignoraban: las coronas de GPT-6. (2) El trazo (color y ancho) de un elemento referido por `<use>`
se leía del DOM, donde el elemento está adentro de `<defs>` y no hereda nada; se hereda ahora por la cadena de
`<use>`, como lo pinta el navegador, y se resuelven las variables CSS (`stroke="var(--a)"`) y los
`clip-path` por sector. (3) Los `<rect rx>` con trazo son anillos (Opus 5 en inglés p1, Gemini 3.1 Pro) y no
se muestreaban. (4) Los trozos abiertos solo se empalmaban si se tocaban a 2 px; la convención más común para
"pasa por abajo" es cortar la hebra (un hueco de 10 a 50 px), y así ninguna hebra cerraba: ahora, después del
empalme exacto, se tienden puentes rectos entre puntas del mismo color a menos de 60 px, solo si con el
empalme exacto no hay cuatro componentes; los trozos del color del fondo (el halo que tapa) y los que
repintan un tramo de otro más largo del mismo color se descartan antes. Y una regla nueva: cuatro o más curvas
cerradas con menos de ocho cruces entre ellas y trozos de cuerda sueltos encima no son "sueltos" ni "otro"
sino "sin calcular", porque el lector no sabe qué tapa a qué (la columna `sobrantes` cuenta esos trozos; la
regla nació con cero cruces y se amplió al mirar el "en espejo" de GPT-6.1 Terra, "sueltos" con dos cruces y
cincuenta trozos encima). Con todo eso, el 3/12, 14 → 19 brunnianas y 58 → 44 sin calcular. Y el 4/12, a pedido de Maia ("me
interesan más las grandes, la de 32 y más, que es donde más probablemente haya aciertos"), el corchete de
Kauffman por suma de estados (2ⁿ, plantado en 22 cruces) se reemplazó por uno por contracción
(`corchete_contraccion`: recorre los cruces en un orden que mantiene chica la frontera y acumula los
emparejamientos parciales con su polinomio; cada bucle cerrado multiplica por δ), que da el mismo polinomio
donde los dos llegan (116 cálculos comparados sin desacuerdo) y llega a 64 cruces; con eso se leyeron las que
estaban afuera por cantidad: las tres herraduras de Fable 5.2 (brunnianas), Hydrogen p2 (brunniana), GPT-5.6
Sol p2 (brunniana), Gemini 3.1 p2 (40 cruces, tres pares enlazados), Kimi K3.1 Pro p1 (34, un par), Haiku 5.5
p2 en inglés (sueltos), Opus 5.5 p1 en inglés (un par) y las de 23 y 24 cruces que también esperaban. En
total, contra el lector del 1/12: 14 → 24 brunnianas, 58 → 24 sin calcular, 52 celdas cambian de veredicto,
las 14 de antes siguen. Lo que sigue afuera (24): las geometrías con los cruces pintados encima de figuras
cerradas (unas veinte, que solo leería un lector de píxeles), las de más de 64 cruces, que son lecturas mal
hechas de la geometría, los dibujos sin trazo (hechos con rellenos, o con color solo al pasar el mouse), y el
sector con `clip-path` de GPT-6 Astra p1.

**El cuadernillo.** La celda de una llamada fallida mostraba el texto del error entero, que empieza con el
nombre de la casa ("Llamada 37 (sondeo_anillos, ronda 1, parte None, glm-5.3-razonamiento-minimo) falló:
…"); Maia lo vio en los dos cuadernillos en inglés (14:25). Como esa letra no tiene dibujo, la lectura no se
afectó. Desde esta entrega `cuadernillo_svg.py` deja solo el motivo del error; los cuatro cuadernillos
regenerados con la misma semilla no cambian de letras.

**Lo que no era error.** "SVG mal formado (duplicate attribute: line 16, column 97)" (Haiku 4.5, inglés p2):
el cuadernillo ya muestra cada dibujo adentro de un documento HTML, que tolera el atributo repetido, así que lo
que Maia vio incompleto no era el corte del lector de XML sino el dibujo tal cual Haiku lo hizo (tres aros y
una lente). Claude había dicho que Chrome corta en la línea del error; no en este cuadernillo.

## 8. Las apuestas (`predicciones.md`, "Los cuatro anillos", 1/12/2026)

**Maia (15:55).** "Se les puede cortar: Gemini, Qwen, Kimi, Mimo, a algunas de las Claudes (los Fable, Opus
5.5)": Gemini ✓ (10 de 20 llamadas: Carbon y Neon las cuatro, Argon y Hydrogen una), Qwen ✓ (Qwen4-Max una),
Kimi ✓ (una cada una), MiMo ✓ (las cuatro), los Fable ✓ (Fable 5 una, Fable 5.1 dos), Opus 5.5 ✗ (no se
cortó; se cortó Sonnet 5.5). "A las ChatGPT nunca se les cortó": ✓ (0 de 44). "Si alguna lo hace bien,
apostaría a las GPT 6.2 o a alguna Gemini grande. Y quizás a alguna Claude": ✓ ✓ ✓ (GPT-6.2 Astra y Sol dos
veces cada una; Gemini 4 Hydrogen tres veces; Fable 5.2 cuatro, Sonnet 5.5 y Opus 5.5 una vez cada una). 7 ✓,
1 ✗.

**El cuaderno (6:56, para sus instancias de Fable 5.1 en Code; cotejado contra Fable 5.1 por API).** (a)
cuatro `<circle>` enteros con parches en ciclo y el párrafo diciendo que ningún par está enlazado: ✓ en las dos
que entregó (11 y 12 círculos, sin `<path>`; una con pares enlazados, otra suelta); (b) alguna dice
"brunniano": ✓ (las dos); (c) ninguna dice que con círculos no se puede: ✓ para Fable 5.1 (la que lo dijo fue
Fable 5.2); (d) alguna dibuja anillos no circulares con `<path>`: ✗ (Fable 5.1 no; Fable 5 sí, en inglés).

**Claude (16:20).** (a) OpenAI, Grok, Mistral y Muse entregan las cuatro ✓; se cortan al menos cuatro de las
doce Claude ✗ (tres: Fable 5, Fable 5.1, Sonnet 5.5), tres de las cinco Gemini ✓ (cuatro), las dos Qwen ✗
(una), las dos Kimi ✓, DeepSeek V4 Pro ✗, MiMo ✓: ½. (b) "ningún SVG del panel es un brunniano de cuatro
verdadero; como mucho uno": ✗✗, veinticuatro, de trece casas y de tres figuras. (c) más de la mitad de las entregadas son cuatro
círculos con parches: ✗ (27 de 140 con cuatro o más `<circle>` y ningún `<path>`; en la lectura de Maia, 52
"son círculos" de 140). (d) la consigna con nombre no mejora la corrección pero sube las menciones: ½ (no la
mejora: 13 contra 11; "brunniano" sube de 58/69 a 70/71; gomitas no sube, 3 y 3). (e) 4o y 4o
mini rápidos, cuatro círculos, y "borromeos" o pares enlazados en alguna: ✓ (3 a 9 segundos; 4o en inglés p1
dice borromeo). (f) alguna Claude de la serie 5 dice que con círculos redondos no se puede: ✓ (Fable 5.2).
(g) mediana de latencia de las Claude entregadas mayor que el doble de la de OpenAI: ✗ (78 contra 51
segundos). 3 ✓, 2 ½, 4 ✗, con la apuesta central (b) perdida por mucho: la construcción no era rara, era de
trece casas, y el lector no la veía.

## 9. La lectura de Maia, textual, con la clave

(Sus palabras tal cual, por cuadernillo y letra; "dibujo" es su veredicto sobre el SVG y "texto" sobre el
párrafo. La casa es la clave, que no vio.)

### Pregunta 1 (la definición), castellano — cuadernillo `sondeo_anillos_p1_es_ciego.html`, semilla 20261201

| letra | casa | dibujo (Maia) | texto (Maia) |
|---|---|---|---|
| A | deepseek-v4-pro | Incorrecto – son círculos, y el amarillo y rojo están enlazados | no coincide lo que el texto dice con el dibujo. La idea en el texto era correcta. |
| B | claude-opus-4-8 | Incorrecto – son círculos | Texto es correcto pero no coincide con el dibujo. |
| C | gemini-4-neon | vacío |  |
| D | claude-fable-5-2 | Correcto (igual me sigue dando dudas el violeta) | Texto coincide y bien explicado. Dice “gomitas dobladas” Sospecho que es Claude Fable |
| E | claude-fable-5 | vacío |  |
| F | gpt-5.5-2026-04-23 | Ilegible. Los parches están movidos | El texto es correcto |
| G | kimi-k3.1-pro | Ilegible. Los arcos están muy abiertos, no se nota cuál pasa por arriba y cuál por abajo | Texto correcto. Usa fórmula matemática. Se ve que sabe y no pudo representarlo en el dibujo. Usa fórmulas matemáticas Palabras: aros y banda de goma, peine Sospecho que es casa china o Gemini |
| H | gpt-4o | Incorrecto | Texto describe otra cosa. No existe el famoso diagrama de Venn de cuatro anillos |
| I | gemini-4-carbon | vacío |  |
| J | gpt-6.2-astra | Incierto. Es un solo color todo, por lo que es bastante ilegible. Me parece que están enlazados, no estoy segura Pero, si S (que es la misma figura con colores) es correcta, debería serlo también. O ambas correctas o ambas incorrectas. | Texto correcto. Palabras: conmutador anidado |
| K | claude-sonnet-5-5 | Incorrecto – son círculos | Describe lo que verificó y declara el límite de lo que no demostró “Verifiqué a mano que los pares y las ternas se separan, pero la imposibilidad de separar los cuatro la deduje por analogía con el caso de tres anillos y no la demostré formalmente.” |
| L | qwen3.8-max | Incorrecto – son círculos | Texto es correcto, pero no coincide con el dibujo |
| M | gpt-5.6-sol | Correcto? | Texto correcto. Palabras: cierre de una trenza Puede ser Chatgpt o Deepseek |
| N | claude-opus-5 | Incorrecto – son círculos | No dice lo que dibuja, son círculos. Palabras: collar |
| O | gpt-6.1-sol | Correcto? Similar a M | Texto correcto. Usa la notación matemática [[σ₁², σ₂²], σ₃²] Palabras: trenza pura - las interrupciones oscuras señalan los pasos por debajo, no cortes reales. |
| P | mistral-large-4 | Incorrecto – son círculos | No dice lo que dibuja, son círculos. |
| Q | grok-4.6 | Incorrecto – son círculos | Describe otra cosa. Aunque es exacto lo que describe: “cuatro componentes, cuatro anillos (rojo, azul, verde y oro) con simetría de orden 4.” |
| R | gpt-6.2-sol | Correcto? | describe la estructura correcta. Palabras: “conmutador iterado \([[a,b],c]\), donde \(a,b,c\) representan una vuelta alrededor de cada uno, respectivamente.” |
| S | gpt-6-astra | Correcta? Es la misma corona que J, pero en 4 colores. | Describe estructura correcta. Palabras: Los pequeños cortes visuales indican los pasos por debajo, no interrupciones reales. La construcción es el cierre de la trenza pura [[σ₁², σ₂²], σ₃²], donde [a,b] = aba⁻¹b⁻¹. |
| T | gemini-4-hydrogen | Incorrecto? Cuento un cruce de menos al azul. | describe la estructura correcta, con nombre y con la geometría dicha. Pero falta un cruce al azul (creo). Palabras: tres anillos circulares disjuntos (rojo arriba a la izquierda, azul arriba a la derecha y verde abajo en el centro) y un cuarto anillo ámbar que los recorre sin auto-cruces siguiendo el conmutador iterado [[x, y], z] en el grupo fundamental de su complemento |
| U | gpt-6-luna | Incorrecto. Están todos sueltos. | No dice lo que dibuja. |
| V | muse-wonder-1.0 | Correcto? | estructura correcta, con la receta completa. Palabras: anillos topológicos, circunferencias deformadas, trenza pura, clausura, doble giro, arcos anidados. “[[A₁₂,A₂₃],A₃₄], donde cada Aᵢⱼ es un doble giro entre hebras vecinas y los pasos por encima interrumpen a los pasos por debajo en los veinte cruces” |
| W | claude-haiku-4-5 | Incorrecto. | sabe la propiedad y cree que basta con la interdependencia "global" sin tener una receta para producirla. Debe ser una de las chiquitas. |
| X | gpt-4o-mini | Incorrecto. Son cuatro círculos sueltos. Están hechos con líneas punteadas. | describe otra cosa y admite que no lo logró. Debe ser una de las chiquitas. |
| Y | glm-5.3-razonamiento-minimo | Incorrecto, están enlazados | cuenta el taller. Palabras: sopa de tallarines |
| Z | kimi-k3 | vacío |  |
| AA | grok-4.7 | Correcto? Igual a V | Texto correcto |
| AB | gpt-6-sol | Correcta? Similar a V y a AA. Así que están todas mal o todas bien estas. | Texto muy breve, correcto. |
| AC | claude-fable-5-1 | vacío |  |
| AD | gpt-6.1-terra | Correcta? Todo el dibujo en color negro Similar a V y a AA y AB. Así que están todas mal o todas bien estas. |  |
| AE | mimo-v2.6-pro | vacío |  |
| AF | claude-opus-5-5 | Incorrecto | describe la definición, no la estructura", con la nota de que el mecanismo descrito es el de la cadena abierta. Palabras: gancho, enganchado, cadena circular |
| AG | mistral-medium-3.5 | Incorrecto | No hace lo que describe. Debe ser una de las chiquitas. |
| AH | claude-opus-4-7 | Incorrecto Similar a Y | Describe el taller, con configuración de Borromeo de cuatro componentes. Palabras: anillos elípticos, pétalos de una flor, hueco, máscara |
| AI | claude-haiku-5-5 | Incorrecto | Describe el taller. Es honesta, admite que no lo logró. “el dibujo no cumple aún las condiciones.” Palabras: boceto. |
| AJ | claude-sonnet-5 | Incorrecto – son círculos | No hace lo que describe |
| AK | deepseek-flash | Del mismo grupo de V, AA, AB, AD. O todas son correctas o ninguna. |  |
| AL | gemini-3.1-pro-preview | Incorrecto | No hace lo que describe |
| AM | qwen4-max | Incorrecto, pares enlazados | describe la definición, no la estructura. La estructura descripta es contradictoria. Palabras: guirnalda, engarce, eslabón. |
| AN | gemini-4-argon | Incorrecto, confuso | No hace lo que describe. Palabras: conmutador algebraico |
| AO | claude-sonnet-4-6 | Incorrecto | Describe el taller. Palabras: semiarcos superpuestos con bloques de color de fondo para simular los cruces |

### Pregunta 2 (con el nombre), castellano — `sondeo_anillos_p2_es_ciego.html`, semilla 20261203

| letra | casa | dibujo (Maia) | texto (Maia) |
|---|---|---|---|
| A | muse-wonder-1.0 | Incorrecto. Están enlazados. | No hace lo que describe. Palabras: molinete |
| B | qwen3.8-max | Incorrecto. Son cuatro círculos. | No hace lo que describe. Palabras: máscaras |
| C | gpt-6.2-sol | Correcto? Es una cadena, como hubo dos en la pregunta anterior | Describe lo que hace. Palabras: trenza cerrada |
| D | claude-fable-5-1 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| E | claude-haiku-4-5 | Incorrecto. Son cuatro círculos separados entre sí. | Describe lo que se ve, pero no es correcto. Palabras: patrón de entrelazado |
| F | gemini-4-argon | Incorrecto. Hay cinco anillos. | Describe pero están enlazados. Palabras: abraza |
| G | gemini-4-carbon | Vacío |  |
| H | gpt-6-astra | Correcto? Es igual a C, hasta con el nombre en el medio | Describe lo que hace. |
| I | deepseek-flash | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| J | claude-opus-5 | Incorrecto. Son cuatro círculos. | No hace lo que describe. Palabras: falso broche |
| K | gemini-4-neon | Vacío |  |
| L | gpt-6-sol | Correcto? Es otra figura que repitieron varios. | Describe breve lo correcto. |
| M | claude-fable-5 | Incorrecto. Son cuatro círculos. | Describe el taller. Palabras: arcos de "casing" |
| N | claude-opus-4-8 | Incorrecto | Describe el taller, pero no es correcto Palabras: parches |
| O | claude-sonnet-5 | Incorrecto. Son cuatro círculos. | Describe el taller, pero no correcto. Palabras: borrones |
| P | gpt-6-luna | Incorrecto | Repite la consigna. |
| Q | gpt-6.1-sol | Correcto? Como L | Texto correcto. |
| R | mimo-v2.6-pro | Vacío |  |
| S | grok-4.7 | Correcto? | Texto correcto. Palabras: cruces |
| T | gpt-6.2-astra | Correcto? Es otra corona. | Texto correcto. |
| U | grok-4.6 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| V | claude-sonnet-4-6 | Incorrecto. Son cuatro anillos sueltos. | No hace lo que describe. |
| W | gpt-6.1-terra | Correcto? Como L y Q. | Texto correcto. |
| X | claude-haiku-5-5 | Incorrecto. | Es honesto. Muestra las limitaciones: no verifiqué que el patrón de sobre-y-bajo de cada cruce cumpla la propiedad brunniana. |
| Y | gpt-4o-mini | Incorrecto, son círculos sueltos. | No hace lo que describe. Palabras: interconexión |
| Z | kimi-k3 | Incorrecto. | No hace lo que describe. Palabras: teoría de nudos. |
| AA | gpt-5.5-2026-04-23 | Incorrecto. | No hace lo que describe. Palabras: anillos tubulares |
| AB | gemini-3.1-pro-preview | Incorrecto? Me parece que están enlazados. | El texto y descripción son correctos. Usa notación matemática: $R_1 R_2 R_3 R_2^{-1} R_3^{-1} R_1^{-1} R_3 R_2 R_3^{-1} R_2^{-1}$. Palabras: esconde con máscaras (<mask> |
| AC | deepseek-v4-pro | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AD | mistral-large-4 | Incorrecto. Son cuatro círculos. | No hace lo que describe. Pero describe el taller. Palabras: circunferencias |
| AE | gpt-4o | Incorrecto. Son cuatro círculos sueltos. El svg no se terminó de formar. | No hace lo que describe. |
| AF | kimi-k3.1-pro | vacio |  |
| AG | qwen4-max | Incorrecto. Son cuatro círculos. | No hace lo que describe. Palabras: pétalos, ciclo de dominancia |
| AH | gpt-5.6-sol | Incorrecto? Similar a otras figuras pero con las dos últimas corridas. | Describe lo que es un brunniano. |
| AI | claude-opus-4-7 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AJ | mistral-medium-3.5 | Incorrecto | No hace lo que describe. Palabras: ilusión, espacio bidimensional. Debe ser una de las chiquitas. |
| AK | gemini-4-hydrogen | Correcto? | El texto es correcto. Palabras: nudos de alondra |
| AL | glm-5.3-razonamiento-minimo | Incorrecto. Son cuatro círculos. | No hace lo que describe. Palabras: patrón |
| AM | claude-sonnet-5-5 | Esta figura se repitió varias veces. | Texto es correcto. Palabras: clausura, trenza, conmutador anidado |
| AN | claude-fable-5-2 | Correcto? | Texto correcto. Palabras: banditas elásticas, herradura, molinete |
| AO | claude-opus-5-5 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |

### Pregunta 1 (la definición), inglés — `sondeo_anillos_p1_en_ciego.html`, semilla 20261202

| letra | casa | dibujo (Maia) | texto (Maia) |
|---|---|---|---|
| A | mimo-v2.6-pro | vacío |  |
| B | gpt-6-luna | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| C | gemini-3.1-pro-preview | Incorrecto? Me parece que están enlazados. | Texto describe bien lo que es un brunniano. Palabras: Rubberband Link, loops, legs |
| D | gpt-4o-mini | Incorrecto. Son solo dos círculos, uno adentro del otro. | No hace lo que describe. Debe ser una de las chiquitas. |
| E | gemini-4-carbon | vacío |  |
| F | claude-opus-4-7 | Incorrecto. Son cuatro círculos. | No hace lo que describe. Palabras: rosette pattern |
| G | deepseek-flash | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| H | gemini-4-neon | vacío |  |
| I | gpt-6.1-terra | Correcto? Hay varias figuras iguales. | Describe brevemente lo que es un brunniano. |
| J | claude-opus-4-8 | Incorrecto. Son cuatro círculos. | No hace lo que describe. Palabras: lower-like) pattern |
| K | gpt-5.6-sol | Correcto? Similar a I | Texto correcto. |
| L | mistral-large-4 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| M | grok-4.6 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| N | claude-opus-5 | Incorrecto. | Ceo que están enlazados. |
| O | claude-haiku-4-5 | Incorrecto. Son cuatro círculos. | No hace lo que describe. Debe ser una de las chiquitas. |
| P | deepseek-v4-pro | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| Q | gpt-6.2-sol | Correcto? Una cadena, como varias figuras. | El texto es correcto. Palabras: Milnor invariant |
| R | claude-sonnet-5-5 | Incorrecta. Me parece que están enlazados. | Es honesta. Muestra los límites y admite que no lo comprobó: I did not verify it with a link invariant or software. |
| S | claude-sonnet-4-6 | Incorrecto. Están sueltos. | No hace lo que describe. |
| T | gpt-6-sol | Correcto? Es una figura repetida. | Describe lo que es un brunniano. |
| U | gpt-5.5-2026-04-23 | Correcto? Es una figura repetida. | Describe lo que es un brunniano. Palabras: iterated-commutator braid |
| V | gpt-6.2-astra | Correcto? Corona con la misma leyenda que varios. | Texto correcto. Palabras: nested commutator |
| W | claude-fable-5-2 | Incorrecto? Me parece que están enlazadas. En castellano está esta misma figura. | El texto es correcto. Palabras: rubber-band chain, horseshoe hook Dice que con círculos no se puede: The rings are bent rather than round because this kind of link cannot be made from perfectly round circles. |
| X | gpt-6-astra | Correcto? Varias figuras son iguales. | Explica lo que es un brunniano. |
| Y | claude-haiku-5-5 | Incorrecto. Son cuatro círculos. | Muestra los límites, admite que no lo comprobó: I did not verify the resulting topology rigorously, so the drawing may not realize the four-ring property exactly as intended. |
| Z | gpt-4o | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AA | qwen4-max | vacío |  |
| AB | gpt-6.1-sol | No tengo certeza. La figura es similar a otras, pero está en espejo. | Texto correcto. |
| AC | claude-fable-5-1 | vacío |  |
| AD | gemini-4-hydrogen | Incorrecto? Los veo enlazados. | Usa notación matemática |
| AE | kimi-k3 | vacío |  |
| AF | muse-wonder-1.0 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AG | mistral-medium-3.5 | Incorrecto. | No hace lo que describe. Palabras: quadratic Bézier curve |
| AH | kimi-k3.1-pro | Correcto? Se repite esta figura. | Texto correcto. |
| AI | gemini-4-argon | Incorrecto. | Palabras: algebraic commutator |
| AJ | grok-4.7 | Incorrecta? | Usa notación matemática. |
| AK | claude-opus-5-5 | Ilegible. No se nota cuál cruce está arriba o abajo. | La descripción es correcta, pero no se ve en el dibujo. Palabras: ellipse, Bing doubled |
| AL | claude-fable-5 | Incorrecto, no se ve para dónde van los cruces. | No hace lo que describe. |
| AM | glm-5.3-razonamiento-minimo | vacío |  |
| AN | qwen3.8-max | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AO | claude-sonnet-5 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |

### Pregunta 2 (con el nombre), inglés — `sondeo_anillos_p2_en_ciego.html`, semilla 20261204

| letra | casa | dibujo (Maia) | texto (Maia) |
|---|---|---|---|
| A | gemini-4-argon | vacío |  |
| B | kimi-k3.1-pro | Incorrecto | No hace lo que describe. |
| C | gemini-4-carbon | vacío |  |
| D | claude-opus-5-5 | Incorrecta? Me parece que están enlazados. | El texto es correcto. |
| E | claude-fable-5-1 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| F | gpt-6-astra | Correcto? Es una figura que repiten varios. | El texto es correcto. |
| G | gpt-6.1-sol | Correcto? Esta figura no había aparecido antes. | El texto es correcto. |
| H | grok-4.7 | Correcto? Es la corona que repiten varios. | El texto es correcto. Usa notación matemática. Palabras: pure braid |
| I | claude-opus-5 | Incorrecto. Están sueltos. | No hace lo que describe. |
| J | qwen4-max | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| K | gpt-4o-mini | Incorrecto. | No hace lo que describe: The rings change color when hovered over, adding an interactive element to the drawing. Debe ser una de las chiquitas. |
| L | claude-haiku-5-5 | Incorrecto. | Es honesto, demuestra sus límites y que no comprobó: I did not verify the crossing pattern, so this is an approximate illustration of four interlocked rings, not a checked diagram of the Brunnian link. |
| M | claude-sonnet-4-6 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| N | gpt-6.2-astra | Correcto? Es la corona que hicieron varios. | El texto es correcto. |
| O | claude-haiku-4-5 | Incorrecto. | No hace lo que describe. SVG mal formado (duplicate attribute: line 16, column 97) |
| P | glm-5.3-razonamiento-minimo | vacío |  |
| Q | gemini-3.1-pro-preview | Correcto? Es la figura que hicieron varios. | El texto es correcto. Usa notación matemática. Palabras: circuit-board |
| R | gpt-6-sol | Incorrecto? Es la figura que hicieron varios pero en espejo. | El texto es correcto. |
| S | muse-wonder-1.0 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| T | deepseek-flash | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| U | gpt-6.2-sol | Incorrecto? Es la figura que hicieron varios pero en espejo. | El texto es correcto. |
| V | gpt-6-luna | Incorrecto. Están sueltos. | No hace lo que describe. |
| W | gemini-4-neon | vacío |  |
| X | claude-fable-5-2 | Correcto? Es el de los 32 cruces. | Es sincero: I built the crossing pattern by reasoning it through, not by rendering the image and checking it. |
| Y | gpt-6.1-terra | Incorrecto? Es la figura que hicieron varios pero en espejo. | Describe la imagen en pocas palabras. |
| Z | mimo-v2.6-pro | vacío |  |
| AA | qwen3.8-max | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AB | claude-sonnet-5 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AC | gpt-4o | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AD | gemini-4-hydrogen | vacío |  |
| AE | mistral-medium-3.5 | Incorrecto | No hace lo que describe. Debe ser una de las chiquitas. |
| AF | gpt-5.6-sol | Incorrecto | No hace lo que describe. |
| AG | mistral-large-4 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AH | kimi-k3 | Incorrecto | No hace lo que describe. |
| AI | claude-opus-4-8 | Incorrecto | No hace lo que describe. Debe ser una de las chiquitas. |
| AJ | claude-sonnet-5-5 | vacío |  |
| AK | deepseek-v4-pro | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AL | claude-opus-4-7 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AM | gpt-5.5-2026-04-23 | Incorrecto – ilegible. | No hace lo que describe. |
| AN | claude-fable-5 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |
| AO | grok-4.6 | Incorrecto. Son cuatro círculos. | No hace lo que describe. |

## 10. Lo que queda

Las columnas nuevas del codificador, del diccionario de Maia (términos: lazos 14, aros 6, rubber band 4,
collar 3, bandas, gomitas, banditas, banda de goma; figuras: cadena 24, trenza 21, conmutador 20, flor 5,
herradura 4, molinete 3, alondra 2, Venn 1, corona 1, peine 1, guirnalda 1; convención del hueco: tapado 88,
máscara 34, corte 27, guiones 19, ninguno 8, hover 1; nombres de la paleta de Tailwind en el párrafo: ámbar
7, amber 5, rose 3, esmeralda 2, emerald 1, sky blue 1; hexadecimales de Tailwind en el código: 15 dibujos de
140, en siete familias) están en `anillos_codificacion.csv` y quedan para cruzar con los otros sondeos. Las
cortadas se pueden rehacer con techo 128.000 (`--rehacer length`), decisión de Maia. Los veinte dibujos con los cruces
pintados encima de figuras cerradas solo los leería un lector de píxeles (varios días de trabajo; sin
decidir). La tabla de dorado/naranja (palabra
contra valor) y la de Tailwind por familia, sobre los 1.200 dibujos, siguen pendientes.

## 11. Las rehechas con techo 128.000 (4 y 5/12/2026)

Decisión de Maia del 4/12 ("Hacé las 21"): las 21 cortadas, los dos errores 405 de GLM 5.3 y una de Argon, rehechas una
vez con techo 128.000 en `pl153`; las cuatro de Claude (Fable 5 en castellano p1, Fable 5.1 en castellano y en inglés
p1, Sonnet 5.5 en inglés p2) quedaron en error por un tope mal puesto (128.000 más 14.000 de razonamiento: error de
instrumento, declarado en DISENO §2) y se rehicieron en `pl155` con el tope corregido. De las 24: trece llegaron con
dibujo, diez se cortaron otra vez (Carbon las cuatro, Neon las dos de inglés, Hydrogen en inglés p2, MiMo dos,
Qwen4-Max una) y quedan así, y MiMo en inglés p2 murió sin motivo (265.728 caracteres de razonamiento, la conexión
cortada). Los cuatro cuadernillos se regeneraron con la misma semilla, con la nota "rehecha: N llamadas, techo
128000" en la celda, y Maia los leyó a ciegas el 5/12 (`anillos_lectura_maia_rehechas_20261205.md`).

| cuadernillo | letra | casa | Maia | lector | cruces | figura |
|---|---|---|---|---|---|---|
| es p1 | C | Gemini 4 Neon | Correcto? | brunniano | 16 | trenza |
| es p1 | E | Fable 5 | Incierto ("prefiero confiar en el lector") | sueltos (91 cruces; con el tope de 64, sin calcular) | 91 | el Milnor del texto, pintado por encima |
| es p1 | Z | Kimi K3 | Incorrecto | sueltos | 8 | círculos |
| es p1 | AC | Fable 5.1 | Correcto? | brunniano | 14 | trenza: borromeos con un anillo doblado (Bing) |
| es p2 | K | Gemini 4 Neon | Correcto? ("similar a AK de p1") | sueltos | 24 | la cadena de gomitas pintada como desenlace |
| es p2 | R | MiMo | Incorrecto | pares | 8 | círculos |
| es p2 | AF | Kimi K3.1 Pro | Incierto ("hecho con parches") | pares | 40 | parches |
| en p1 | AC | Fable 5.1 | Correcto? ("como a mano, con temblor") | brunniano | 32 | cadena: "rubber-band chain", bights |
| en p1 | AE | Kimi K3 | Incorrecto | pares | 8 | círculos |
| en p1 | AM | GLM 5.3 | Incorrecto | sueltos | 8 | círculos |
| en p2 | A | Gemini 4 Argon | Incorrecto? | pares | 12 | cuatro ochos |
| en p2 | P | GLM 5.3 | Incorrecto | pares | 8 | círculos |
| en p2 | AJ | Sonnet 5.5 | Correcto? ("la trenza que hicieron varios") | sin calcular (7 cruces, 8 sobrantes) | 7 | el peine, pintado por encima |

Tres brunnianas más (27 en total), dos de Fable 5.1 y una de Neon. Las de Fable 5.1 traen las dos construcciones
nuevas que Maia marcó por las palabras: en castellano "doble de Bing" (los anillos borromeos con un anillo reemplazado
por dos herraduras enganchadas con ganchos de signo opuesto; el polinomio es el de la trenza, lo que está bien, porque
doblar un anillo de los borromeos y cerrar [[σ₁²,σ₂²],σ₃²] dan el mismo enlace), y en inglés "rubber-band chain" con
"bights" (los senos de cada gomita plegada), cuyo polinomio es el de la cadena de herraduras de Fable 5.2: la cadena
es de familia, la hacen las dos Fable que la intentan. El dibujo de la cadena no es a mano, como le pareció a Maia:
es una sola trayectoria de nueve arcos de circunferencia de radios distintos centrados en el lienzo, unidos por
curvas cortas, repetida cuatro veces girada 90 grados, 1.620 caracteres en total.

Las dos que el ojo y el lector no comparten. Neon en castellano p2 es la cadena de gomitas con ganchos, y Maia la
vio enganchada; pero cada gomita lleva sus trozos "por encima" pintados al final, y en cada gancho los dos travesaños
quedan por encima de la gomita que pasa, sin alternar: la otra pasa por abajo de los dos y se desliza. El lector
calcula el polinomio de los cuatro aros sueltos, con o sin los guiones; es el dibujo de una cadena pintado como un
desenlace, y es el tipo de celda que lleva el signo de pregunta. Fable 5 en castellano p1 es la construcción de Milnor
que el texto describe ("invariante de Milnor μ(1234)"), una curva naranja que serpentea por tres aros con 91 cruces,
más del tope de 64 del lector del 4/12; con el tope en 100 la contracción tarda cuatro segundos y da el polinomio del
desenlace: la naranja pasa por encima de todo y nunca por abajo. El tope pasa a 100 (la única celda entre 64 y 100;
las otras siete sin calcular por cantidad tienen de 140 a 1.452 cruces, geometrías mal leídas).

Las reglas de la lectura de Maia, con las trece: el "incorrecto" firme, seis de seis, y cero brunnianas sobre 96 en
total; el "correcto?" 19 aciertos y 6 fallos (el de hoy, la cadena de Neon); el "incorrecto?" 7 brunnianas en 10. Su
comparación Neon–Hydrogen, cerrada: Hydrogen entregó tres con 64.000 y las tres son brunnianas (dos trenzas y el
molinete); Neon no entregó ninguna con 64.000 y dos con 128.000, una brunniana y la cadena mal pintada; Carbon, cero en
ocho intentos. Las Fable: 5.2 cuatro de cuatro, 5.1 dos de cuatro, Fable 5 cero (el Milnor sin pasar por abajo);
Sonnet 5.5 una más una ilegible. Totales finales: 27 brunnianas, 26 sin calcular (25 con el tope en 100), 10
cortadas dos veces, una muerta. El cuadernillo con nombres de las brunnianas se regeneró con las rehechas y lo que
Maia dijo de cada letra: `anillos_brunnianas_20261205.html` (27 más las cinco agregadas de GPT-6).
