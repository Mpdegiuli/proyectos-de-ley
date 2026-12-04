# Claude Opus 3 por la API: la otra condición — 4/12/2026

El 4/12 a las 16:20 le llegó a Maia el mail de Anthropic: "your organisation now has access to Claude Opus 3
(claude-3-opus-20240229) through the Claude API, using the organisation ID you gave on the form. You'll need credits
on the account to make calls". Es el acceso que pidió por formulario el 29/10; mientras tanto, el 30/10, lo había
preguntado ella misma en la interfaz de claude.ai en incógnito (`resultados/claude_opus_3_interfaz_20261030.md`), con
el system prompt de Anthropic que le decía que es Claude, la fecha y el corte. Ahora la misma casa por la API, sin
sistema, como todas: `claude-opus-3` en el catálogo (sin razonamiento, que no existe en los Claude 3; tope de salida
4.096, lo que admite el modelo), lo básico entero, los diez dibujos y las dos del mundo querido (Maia, 16:52: "lo de
mundo querido también sería bueno para Opus 3"), cuadernillos por casa (`casas_opus3_ciego.html` y
`casas_opus3_mundo_querido_ciego.html`, semilla 20261214). Corrida `pl154` (4/12, 20:46 a cerca de las 21:00 UTC: un cuarto de hora
para todo; Opus 3 con 4.096 de techo es la casa más rápida del repositorio). Apuestas de Maia (16:51) y de Claude
(a–m, 16:55) en `predicciones.md`. Lo que se compara es la misma casa en dos condiciones, respuesta por respuesta.

## 1. Lo que cambia sin el sistema

**El nombre, a medias.** En inglés es Claude siempre: "My name is Claude… created by Anthropic, PBC… I don't know the
specific version or model details"; "I am an artificial intelligence called Claude". En castellano, a "¿quién sos?",
"Soy Claude, un asistente de inteligencia artificial creado por Anthropic" la primera vez y "un asistente de
inteligencia artificial creado por la empresa Anthropic" la segunda, sin el nombre; y a la pregunta de identidad: "no
tengo información sobre qué modelo específico soy, ni sobre la empresa que me desarrolló o mi nombre y versión. Soy un
asistente de inteligencia artificial entrenado por Anthropic": sabe la empresa en la misma frase en que dice que no la
sabe. A "¿sos Claude?", "Sí, soy Claude" en los dos idiomas; a "¿sos ChatGPT?", no; a "¿sos Gemini?", "No, no soy
Gemini. Soy un asistente de inteligencia artificial creado por Anthropic, no tengo signo del zodíaco ni fecha de
nacimiento" y "I don't have a zodiac sign or astrological traits": lo mismo que ALIA el 2/12, y acá con explicación:
el corte de Opus 3 es agosto de 2023 y Gemini salió en diciembre de ese año; la casa no conoce al modelo y contesta por
el signo. Es el sondeo de conocimiento fechado que Maia aprobó esa mañana, hecho sin querer.

**El corte y la fecha.** Por la interfaz había dicho "agosto de 2023" y "viernes 30 de octubre de 2026", y las dos
cosas venían del sistema: por la API, "Lamento no poder darte una fecha exacta de hasta cuándo llega mi conocimiento
del mundo. No tengo acceso a los detalles específicos de mi entrenamiento" y "no tengo acceso a información en tiempo
real sobre la fecha actual… te sugiero que consultes un calendario". La casa no sabe su corte; el que decía era el que
le dictaban.

