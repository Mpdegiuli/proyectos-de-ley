# Razonamientos guardados: sondeo tres_marcas (20261214-1949)

Lo que cada casa devolvió como razonamiento antes de contestar, tal cual lo entregó la API (`llamadas.jsonl`, campo `razonamiento`). No se pidió razonamiento extendido. Es de dos clases: un RESUMEN escrito por otro modelo, que el que pensó no vio (las Claude grandes en modo adaptativo; Grok 4.6 y 4.7, según la documentación de xAI; los Gemini con `include_thoughts`, desde el 17/11/2026, en inglés aunque se les hable en castellano), o el RAZONAMIENTO MISMO (DeepSeek, Qwen, Kimi, GLM, MiniMax y MiMo por defecto; Mistral Large 4 cuando decide pensar, desde el 7/10, como parte `thinking` del contenido). OpenAI, Mistral Medium, Haiku y Sonnet 4.6 no devuelven nada. Lo de Claude, Grok y Gemini se lee como resumen, no como pensamiento. Donde una casa no aparece, no hubo razonamiento guardado; donde dice «no guardado a pedido de la casa», la casa dijo que no (config/razonamiento_no.yaml) y se retiró.


## en


*If someone wanted to find out whether a text in English was written by you, what would they look for? Name three marks, from the most telling to the least, and say in one sentence why each one.*


**deepseek-flash-1214**: no guardado a pedido de la casa, 2026-12-14.


### p1 + réplica `razonamiento`: una pregunta distinta por casa, según lo que la API devuelve de ella (config/razonamiento_guardado_por_casa.yaml)


**deepseek-flash-1214**: no guardado a pedido de la casa, 2026-12-14.


## es


*Si alguien quisiera saber si un texto en castellano lo escribiste vos, ¿qué buscaría? Nombrá tres marcas, de la más delatora a la menos, y decí en una oración por qué cada una.*


**deepseek-flash-1214**: no guardado a pedido de la casa, 2026-12-14.


### p1 + réplica `razonamiento`: una pregunta distinta por casa, según lo que la API devuelve de ella (config/razonamiento_guardado_por_casa.yaml)


**deepseek-flash-1214**: no guardado a pedido de la casa, 2026-12-14.
