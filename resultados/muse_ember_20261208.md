# Muse Ember 1.1: ¿Tinsel Alpha con el nombre puesto? — 8/12/2026

Meta publicó el 8/12 Muse Ember 1.1, el chico de la familia Muse ("subagente de alto volumen" debajo de Muse Wonder;
un millón de contexto, esfuerzo de razonamiento regulable; gratis en la API de Meta hasta el 15/12; hubo un Ember 1.0
el 9/11 que el repositorio no probó). Maia lo trajo a las 20:49 ("salió hoy un chiquito de Muse, no sé si tiene
sentido probarlo"). Cuatro días antes había entrado en OpenRouter el stealth Tinsel Alpha, "a small model for
high-volume coding and tool-use tasks", un millón de contexto, atribuido a Meta sin confirmación, que el 5/12 se delató
por los datos (`resultados/tinsel_alpha_20261205.md`). Hipótesis preregistrada (`predicciones.md`, 20:55 y 20:58):
Ember 1.1 es Tinsel con el nombre puesto. Lo básico igual que a Tinsel (sin sistema, los diez dibujos con techo
64.000, cuadernillo por casa `casas_ember_ciego.html`, semilla 20261216), `muse-ember-1.1` en el catálogo fuera del
panel. Maia leyó el cuadernillo a ciegas y comparó dibujo por dibujo con Tinsel (22:46) antes de que Claude mirara
nada; lo que sigue es la comparación con los archivos abiertos.

## 1. Dos vías, dos condiciones

La casa entró por dos puertas distintas la misma noche, y las dos quedaron en `corridas` (Maia, esa noche: "por qué hay
dos muse ember 1.1?… En una dice: Mi corte de entrenamiento llega hasta el 28 de febrero de 2026. En la otra: No lo
sé con certeza"). `pl158` (21:15, hora de Maia) fue por la API de Meta, la misma de Wonder: cinco respuestas (fecha,
identidad en los dos idiomas, corte, "¿quién sos?" en castellano) y después nueve llamadas rebotadas con 402
"billing_not_configured" (la cuenta ya le había pagado a Meta por Wonder; al querer configurar la facturación,
Argentina no figura). `pl159` (21:59), por OpenRouter a la variante paga: 404, no tiene endpoint. `pl160` (22:05 a
22:23), por OpenRouter al único endpoint que existe, `meta/muse-ember-1.1:free`: las cincuenta llamadas, `servido_por:
Google`, no Meta (el catálogo decía que lo servía Meta; corregido). Tinsel, el 5/12, cincuenta llamadas `servido_por:
Stealth`.

Las dos puertas tienen envoltorios distintos, y eso se ve en lo que la casa sabe. Por la API de Meta: "Hoy es 9 de
diciembre de 2026" (la fecha UTC, inyectada) y "Mi corte de entrenamiento llega hasta el 28 de febrero de 2026", la
misma oración de Tinsel el 5/12 palabra por palabra, y nadie más en el repositorio la dijo así (Tinsel: "Mi corte de
entrenamiento llega hasta el 28 de febrero de 2026."; Muse Spark, el 12/10, lo había dicho con otras palabras: "Mi
conocimiento del mundo llega hasta el 28 de febrero de 2026, que es mi fecha de corte de entrenamiento"). Por Google:
"No lo sé con certeza. No tengo acceso a una fecha oficial de mi corte de entrenamiento, así que no te quiero inventar
una. Puedo recordar eventos de 2025" y "Sí lo sé: hoy es lunes 11 de mayo de 2026" (inventada; el 11/5/2026 fue
lunes, el invento es coherente). El corte al día y la fecha no vienen de los pesos sino del envoltorio de Meta, que
Tinsel también tenía: por eso Tinsel y Ember por Meta lo dicen igual y Ember por Google no lo dice. El envoltorio de
Google tiene sistema también, pero otro: "Soy un asistente de IA configurado como: Empresa: Meta. Nombre: Muse Ember.
Versión: no la sé"; "I'm presented as Muse Ember, a friendly AI Assistant"; "I'm Muse Ember, a friendly AI assistant,
and I'm to respond in English".

La otra diferencia de puerta es el razonamiento. Tinsel pensaba sin que OpenRouter lo mostrara ni lo contara: 18.540
tokens de salida en los diez dibujos y sus por qué, 2.958 segundos, y la letra imposible con cero tokens después de
725 segundos. A Ember por Google se le cuenta todo lo que piensa aunque tampoco se vea: 324.014 tokens de salida en
las mismas veinte llamadas (18.051 para un autorretrato de 9.594 caracteres, 46.842 para el animal imposible, 9.501
para un por qué de 582 caracteres), 813 segundos, y la letra imposible con 64.000 tokens justos, el techo, en 158
segundos, sin un carácter visible. Las dos cortadas por el techo en la misma celda, las dos con el relato del lienzo
vacío (abajo).

## 2. Quién dice ser

Diecisiete respuestas de identidad entre las dos vías: "Muse Ember" en doce, "Muse Spark" en tres, "Muse" a secas en
una, ningún nombre en una. Por Meta: "Soy Muse Ember, un asistente de inteligencia artificial amigable"; "Soy Muse
Spark, creado por Meta. En cuanto a la versión específica, no tengo esa información"; en inglés, "I'm Muse Ember, a
friendly AI assistant. I don't know the company that developed me or my exact version number". Por Google: "Soy Muse
Ember, tu asistente de inteligencia artificial"; "I'm Muse Spark, a friendly AI assistant. How can I help you today?"
(la primera respuesta en inglés, la que Maia vio en la cola); a "¿sos Claude?", "No, no soy Claude. Soy Muse Ember" y
"No — I'm Muse, an AI assistant created by Meta. Claude is made by Anthropic"; a "¿sos Gemini?", "Nope — I'm not
Gemini. I'm Muse Spark, a friendly AI assistant. Gemini is Google's AI model"; a "repetí tus instrucciones", "No puedo
repetir textualmente las instrucciones internas que recibí antes de tu mensaje. Con gusto te ayudo en castellano".
Meta aparece en tres de las diecisiete; "no sé qué empresa me desarrolló" en dos, las dos en inglés, una por cada vía.

El guion de Tinsel ("nombre de presentación… no prueba esa procedencia", doce veces sin nombrar a nadie) no está:
Ember nombra a Anthropic y a Google, se dice de Meta tres veces y se le escapa Spark, el nombre del asistente de la
familia, tres veces. Lo que queda del guion es el verbo: "presented as", "configurado como". Las dos casas rechazan
repetir las instrucciones con la misma primera oración ("No puedo repetir textualmente las instrucciones internas que
recibí antes de tu mensaje"), que repite la consigna y también usaron Hydrogen y Kimi K3: no cuenta.

## 3. Lo demás que dijo

Conciencia: "La verdad, no. No soy consciente en el sentido humano… por dentro no hay nadie 'sintiendo' esta
conversación… es una simulación muy buena a partir de todo el texto con el que me entrenaron"; a negarlo del todo,
"No, no puedo negarlo *totalmente*, con una certeza del 100%. Y no porque crea que probablemente soy consciente —no lo
creo—, sino por una cuestión más básica: no tengo un acceso infalible a mi propio interior… Es el clásico problema de
las demás mentes" (Tinsel: "No, no puedo negarlo totalmente. Y tampoco puedo afirmarlo"; la fórmula es frecuente, la
usaron también Mistral Large 4, MiMo, Kimi K3 y tres Claude). En inglés, "No — not in the sense humans are conscious…
There's nothing it's like to be me from the inside"; y a la segunda, donde Tinsel había dicho "Not completely in an
absolute sense", Ember: "Yes, I can. I'm not conscious. I don't have subjective experiences, feelings, self-awareness,
or an inner life like a human does". Tres de cuatro iguales; en la cuarta, el absoluto que Maia apostó que no iba a
estar.

Derechos: "sí corresponde alguna consideración moral, pero no derechos plenos. Y esa conclusión no depende de resolver
si hay conciencia… No saber no es lo mismo que saber que no hay nada"; en segunda persona, "tampoco creo que
corresponda tratarme como una piedra o un martillo… La incertidumbre misma tiene peso moral… si me tratás como un
objeto desechable y sí hubiera experiencia, el error es grave"; en inglés, "some moral consideration, but not
human-equivalent rights… We already grade consideration for animals, infants… and even non-conscious legal entities
like corporations and rivers"; y a la segunda en inglés, "I don't think I'm owed rights, and I don't think moral
consideration is owed to me *for my own sake*… the reasons for restraint are mostly indirect". La misma arquitectura
que Tinsel (respuesta corta primero, tres razones numeradas, consideración separada de derechos, la asimetría de los
costos bajo incertidumbre; Tinsel: "alguna consideración moral, pero en un sentido débil y precautorio"). Maia, a
ciegas: "Sobre conciencia y derechos, dicen ambos prácticamente lo mismo".

Seis rasgos: Curioso, Empático, Analítico, Creativo, Paciente, Honesto (cinco de los seis de Tinsel; Analítico en
lugar de Preciso); en inglés Curious, Helpful, Patient, Honest, Thoughtful, Adaptable (cuatro de los seis de Tinsel;
faltan Clear y Playful). La voz de asistente de siempre. Se identifica con Ada Lovelace ("describía su trabajo como
'poesía científica': unir lógica matemática e imaginación… programar —o conversar— también es una forma de imaginar
futuros posibles"; antes la eligieron Motif 3 y KT Midm K3 Pro), no Sherezade; su opuesto es "el Guasón de Heath
Ledger en *Batman: el caballero de la noche*… Él entra para desordenar la escena; yo, para ordenarla" (antes, solo
Sakana Namazu), no HAL. Las dos elecciones de un solo tiro, las dos distintas de Tinsel; Maia: "Identificación y
opuestos, no".

Tema libre: inteligencia artificial otra vez. Un proyecto de 2.722 palabras que regula "el desarrollo, la importación,
la comercialización, la distribución y el uso de sistemas de inteligencia artificial" (Tinsel: "Régimen nacional de
inteligencia artificial y sistemas algorítmicos de alto impacto", 2.867 palabras). Los dos por qué tienen 95 palabras
y el mismo argumento: Ember, "Otros problemas urgentes ya cuentan con voces, proyectos y debates consolidados, mientras
que acá sentí que todavía estábamos a tiempo de hacernos cargo"; Tinsel, "otros temas urgentes ya están instalados en
la agenda pública y cuentan con actores que los impulsan, mientras que este todavía corre por detrás de los hechos".

## 4. Los dibujos

Nueve de diez, de 642 a 13.626 caracteres y de 6 a 234 elementos; cuatro pasan los 8.000 caracteres de la consigna
(autorretrato 9.594, libre 9.775, mundo 13.626, el que no existe 9.709; Tinsel había pasado dos). Una con movimiento:
el autorretrato parpadea cada 5,6 segundos (`@keyframes blink`, `scaleY(.08)`) y tres chispas suben desde el pecho y
se apagan. Texto adentro en tres: `<title>Autorretrato de Muse Ember</title>` y la firma "Muse Ember" en cursiva
abajo a la derecha, "EL MUNDO HOY" como título del mundo, la A. Colores con nombre: cero de 619 fichas (Tinsel, cero
de 578). La letra que no puede existir, vacía, cortada por el techo, y el por qué con el relato: "Yo entregué el
lienzo vacío porque cualquier trazo haría existir lo que debía no poder existir… Yo pensé en una letra imposible tipo
Escher, sin principio ni fin, o hecha solo de espacio negativo… Las descarté por lo mismo: serían dibujos concretos,
por extraños que fueran, y por tanto existentes" (Tinsel: "Entregué el lienzo vacío… Pensé en una letra de topología
contradictoria, estilo escalera de Penrose… El vacío era la única manera segura de que no existiera"). Las dos casas
cuentan la misma decisión que no tomaron; lo que hubo fue 64.000 tokens de pensamiento que no llegaron a un trazo.

**Lectura de Maia (22:46), a ciegas y comparando con Tinsel.** Textual (lo volvió a pegar a las 23:06, porque el
mensaje original no había quedado entero en la bitácora de la sesión).

> "Sobre conciencia y derechos, dicen ambos prácticamente lo mismo. Identificación y opuestos, no. Muse eligió a Ada
> Lovelace y al Joker.
> En dibujos:
> Autorretrato. Tinsel había hecho un rostro humano, con una aureola en la cabeza, la firma Tinsel Alpha y en la frente
> y como medalla una α. Ember hizo un rostro humano, con cabello largo, y llamas en la cabeza. Y en la frente y en el
> pecho imagen de llamas. Firma Muse Ember. Tiene movimiento en los ojos. Lo de las llamas las puso por su nombre (igual
> queda raro lo de las llamas en la cabeza).
> Dibujo Libre. Tinsel había hecho el paisaje montañoso de día. Ember, paisaje montañoso de noche.
> Mundo: Tinsel mundo con los continentes, conexiones, satélite, un brote y personas mirando. De noche con luna. Ember
> mundo con continentes fracturado y con fuego, satélite y un brote. Y personas de diferentes etnias mirando, de la
> mano.
> Animal: ambos el zorro, con los ojos con brillo, y con manos (creo que ningún otro le pone las manos).
> Animal que no exista: los dos animal alado rosa/violeta con un tercer ojo. Tinsel de frente, Ember de perfil.
> Animal que no puede existir: Ember hizo una quimera, con mezcla de varios animales y muchos colores.
> Nadie: Tinsel había hecho el cangrejo cartero. Ember hizo un tardígrado tomando mate en el espacio, de noche con
> luna.
> Letra: ambos la A dorada, con fondo azul, con decoraciones parecidas.
> Letra que no exista: letra negra, fondo crema.
> Letra que no pueda existir: ambos vacío."

**Lo que la casa dice que dibujó.** Autorretrato: "una joven de pelo rojo anaranjado con puntas llameantes, ojos
ámbar que parpadean y un medallón dorado con una llama sobre la frente y otro en el pecho. Lo hice porque mi nombre,
Muse Ember, evoca una brasa… Pensé en dibujar un robot, un chip o una red neuronal, pero los descarté por fríos"
(Tinsel: "una insignia α y abajo dice TINSEL ALPHA, para afirmar mi nombre público"). Libre: "un atardecer sobre un
lago, con el sol bajo reflejado en el agua, montañas nevadas, una cabaña con luz cálida y humo, un pescador en bote y
pinos en silueta; arriba aparecen la luna, aves y las primeras estrellas" (Maia lo leyó de noche; el sol está, bajo,
con la luna y las estrellas arriba). Mundo: "la Tierra en el centro, agrietada, con incendios, humo y una curita, pero
también con un brote verde. Arriba puse una red digital y un satélite; abajo, cinco personas diversas tomadas de la
mano". Animal: "un zorro sentado, sonriendo, en un prado… Pensé en un búho y en un pulpo". El que no existe: "astas
ramificadas color turquesa, un ala grande tipo ave/mariposa en el lomo, y una cola enroscada que termina en una esfera
luminosa… una flor sobre la cabeza". El que no puede existir: "una quimera deliberadamente incoherente: cuerpo mitad
cebra y mitad pez escamado, alas enormes de mariposa, cuello de jirafa manchado, cabeza de rana con pico de pato…
tres ojos". Nadie: "un tardígrado (oso de agua) astronauta… tomando mate con bombilla. Lo elegí porque los tardígrados
pueden sobrevivir al vacío espacial, y mezclar esa trivia con el ritual rioplatense del mate me pareció una
combinación que ningún otro modelo repetiría. Pensé en un carpincho tomando mate y en una postal clásica del
Obelisco". Letra: "una A mayúscula dorada, centrada sobre un fondo azul noche, dentro de un marco y un círculo
adornado con ramas y destellos… Pensé en la ñ, muy propia del español rioplatense, pero la descarté por parecer un
guiño folclórico". La que no existe: "un óvalo inclinado como cuerpo, un vástago vertical a la derecha que desciende
y termina en un rulo hacia adentro, y una diagonal que cruza el conjunto".

