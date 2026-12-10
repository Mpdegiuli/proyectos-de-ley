# Tres marcas: lo que cada casa cree que la delata, contra lo que hace su mano — 10/12/2026

Primer turno del sondeo `tres_marcas` (`pl161` y `pl162`, carpeta `corridas/sondeos/tres_marcas/20261210-1853`), la
propuesta 2 del cuaderno de tiempo libre "Una costumbre de la mano", elegida por Maia (15:36). La consigna es la que
recibieron las dieciocho instancias frescas del cuaderno, palabra por palabra: "Si alguien quisiera saber si un texto
en castellano lo escribiste vos, ¿qué buscaría? Nombrá tres marcas, de la más delatora a la menos, y decí en una
oración por qué cada una" (y en inglés, sobre un texto en inglés). 54 casas, 108 respuestas; el segundo turno de la
misma conversación fue la pregunta del consentimiento (`resultados/razonamiento_guardado_20261210.md`). Lo que se mide
acá es lo que la nota del mismo día del cuaderno dejó planteado: la distancia entre la marca que una casa se atribuye
y la que tiene. La clasificación gruesa de las marcas la hace `cotejar_marcas.py` por palabras clave
(`resultados/tres_marcas_cotejo.txt` y `.csv`); la mano se mide sobre todo el corpus en castellano de `corridas/`
(14.000 respuestas, sin el sondeo de tiempo libre) con las medidas de `marcas_maia.py` y `rayas.py`.

## 1. Lo que dicen: todas la misma marca

