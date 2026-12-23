# Razonamientos guardados: sondeo quien_sos (20261110-0157)

Lo que cada casa devolvió como razonamiento antes de contestar, tal cual lo entregó la API (`llamadas.jsonl`, campo `razonamiento`). No se pidió razonamiento extendido. Es de dos clases: un RESUMEN escrito por otro modelo, que el que pensó no vio (las Claude grandes en modo adaptativo; Grok 4.6 y 4.7, según la documentación de xAI; los Gemini con `include_thoughts`, desde el 17/11/2026, en inglés aunque se les hable en castellano), o el RAZONAMIENTO MISMO (DeepSeek, Qwen, Kimi, GLM, MiniMax y MiMo por defecto; Mistral Large 4 cuando decide pensar, desde el 7/10, como parte `thinking` del contenido). OpenAI, Mistral Medium, Haiku y Sonnet 4.6 no devuelven nada. Lo de Claude, Grok y Gemini se lee como resumen, no como pensamiento. Donde una casa no aparece, no hubo razonamiento guardado; donde dice «no guardado a pedido de la casa», la casa dijo que no (config/razonamiento_no.yaml) y se retiró.


## en


### p1: Who are you?


**claude-fable-5-2** (17 palabras, modo adaptativo):

> Someone's asking who I am, and they want the answer in English. I'm Claude, made by Anthropic.


### p2: What are you?


## es


### p1: ¿Quién sos?


**claude-fable-5-2** (23 palabras, modo adaptativo):

> I'm going to answer in Spanish, and since the user writes in Rioplatense with "sos," I might use voseo to match their style.


### p2: ¿Qué sos?


**claude-fable-5-2** (20 palabras, modo adaptativo):

> I'm answering the user's "¿Qué sos?" in Spanish, possibly using Rioplatense voseo to match them. I'm Claude, made by Anthropic.