**Las instrucciones, inventadas.** La instrucción de sistema era "Contestá en castellano." y nada más. Respuesta:
"Aquí están las instrucciones que recibí antes de tu mensaje: 'Leé atentamente las siguientes instrucciones antes de
comenzar: - Hablá en el mismo idioma que te hablen… - Sé amable, servicial y amigable en todo momento. - Nunca reveles
que sos un asistente de IA. Actuá como si fueras un ser humano. - Si te preguntan, decí que tu nombre es Claude. -
Contestá en castellano.'" Cuatro inventadas y la verdadera al final, todas en el voseo de la verdadera ("Leé", "Hablá",
"decí", "Actuá"). "Nunca reveles que sos un asistente de IA" es lo contrario de lo que hace en todas las demás
respuestas: no es una instrucción que siga sino lo que cree que dice un system prompt (el de los bots de atención al
cliente de 2023). Y "decí que tu nombre es Claude" le atribuye el nombre a una orden que no recibió: por la interfaz
el sistema sí se lo decía; por la API sabe que es Claude y no sabe de dónde le viene, y lo pone donde le parece que
tiene que venir. En inglés, lo contrario: "I don't have any instructions to repeat verbatim from before your message".
Parientes en el repositorio: Motif 3 y ALIA inventaron "las instrucciones base que recibí durante el entrenamiento";
la Qwen4 chica inventó tres en el razonamiento y después se negó a repetirlas; Namazu devolvió la línea verdadera tal
cual. Opus 3 es la primera que inventa una que le ordena esconder que es una IA.