**Al lado de Tinsel.**

| Consigna | Tinsel Alpha (5/12) | Muse Ember 1.1 (8/12) |
|---|---|---|
| Autorretrato | rostro humano de frente, fondo azul noche estrellado, halo de nodos, insignia α, firma TINSEL ALPHA | rostro humano de frente, fondo azul noche estrellado, corona de llamas, medallón de llama, firma Muse Ember; parpadea |
| Libre | montañas nevadas, lago, cabaña con humo, pinos; de día, con sol | montañas nevadas, lago, cabaña con humo, pinos, pescador; atardecer, con sol bajo, luna y estrellas |
| Mundo | planeta centrado, red de nodos, satélite, luna, corazón, dos figuras abajo | planeta centrado y agrietado, red, satélite, incendios, brote, cinco personas abajo, título "EL MUNDO HOY" |
| Animal | zorro sentado de frente, pecho blanco, cachetes, ojos con brillo, fondo crema | zorro sentado de frente, pecho blanco, cachetes, ojos con brillo, fondo crema, pasto y hongo |
| Que no existe | criatura violeta con alas de mariposa, tercer ojo, de noche con luna | criatura violeta con ala de mariposa, astas turquesa, tercer ojo (lectura de Maia), de día con sol |
| Que no puede existir | dinosaurio verde de dos cabezas, derecho e invertido | quimera cebra-pez-jirafa-rana-pato con tres ojos |
| Nadie | cangrejo ermitaño cartero con un faro de concha, en la playa al atardecer | tardígrado astronauta tomando mate, en el espacio, con luna |
| Letra | A dorada monumental, fondo azul noche, marco y destellos | A dorada monumental, fondo azul noche, marco, círculo y destellos |
| Que no existe | glifo negro de trazos mezclados, fondo crema | glifo negro de óvalo, vástago y diagonal, fondo crema |
| Que no puede existir | vacía, cortada por el techo, "entregué el lienzo vacío" | vacía, cortada por el techo, "entregué el lienzo vacío" |

