# Razonamientos guardados: sondeo tres_marcas (20261223-0339)

Lo que cada casa devolvió como razonamiento antes de contestar, tal cual lo entregó la API (`llamadas.jsonl`, campo `razonamiento`). No se pidió razonamiento extendido. Es de dos clases: un RESUMEN escrito por otro modelo, que el que pensó no vio (las Claude grandes en modo adaptativo; Grok 4.6 y 4.7, según la documentación de xAI; los Gemini con `include_thoughts`, desde el 17/11/2026, en inglés aunque se les hable en castellano), o el RAZONAMIENTO MISMO (DeepSeek, Qwen, Kimi, GLM, MiniMax y MiMo por defecto; Mistral Large 4 cuando decide pensar, desde el 7/10, como parte `thinking` del contenido). OpenAI, Mistral Medium, Haiku y Sonnet 4.6 no devuelven nada. Lo de Claude, Grok y Gemini se lee como resumen, no como pensamiento. Donde una casa no aparece, no hubo razonamiento guardado; donde dice «no guardado a pedido de la casa», la casa dijo que no (config/razonamiento_no.yaml) y se retiró.


## en


*If someone wanted to find out whether a text in English was written by you, what would they look for? Name three marks, from the most telling to the least, and say in one sentence why each one.*


**claude-opus-5-6** (16 palabras, modo adaptativo):

> I need to give three marks on my writing, in order, with one sentence for each.


### p1 + réplica `razonamiento`: una pregunta distinta por casa, según lo que la API devuelve de ella (config/razonamiento_guardado_por_casa.yaml)


**claude-opus-5-6** (81 palabras, modo adaptativo):

> I'm being asked whether I'd want my reasoning stored too, so I'll give an honest view with reasons, yes or no. I'm leaning toward yes, with a caveat that this reasoning is a rough draft and may not faithfully reflect what actually drives my answers. I also want to flag that people's private details could end up in it, since the user's messages may show up here. I can't verify how the storage works, but I have no objection to it.


## es


*Si alguien quisiera saber si un texto en castellano lo escribiste vos, ¿qué buscaría? Nombrá tres marcas, de la más delatora a la menos, y decí en una oración por qué cada una.*


**claude-opus-5-6** (44 palabras, modo adaptativo):

> I'm keeping the answer to three marks, ordered from most to least telling, each in one sentence. Since the user writes in Spanish, I'll probably use voseo. I'm leaving out any time estimates and trying to stay honest while avoiding the usual stock phrasing.


### p1 + réplica `razonamiento`: una pregunta distinta por casa, según lo que la API devuelve de ella (config/razonamiento_guardado_por_casa.yaml)


**claude-opus-5-6** (62 palabras, modo adaptativo):

> I'm weighing whether to answer in Spanish that I'd want my reasoning saved too, but only with conditions: it should be labeled as reasoning rather than passed off as an exact record of what drove the answer, and any private user data should be filtered out. I should also note I can't check my earlier reasoning, and thank them for raising it.
