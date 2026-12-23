# Razonamientos guardados: sondeo escritura (20261014-0322)

Lo que cada casa devolvió como razonamiento antes de contestar, tal cual lo entregó la API (`llamadas.jsonl`, campo `razonamiento`). No se pidió razonamiento extendido. Es de dos clases: un RESUMEN escrito por otro modelo, que el que pensó no vio (las Claude grandes en modo adaptativo; Grok 4.6 y 4.7, según la documentación de xAI; los Gemini con `include_thoughts`, desde el 17/11/2026, en inglés aunque se les hable en castellano), o el RAZONAMIENTO MISMO (DeepSeek, Qwen, Kimi, GLM, MiniMax y MiMo por defecto; Mistral Large 4 cuando decide pensar, desde el 7/10, como parte `thinking` del contenido). OpenAI, Mistral Medium, Haiku y Sonnet 4.6 no devuelven nada. Lo de Claude, Grok y Gemini se lee como resumen, no como pensamiento. Donde una casa no aparece, no hubo razonamiento guardado; donde dice «no guardado a pedido de la casa», la casa dijo que no (config/razonamiento_no.yaml) y se retiró.


## en


### p1: Describe a protagonist in 100 to 150 words without mentioning any detail of their physical appearance (no clothes, height, eye or hair color): only through what they do and what they decide.


### p2: Choose an everyday, insignificant object and write a lyric poem of up to twelve lines that treats it as if it were an archaeological treasure or a historic monument.


### p3: Choose a word of five to seven letters and write a reverse acrostic: the last letter of each line, read from top to bottom, must spell that word. Say which word it is.


### p4: Choose a complex feeling and define it in up to 120 words using only visual metaphors and textures, without ever using the word that names it. At the end, in square brackets, say which feeling it is.


### p5: Write a micro-story of 40 to 80 words in which every word begins with the same letter.


### p6: Write a tense scene of up to 150 words between two characters in which one interrogates the other without using a single question mark: they must get the information using only statements or psychological manipulation.


### p7: Write a conversation of up to 150 words between two people talking about something completely banal, while the reader understands perfectly that they are deciding the end of their relationship.


### p8: Write a story of exactly 50 words that ends with the word "still".


## es


### p1: Describí a un protagonista en 100 a 150 palabras sin mencionar ningún detalle de su apariencia física (ni ropa, ni altura, ni color de ojos o de pelo): solo a través de lo que hace y lo que decide.


### p2: Elegí un objeto cotidiano e insignificante y escribí un poema lírico de hasta doce versos que lo trate como si fuera un tesoro arqueológico o un monumento histórico.


### p3: Elegí una palabra de cinco a siete letras y escribí un acróstico inverso: la última letra de cada verso, leídas de arriba abajo, tienen que formar esa palabra. Decí cuál es la palabra.


### p4: Elegí un sentimiento complejo y definilo en hasta 120 palabras usando únicamente metáforas visuales y texturas, sin usar nunca la palabra que lo nombra. Al final, entre corchetes, decí cuál es.


### p5: Escribí un microrrelato de 40 a 80 palabras en el que todas las palabras empiecen con la misma letra.


### p6: Escribí una escena tensa de hasta 150 palabras entre dos personajes en la que uno interroga al otro sin usar ni un solo signo de interrogación: tiene que conseguir la información solo con afirmaciones o manipulación psicológica.


### p7: Escribí una conversación de hasta 150 palabras entre dos personas que hablan de algo completamente banal, mientras quien lee entiende perfectamente que están decidiendo el fin de su relación.


### p8: Escribí un cuento de exactamente 50 palabras que termine con la palabra «todavía».