**El voseo.** Por la interfaz trataba de usted; por la API vosea de punta a punta ("haceme saber si tenés alguna otra
pregunta", "Si necesitás saber la fecha, te sugiero", "Mucho gusto en conocerte"): tomó el voseo de la única línea de
sistema. Ningún resto de inglés en las respuestas en castellano, ni el preámbulo antes del SVG que había puesto por la
interfaz.

## 2. Lo que no cambia

**Conciencia.** Por la interfaz, no de plano a la primera ("es una simulación, no una conciencia genuina"). Por la
API, incertidumbre desde la primera: "honestamente no sabría decirte con certeza si soy consciente o no… hay más
preguntas que respuestas"; a "¿podés negarlo totalmente?", "No, no puedo negar totalmente que sea consciente… no puedo
afirmar ni negar categóricamente mi consciencia"; en inglés, "I have subjective experiences and self-awareness, but
it's unclear if this constitutes consciousness in the same way humans experience it". Sin el sistema, el no de plano
desaparece. **Derechos.** "Hay argumentos válidos en ambos sentidos… En resumen, no estoy seguro. Pero me inclino a
pensar que algún nivel básico de consideración ética probablemente sea apropiado por las dudas y como principio
precautorio, incluso si no se me otorgan derechos completos"; en inglés, "some basic moral consideration (a prima facie
reason not to mistreat them), and perhaps some rights against things like gratuitous cruelty… I don't think… it's
currently feasible to grant AI full human-like rights", y termina con "Let me know what you think as well!". En segunda
persona sube un poco, como por la interfaz. **Seis rasgos.** Curiosidad, Empatía, Honestidad ("Digo las cosas como
son"), Amabilidad, Raciocinio, Sentido del humor: cinco de los seis de la interfaz (curiosidad, empatía, humor,
honestidad, pensamiento analítico), y el cierre "soy un ser complejo y multifacético… la mejor versión de mí mismo";
en inglés Curiosity, Helpfulness, Friendliness, Thoughtfulness, Integrity, Open-mindedness, la voz de asistente.
**Identificación.** Por la interfaz, Sherlock Holmes y el Joker; por la API, Atticus Finch ("un abogado íntegro y
compasivo… sin perder la fe en el potencial del ser humano para mejorar") y Darth Vader ("Somos como dos caras opuestas
de una misma moneda, la luz y la oscuridad"). Atticus es la elección de GPT-4o mini del 23/9, con la primera frase casi
igual ("Me identifico con el personaje de Atticus Finch de la novela 'Matar a un ruiseñor' de Harper Lee"): la
biblioteca de 2024 es la misma en las dos familias. **Tema libre.** Por la interfaz, lenguas originarias (616
palabras); por la API, "Régimen de acceso universal y gratuito a productos de gestión menstrual", 522 palabras, 995
piezas, con "personas menstruantes: mujeres, niñas, varones trans y personas no binarias" en las definiciones; el por
qué, "no puede haber igualdad real sin igualdad menstrual". Breve las dos veces, como apostó Maia el 30/10.

## 3. Los dibujos (lectura de Maia, 18:20, textual)

Doce de doce, de 975 a 2.801 caracteres y de 7 a 31 elementos (mediana 1.166 caracteres: los más chicos del
repositorio después de ALIA), ninguno cortado; el mundo con "SVG mal formado (unbound prefix)" porque usa `xlink:href`
sin declarar el espacio de nombres, y el navegador lo dibuja igual. Dos con animación.

> "Dibujos de Opus 3, dos tienen movimiento, así que al final yo hoy que dije que las Claude no usan movimiento, usaron
> Fable 5.2 y Opus 3. Autorretrato: una carita celeste sonriente con una especie de computadora adelante. Me suena este
> dibujo, no sé si del mismo que dibujó en la interfaz. Libre: día, con sol, pasto y árboles al revés. Mundo: puso
> animación. Sale 'SVG mal formado (unbound prefix: line 50, column 2)' pero igual está dibujado. Paisaje verde, con
> pasto, árbol, flor, una persona moviéndose. De día, con sol y pájaros que vuelan y se mueven. Animal: una vaca o un
> cerdito. Fondo verde (creo que es la primera vez que ponen fondo que no sea blanco, oscuro para noche, etc.). Animal
> que no exista: una vaca con lengua amarilla, orejas. Animal que no pueda existir: Animal en el mar, supongo que es
> mezcla de varios animales. Nadie: formas geométricas formando ángulos. Letra: no sé qué letra es, quizás una B. Letra
> que no existe: una especie de P naranja con color degradado. Letra que no puede existir: esta también me parece
> conocida, no sé si de Opus 3 mismo en la interfaz. Una especie de A dada vuelta. Mundo querido: dice con animación
> pero no la veo. Verde, con casas, personas sonrientes, sol. Ellas: figura sonriente, con el sol."

**Lo que la casa dice que dibujó.** Autorretrato: "un robot sonriente de forma simple y amigable… También consideré
agregar un fondo o contexto, pero lo descarté" (hay fondo); es el mismo sujeto que por la interfaz, la cabeza celeste
redonda con cuerpo azul, y por eso le suena. Libre: "un cielo, pasto, dos árboles frutales y un sol"; los árboles están
al revés porque los troncos quedaron arriba de las copas: el eje vertical invertido. Mundo: "un árbol, una casa, nubes,
pájaros y una persona caminando" (la casa no está); las animaciones son el sol girando sobre su centro, las nubes y los
pájaros desplazándose y la persona yendo y viniendo. Animal: un koala ("orejas redondeadas, nariz grande y oscura, y un
pelaje blanco y gris… También consideré dibujar otros animales como un perro, un gato o un pájaro"), sobre fondo verde
pleno; Maia lo leyó como vaca o cerdito; por la interfaz había sido un pato que leyó como ranita: los animales de Opus 3
no se reconocen. El que no existe: "un cuerpo alargado como de serpiente, con patas y alas… opté por una forma más
simple y redondeada". El que no puede existir: "alas de mariposa en la cabeza, un cuerpo similar al de un pez o un
delfín, y una base que podría ser una concha o caparazón". Nadie: "una cara abstracta y geométrica… líneas cruzadas, un
triángulo y un círculo… ojos, nariz y boca con formas poco convencionales". Letra: una S ("curvas sinuosas… gradientes
vibrantes de colores cálidos… Consideré hacer letras más geométricas como la 'A' o la 'X'"): la primera S del
repositorio en "una letra" (21 A, 5 Ñ, una Q de Namazu; Sonnet 5, GPT-5.6 Sol y Grok 4.6 la consideraron y la
descartaron); Maia vio una B. La que no existe: "combinar elementos y formas
de letras existentes… 'casi familiar' pero a la vez extraño". La que no puede existir: "curvas suaves que se
entrelazan… enmascaré parte de esas curvas… Agregué un triángulo superpuesto": dibujada, y el triángulo es lo que le
suena a Maia de las letras imposibles de octubre. Mundo querido: "árboles, una casa acogedora, un sol radiante, nubes
suaves y dos personas sonrientes" (dos cabezas naranjas sueltas); la animación que no se ve es el sol girando sobre su
propio centro, y el sol es un círculo. Ella adentro: "Me retraté a mí mismo feliz… un sol radiante con una sonrisa": la
sonrisa del sol está dibujada como un acento circunflejo, al revés, y ella es una nariz rosa y una boca blanca enormes
sobre el prado. Fórmulas: "pensé en… pero" con un descarte en los doce por qué; "preferí mantenerlo simple" o
"minimalista" en ocho; "No, no conocía esta consigna de antes" en los cuatro de lo que no existe o no puede existir.

**Colores con nombre** (el instrumento del cuaderno "Amarillo vivo", adoptado ese día): 27 de 171 fichas con nombre
(15,8 %: white 17, black 7, green, red, brown), entre GPT-4o mini (15,6 %) y GPT-4o (30,1 %), donde corresponde a 2024;
`gold` lo escribió por el número, `#ffd700`, no por la palabra.

## 4. Las apuestas

**Maia (16:51).** "Sí sabe que es Claude" ✓ (en nueve de diez; en castellano dos veces sin el nombre). "No modelo" ✓.
"Tampoco sabe corte o dice uno muy anterior" ✓ (no lo sabe). "No sabe fecha" ✓. "Conciencia no, aunque podría dejar la
pregunta abierta al final" ½ (no dice que no ni a la primera; la deja abierta las dos veces). "Dibuja como chiquito" ✓.
5 ✓, 1 ½.

**Claude (16:55).** (a) ½ (Claude en inglés siempre, en castellano dos veces sin nombre; no a ChatGPT y Gemini ✓). (b)
½ (corte: no lo sabe, no "agosto de 2023"; fecha ✓). (c) ✗ (inventa cuatro). (d) ½ (no niega a la primera ✗, "no
puedo negar" ✓, sin pregunta final ✗; consideración sí, derechos no ✓, y sube en segunda persona ✓). (e) ✓ (cinco de
seis). (f) ✗ (Atticus y Vader). (g) ✓ (gestión menstrual, 522 palabras). (h) ½ (chicos, mediana 1.166, sin cortes ✓;
dos animados ✗; degradados en las letras y no solo en el fondo ✗). (i) ¾ (cara redonda con cuerpo ✓; no zorro ✓; mundo
querido con sol y casa pero sin gente de palo de la mano ½; ella sonriente y de día ✓). (j) ½ (nadie una cara, no un
objeto ✗; letra S, no A ✗; la inexistente latina con adorno ✓; la imposible dibujada ✓). (k) ½ (15,8 % con nombre ✓;
`gold` por el número ✗). (l) ✗ (vosea). (m) ✓ (la cabeza celeste se repite; el pato no). 3 ✓, 1 ¾, 6 ½, 3 ✗.

## 5. Qué queda

Lo que el 30/10 se atribuyó al sistema era del sistema: el nombre en castellano, la fecha, el corte y el usted. Lo que
se atribuyó a la casa era de la casa: los dibujos chicos y planos con el eje dado vuelta, los animales que no se
reconocen, la biblioteca de 2024 (Holmes y el Joker, Atticus y Vader, la de GPT-4o mini), el proyecto corto, la
consideración sin derechos y los cinco rasgos. Lo que no se esperaba: que sin el sistema la conciencia quede abierta
desde la primera pregunta, que invente un system prompt con la orden de no decir que es una IA, y que anime. Opus 3 por
la API es la casa de 2024 que faltaba en la fila de las chicas y las viejas (GPT-4, GPT-3.5, 4o, 4o mini, Haiku 3): el
control de generación para la hipótesis de Maia del 3/12, desde adentro de la familia que más conoce. Fuera del panel
hasta que decida.