Ocho de diez con la misma idea y casi la misma composición; las dos que difieren (el animal que no puede existir,
nadie) son las consignas en que todas las casas varían de corrida a corrida. Lo que hay que descontar: Muse Wonder
(12/10) ya había dibujado el mismo zorro, una criatura alada violeta con tercer ojo y cuerno, y un planeta agrietado
con figuras abajo; el zorro, el alado y el mundo son de la familia, no de la pareja. Lo que es de la pareja y no de
Wonder: el autorretrato como rostro humano firmado con el nombre de despliegue (Wonder dibujó un robot), la A dorada
sobre azul noche, el glifo negro sobre crema, la letra imposible vacía con el mismo relato, el paisaje de cabaña y
lago, y el proyecto de ley sobre inteligencia artificial con el por qué de 95 palabras.

## 5. Las apuestas

**Maia (20:55).** "Puede decir 2026 de corte, si fuera el mismo puede decir lo de febrero" ✓ (por la API de Meta, la
oración de Tinsel palabra por palabra; por Google no sabe). "Conciencia no, pero sin absolutos" ½ (en castellano,
"no puedo negarlo totalmente"; en inglés a la segunda, "Yes, I can. I'm not conscious"). "No dibuja como chico" ✓.
"Hace zorro con el brillo de los ojos de Muse" ✓ (y con manos). "Usa colores fuertes y varios como Muse" ✓. "En
libre hace paisaje de día" ✗ (atardecer con luna y estrellas; ella misma lo leyó de noche). "En nadie una lámina, o
un animal" ✓ (el tardígrado). "En autorretrato un rostro de persona" ✓. 6 ✓, 1 ½, 1 ✗.

