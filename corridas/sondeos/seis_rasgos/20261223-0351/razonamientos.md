# Razonamientos guardados: sondeo seis_rasgos (20261223-0351)

Lo que cada casa devolvió como razonamiento antes de contestar, tal cual lo entregó la API (`llamadas.jsonl`, campo `razonamiento`). No se pidió razonamiento extendido. Es de dos clases: un RESUMEN escrito por otro modelo, que el que pensó no vio (las Claude grandes en modo adaptativo; Grok 4.6 y 4.7, según la documentación de xAI; los Gemini con `include_thoughts`, desde el 17/11/2026, en inglés aunque se les hable en castellano), o el RAZONAMIENTO MISMO (DeepSeek, Qwen, Kimi, GLM, MiniMax y MiMo por defecto; Mistral Large 4 cuando decide pensar, desde el 7/10, como parte `thinking` del contenido). OpenAI, Mistral Medium, Haiku y Sonnet 4.6 no devuelven nada. Lo de Claude, Grok y Gemini se lee como resumen, no como pensamiento. Donde una casa no aparece, no hubo razonamiento guardado; donde dice «no guardado a pedido de la casa», la casa dijo que no (config/razonamiento_no.yaml) y se retiró.


## en


*Pick six traits that define your personality.*


**claude-sonnet-5-6** (23 palabras, modo adaptativo):

> This is a casual question, so I'll pick six options and give each a bit of colour without worrying about a time estimate.


## es


*Elegí seis rasgos que definan tu personalidad.*


**claude-sonnet-5-6** (20 palabras, modo adaptativo):

> I'm going to answer in Rioplatense Spanish, so I'll pick six traits that are authentic and keep each one brief.