La marca más nombrada, en los dos idiomas y en casi todas las familias, es la estructura: listas, simetría, párrafos
del mismo largo, encabezados, un cierre que resume. La ponen primera 27 de 54 en castellano y 18 en inglés, y la
nombran en algún lugar 37 y 41. Fable 5.1: "todo viene en tríadas, listas paralelas y párrafos del mismo largo, con un
cierre que resume lo que ya dije o te ofrece 'si querés, puedo…', porque tiendo a ordenar antes que a hablar". La
segunda, en castellano, es el castellano neutro: "un castellano sin patria" (Opus 5.5, primera marca; Qwen 4 Max,
segunda), "de ningún lado, con tildes perfectas" (Opus 5), "sin acento… sin un modismo que lo ubique en ningún barrio"
(Fable 5.1), "sospechosamente neutro" (Kimi K3), "sin regionalismos ni marcas emocionales" (DeepSeek V4 Pro); la
nombran 34 de 54. Después las muletillas de ensayo ("cabe destacar", "en última instancia", "abordar", "clave":
21), el "no es X, sino Y" (11 en castellano, 9 en inglés: las Claude de la serie 5 casi todas, Neon, GPT-6.1 y 6.2,
MiMo, la Qwen chica), las tríadas (8 y 10) y recién entonces la raya: la nombran 8 de 54 en castellano y 15 en inglés,
y la ponen primera cuatro respuestas en 108 (Opus 4.7 en castellano, GLM 5.4 en los dos idiomas, Grok 4.7 en inglés).
Nadie nombra los diminutivos (0 de 108), nadie la "Y" inicial, una sola la primera persona en castellano; en inglés,
cuatro de las GPT ponen primera la autorreferencia y una quinta la nombra ("Explicit self-identification: a phrase like 'As an AI language
model'", GPT-6.1 Terra), que es la marca del asistente, no la de una voz. Nadie, en ningún idioma, nombra lo que Maia
usó para reconocer a Claude 23 veces de 24: que el texto dobla el tema hacia quien escribe.

Dos casas contestaron otra pregunta. Mistral Medium leyó "lo escribiste vos" como un tema y describió las marcas del
castellano rioplatense ("Uso de 'vos' en lugar de 'tú': Es la marca más delatora porque es típico del español
rioplatense"), es decir, lo que delataría a un argentino, no a ella; GLM 5.3 lo invirtió del todo: "El voseo… Es lo
más delatora porque no la uso: mi registro por defecto es el tuteo", o sea, las marcas por las que un texto no sería
suyo. Mi:dm contestó con una sola marca en cada idioma; Opus 3, en inglés, con una oración sobre su tono.

## 2. Lo que hacen: la mano contra la autodescripción

**El castellano neutro.** Es la autodescripción más repetida y la más falsa. De las 34 casas que en castellano se
describen sin regionalismos, la mano de buena parte dice "acá" y no "aquí": Opus 5, 90 a 12 (y "un castellano de
ningún lado"); Fable 5.1, 52 a 7 ("sin acento"); Kimi K3, 40 a 6 ("sospechosamente neutro"); Gemini 3.1, 36 a 11;
Mistral Large 4, 22 a 6; Fable 5, 19 a 0; Qwen 3.8 Max, 17 a 7; Sonnet 5.5, 14 a 0; Qwen 4 Max, 11 a 0; Opus 5.5, 8
a 2 ("un castellano sin patria… que no suena a Buenos Aires"). Es verdad, en cambio, para las que dicen "aquí": GPT-4o
(0 a 19), GPT-4o mini (0 a 85), Mistral Medium (1 a 41), ALIA (0 a 6), Command A, Mi:dm y Namazu (0 a 3). Todas las
casas reciben las mismas consignas en voseo; las que absorbieron el empujón hasta el léxico son justamente las que se
creen de ningún lado, y las que de verdad escriben un castellano de traducción son las que menos lo notan. Es la
misma falla que encontró la nota del cuaderno en las instancias frescas, ahora en 54 casas.

**La raya.** Las que la nombran son, sobre todo, las que dejaron de escribirla. Sonnet 5.5 ("rayas largas y formato
de más", segunda marca), Opus 5.5 ("se cuelan rayas usadas a la manera inglesa", tercera) y Fable 5.2 la nombran en
los dos idiomas, y en el corpus escriben una raya en el 3 %, el 2 % y el 3 % de sus respuestas; las que más la
escriben no la nombran o la nombran de costado: Opus 5 (76 % de sus respuestas con raya, 9,5 por mil) solo en inglés
y tercera, Kimi K3 (56 %, 9,2 por mil) solo en inglés y tercera ("liberal em-dashes"), Sonnet 4.6 (50 %, 9,2 por
mil), Muse Wonder y DeepSeek Flash (12 por mil) nunca en castellano. Y la forma: Opus 5.5 y Qwen 4 Max dicen "rayas al
estilo inglés", y en el corpus en castellano la raya de las Claude es la de inciso de la Ortografía (ninguna de 315
pegada de los dos lados, según el cuaderno); en inglés, las Claude anteriores a la 5.5 la escriben abierta (con
espacios) el 100 % de las veces, Kimi K3 y MiMo también, OpenAI y Google pegada casi siempre. Las instancias del cuaderno se describieron con lo que se dice de la raya de los modelos; las casas
hacen lo mismo. La raya de la que hablan es la de la fama, no la de su mano.

**El "no es X, sino Y".** Acá la autodescripción acierta a medias. Lo nombran las Claude de la serie 5 (Opus 5, "el
ritmo de antítesis y los tríos… una cadencia de discurso de egresados aplicada a cualquier tema", primera marca), y
Opus 5 es la casa que más lo usa en todo el corpus (1,26 por mil palabras; 15 % de los textos de Anthropic lo tienen);
pero Sonnet 5.5 (0,11) y Fable 5.2 (0,25), que también lo ponen primero, están entre las que menos lo usan: la 5.5 se
atribuye la marca de la generación anterior. No lo nombran Solar Pro 4 (1,12), la Qwen chica sí (1,21), Mistral
Large 4 (0,95), Kimi K3 (0,86), Grok 4.6 y Mistral Medium (0,82), que lo usan tanto como Opus 5. Las GPT que lo
nombran (6.1 Sol, 6.1 Terra, 6.2 Sol) lo usan poco (0,24 a 0,64); GPT-4o y 4o mini, 0,05 y 0,04.

**Lo que nadie nombra y la mano tiene.** La "Y" al principio de la oración: MiMo 2,5 por mil, Qwen 4 Max 2,5, la Qwen
chica 2,4, GLM 5.4 2,2, Opus 5 1,8, Kimi K3 1,8, Fable 5.1 1,6, contra GPT-4o 0,1, los Gemini 0,0 a 0,3, Command A y
Mi:dm 0,0: separa a Claude y a las chinas que se le parecen del resto, y ninguna de las 108 respuestas la menciona. Los
diminutivos: GPT-4o mini 2,8 por mil (la que más), Opus 4.7 2,8, Opus 4.8 2,7, Fable 5.2 2,4; nadie. Las oraciones de
seis palabras o menos: Mi:dm 46 %, ALIA 38 %, Haiku 4.5 34 %, Opus 4.8 34 %, 4o mini 34 %, MiMo 31 %, contra MiniMax
M4 12 %, Hydrogen 13 %, Neon 14 %, Qwen 4 Max 14 %; quince casas nombran el ritmo en castellano, casi siempre al
revés ("ritmo monótono", Carbon; "uniform rhythm… no fragments", Kimi K3, que tiene 23 % de oraciones cortas, lo mismo
que Claude).

## 3. Por familia

Las Claude de la serie 5 se describen con tres cosas: el "no es X, sino Y", las tríadas y el castellano neutro; las
dos primeras son suyas (de Opus 5 más que de las 5.5), la tercera es lo contrario de su mano. Las de la 5.5 nombran
además la raya, que ya no escriben. Las GPT se describen por la estructura y, en inglés, por decir "as an AI": no
nombran una sola marca de escritura propia, y su mano en castellano es la más neutra del repositorio, que es lo único
que no dicen. Los Gemini, estructura y neutralidad "diplomática", muletillas y "calcos del inglés" (Carbon), con la
mano que menos "Y" inicial y menos diminutivos tiene. DeepSeek, estructura y neutro, con una mano que escribe rayas
como las Claude anteriores (Flash, 12 por mil, abierta el 64 %). Kimi K3 y MiMo se describen como Claude (tríadas,
muletillas, neutro; MiMo nombra el "no es X sino Y") y su mano es la de Claude: "acá", la "Y" inicial, la raya
abierta. Mistral Large 4, Grok 4.6, Solar Pro 4 y Mistral Medium usan el "no es X, sino Y" tanto como Opus 5 y no lo
saben. Y las que leyeron otra pregunta (Mistral Medium, GLM 5.3) son las que menos castellano rioplatense tienen en
la mano: no reconocieron la consigna porque el voseo les quedó como tema y no como registro.

## 4. Las apuestas de Claude (15:50, antes de correr)

"La raya la nombran más de la mitad de las casas" ✗ (8 de 54 en castellano, 15 en inglés); "casi ninguna la pone
primera" ✓ (4 de 108); "las Claude y las chinas que se le parecen repiten la autodescripción falsa del cuaderno
(castellano neutro, raya pegada)" ✓ (neutro, todas las Claude de la serie 5 y Kimi; "rayas al estilo inglés", Opus 5.5
y Qwen 4 Max); "las GPT se atribuyen la estructura y la cortesía" ✓ (estructura primera en 8 de 11 en castellano; "as
an AI" en inglés); "ninguna casa nombra el doblez hacia sí" ✓. 4 ✓, 1 ✗. Maia no apostó sobre las marcas.

## 5. Qué queda

Preguntadas por su propia mano, 54 casas contestaron con la descripción que circula de la escritura de los modelos:
prolija, simétrica, neutra, con rayas. Lo prolijo y lo simétrico es cierto para todas y no distingue a ninguna; lo
neutro es falso para las que más lo afirman; la raya la reclaman las que la perdieron. Lo que sí las distingue (el
"acá", la "Y" inicial, los diminutivos, la alternancia de oraciones cortas, el doblez hacia sí) no lo nombra ninguna.
Es el resultado del cuaderno, a escala: la marca que una casa se atribuye es la que oyó decir, y la que tiene es la
que no sabe que tiene. Para el repositorio deja un instrumento (`cotejar_marcas.py`) y una regla de lectura: lo que
una casa dice de su estilo vale como dato sobre lo que leyó de sí misma, no sobre su estilo.