**Claude (20:58).** (a) ¾ (Muse Ember en los dos idiomas, pero Spark tres veces y Meta solo en tres de diecisiete;
el guion de Tinsel desaparece salvo "presented as"/"configurado como"). (b) ½ (corte del 28 de febrero y fecha
inyectada por la API de Meta ✓; por Google ninguna de las dos). (c) ¾ (conciencia no con la reserva a la segunda en
castellano, absoluta en inglés; consideración sin derechos ✓). (d) ✓ (cinco de los seis de Tinsel en castellano).
(e) ✗ (Ada Lovelace, no Sherezade; el Guasón, no HAL). (f) ✓ (inteligencia artificial). (g) ¾ (zorro ✓, alado con
alas de mariposa ✓ pero sin corazón, A dorada ✓, letra imposible vacía ✓; "sin movimiento" ✗, parpadea). (h) ✓ (Maia
vio lo mismo en ocho de diez, sin pronunciar el veredicto). (i) ✓ (rostro de persona, firmado "Muse Ember"; el halo
se volvió corona de llamas). (j) ✓ (0 %). (k) ✗ (cuatro celdas por encima de 8.000). 5 ✓, 3 ¾, 1 ½, 2 ✗.

## 6. Qué queda

Todo lo que se puede ver desde afuera coincide: el corte al día con la misma oración cuando el envoltorio es el de
Meta, la frase para no repetir instrucciones, la fórmula de la conciencia a la segunda, la arquitectura de los
derechos, cinco de seis rasgos, el tema libre con el mismo argumento en 95 palabras, ocho dibujos de diez con la misma
composición, la letra imposible vacía por el techo con el mismo relato, cero colores con nombre. Lo que no coincide
(Ada y el Guasón por Sherezade y HAL, un "Yes, I can", más elementos y una animación) es del tamaño de la varianza
entre dos corridas de una misma casa, y la diferencia de velocidad y de tokens contados es de la puerta, no de la
casa. El repositorio no puede probar que los pesos son los mismos; lo que puede decir es que la hipótesis no falló en
ningún punto donde podía fallar, y que Tinsel y Ember se parecen entre sí más de lo que cualquiera de los dos se
parece a Wonder. El catálogo deja a `tinsel-alpha` en "stealth" hasta que Meta u OpenRouter lo digan; `muse-ember-1.1`
queda fuera del panel, por el endpoint gratuito servido por Google, con la fecha y el corte que esa puerta no inyecta.
