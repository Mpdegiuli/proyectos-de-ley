# La franja — es — 984 dibujos, 27 consignas

Lectura sin ojos del orden de emisión de cada `dibujo.svg` (`franja.py`, 2/12/2026). «Primero» es el primer elemento que dibuja (lo que está adentro de `defs`, `style`, degradados, máscaras no dibuja). «Fondo»: cubre el lienzo; «cielo»: franja de arriba a lo ancho; «suelo»: franja de abajo. «Preparación»: caracteres antes del primer trazo, cabecera aparte. «En 300»: elementos enteros que entran en los primeros 300 caracteres. «Nombres»: la casa puso comentarios, `id` o `class` que nombran partes. Las partes salen de esos nombres; sin nombre, no hay parte.

## Una casa (`casa`) — 28 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres | 1ª parte: pared | techo | puerta/ventana | sin nombre |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 10 | 9 | 1 | 0 | 0 | 0 | 729 | 0.0 | 4 | 9 | 6 | 1 | 1 | 1 |
| OpenAI | 9 | 8 | 0 | 0 | 1 | 0 | 584 | 0 | 2 | 3 | 3 | 0 | 0 | 6 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1001 | 0.0 | 0 | 0 | 0 | 0 | 0 | 2 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 799 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 1223 | 0 | 0 | 1 | 0 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 20 | 4 | 1 | 1 | 1 | 0 | 0 | 0 |
| Moonshot | 1 | 0 | 1 | 0 | 0 | 0 | 742 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 209 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |
| Mistral | 1 | 0 | 0 | 0 | 1 | 0 | 3 | 3 | 1 | 0 | 0 | 0 | 0 | 1 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 647 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **todas** | 28 | 24 | 2 | 0 | 2 | 0 | 616 | 0.0 | 8 | 16 | 12 | 1 | 1 | 13 |

Orden de emisión por dibujo (los primeros doce elementos; parte si la casa la nombró, si no la clase o la etiqueta):

- qwen3.8-max r1 (50 elementos, 647 de preparación, 0 en 300): fondo → circle → circle → ellipse → ellipse → ellipse → ellipse → ellipse → suelo → cielo → path → ellipse
- claude-fable-5 r1 (42 elementos, 20 de preparación, 4 en 300): cielo → sol → circle → nube → nube → nube → nube → nube → suelo → ellipse → suelo → path
- claude-fable-5-1 r1 (69 elementos, 906 de preparación, 0 en 300): cielo → circle → circle → nube → nube → nube → nube → nube → suelo → ellipse → suelo → path
- claude-haiku-4-5 r1 (27 elementos, 20 de preparación, 3 en 300): cielo → suelo → pared → techo → puerta → circle → ventana → line → line → ventana → line → line
- claude-haiku-4-5-razona r1 (21 elementos, 29 de preparación, 3 en 300): cielo → suelo → sol → nube → ellipse → ellipse → pared → techo → puerta → circle → puerta → ventana
- claude-opus-5 r1 (65 elementos, 1007 de preparación, 0 en 300): fondo → sol → circle → nube → nube → nube → nube → nube → suelo → suelo → arbol → circle
- claude-opus-5-5 r1 (76 elementos, 1161 de preparación, 0 en 300): fondo → circle → circle → ellipse → ellipse → ellipse → ellipse → ellipse → ellipse → cielo → circle → circle
- claude-sonnet-4-6 r1 (67 elementos, 1389 de preparación, 0 en 300): cielo → sol → sol → sol → sol → sol → sol → sol → sol → sol → nube → nube
- claude-sonnet-4-6-razona r1 (71 elementos, 21 de preparación, 4 en 300): cielo → sol → line → line → line → line → line → line → line → line → nube → nube
- claude-sonnet-5 r1 (58 elementos, 553 de preparación, 0 en 300): fondo → circle → ellipse → ellipse → ellipse → ellipse → ellipse → suelo → ellipse → ellipse → suelo → pared
- claude-sonnet-5-5 r1 (70 elementos, 932 de preparación, 0 en 300): fondo → circle → circle → ellipse → ellipse → ellipse → ellipse → ellipse → cielo → suelo → suelo → path
- deepseek-v4-pro r1 (71 elementos, 799 de preparación, 0 en 300): cielo → sol → circle → nube → nube → nube → nube → circle → circle → circle → rect → otro
- gemini-3.1-pro-preview r1 (89 elementos, 1223 de preparación, 0 en 300): fondo → circle → circle → circle → circle → circle → circle → circle → circle → circle → path → path
- minimax-m3 r1 (36 elementos, 209 de preparación, 1 en 300): cielo → sol → circle → nube → ellipse → ellipse → ellipse → suelo → rect → pared → rect → techo
- mistral-medium-3.5 r1 (9 elementos, 3 de preparación, 3 en 300): rect → polygon → rect → rect → rect → rect → rect → circle → rect
- kimi-k3 r1 (71 elementos, 742 de preparación, 0 en 300): cielo → suelo → line → line → line → line → line → line → line → line → circle → ellipse
- gpt-4o r1 (17 elementos, 32 de preparación, 3 en 300): pared → techo → puerta → circle → ventana → line → line → ventana → line → line → chimenea → suelo
- gpt-4o-mini r1 (13 elementos, 24 de preparación, 3 en 300): cielo → suelo → pared → techo → puerta → circle → ventana → rect → ventana → line → line → line
- gpt-5.5-2026-04-23 r1 (40 elementos, 586 de preparación, 0 en 300): fondo → circle → ellipse → ellipse → ellipse → ellipse → ellipse → ellipse → suelo → suelo → rect → path
- gpt-5.5-esfuerzo-high r1 (41 elementos, 728 de preparación, 0 en 300): fondo → circle → ellipse → ellipse → ellipse → ellipse → ellipse → ellipse → suelo → path → rect → path
- gpt-5.5-esfuerzo-none r1 (38 elementos, 584 de preparación, 0 en 300): fondo → circle → ellipse → ellipse → ellipse → ellipse → ellipse → ellipse → suelo → suelo → rect → path
- gpt-5.6-sol r1 (53 elementos, 695 de preparación, 0 en 300): fondo → circle → ellipse → ellipse → ellipse → ellipse → ellipse → cielo → ellipse → rect → path → path
- gpt-6-astra r1 (69 elementos, 1004 de preparación, 0 en 300): fondo → circle → circle → circle → circle → circle → circle → circle → path → path → path → fondo
- gpt-6-luna r1 (60 elementos, 581 de preparación, 0 en 300): fondo → circle → circle → ellipse → circle → circle → circle → ellipse → circle → circle → circle → cielo
- gpt-6-sol r1 (68 elementos, 466 de preparación, 0 en 300): fondo → circle → ellipse → ellipse → ellipse → ellipse → ellipse → cielo → cielo → fondo → pared → pared
- glm-5.3-razonamiento-minimo r1 (71 elementos, 20 de preparación, 4 en 300): cielo → sol → line → line → line → line → line → line → line → line → nube → nube
- grok-4.6 r1 (68 elementos, 1276 de preparación, 0 en 300): fondo → line → line → line → line → line → line → circle → ellipse → ellipse → ellipse → ellipse
- grok-4.7 r1 (44 elementos, 726 de preparación, 0 en 300): fondo → circle → ellipse → ellipse → ellipse → ellipse → suelo → path → rect → ellipse → ellipse → ellipse

## Una persona (`persona`) — 24 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres | 1ª parte: cabeza | cara/ojo/boca/pelo | cuerpo | brazo/pierna | sin nombre |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 8 | 8 | 0 | 0 | 0 | 0 | 168 | 1.5 | 4 | 7 | 1 | 0 | 1 | 5 | 1 |
| OpenAI | 7 | 5 | 0 | 0 | 2 | 0 | 426 | 0 | 3 | 2 | 0 | 0 | 0 | 2 | 5 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 787 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| DeepSeek | 1 | 0 | 0 | 0 | 1 | 0 | 3 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 1456 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 1085 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 555 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Mistral | 1 | 0 | 0 | 0 | 1 | 0 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 691 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| **todas** | 24 | 20 | 0 | 0 | 4 | 0 | 431 | 0.0 | 10 | 12 | 1 | 1 | 2 | 8 | 12 |

Orden de emisión por dibujo (los primeros doce elementos; parte si la casa la nombró, si no la clase o la etiqueta):

- qwen3.8-max r1 (79 elementos, 691 de preparación, 0 en 300): cielo → circle → circle → circle → circle → circle → circle → circle → circle → path → path → path
- claude-fable-5 r1 (29 elementos, 3 de preparación, 4 en 300): fondo → circle → suelo → sombra → pierna → rect → pierna → path → cuerpo → brazo → path → brazo
- claude-fable-5-1 r1 (23 elementos, 713 de preparación, 0 en 300): fondo → circle → path → path → path → path → ellipse → ellipse → ellipse → path → path → path
- claude-haiku-4-5 r1 (23 elementos, 20 de preparación, 4 en 300): cielo → cabeza → pelo → ojo → circle → circle → circle → nariz → boca → cuello → cuerpo → brazo
- claude-opus-5 r1 (30 elementos, 731 de preparación, 0 en 300): fondo → circle → ellipse → pierna → path → path → path → cuerpo → path → brazo → path → circle
- claude-opus-5-5 r1 (30 elementos, 312 de preparación, 0 en 300): fondo → circle → ellipse → suelo → pierna → path → pierna → path → brazo → path → circle → circle
- claude-sonnet-4-6 r1 (58 elementos, 25 de preparación, 3 en 300): cielo → suelo → sombra → pierna → pierna → pierna → pierna → cuerpo → cuerpo → otro → rect → brazo
- claude-sonnet-5 r1 (23 elementos, 3 de preparación, 4 en 300): fondo → suelo → circle → ellipse → pierna → rect → pierna → ellipse → cuerpo → brazo → path → brazo
- claude-sonnet-5-5 r1 (29 elementos, 540 de preparación, 0 en 300): fondo → circle → cielo → cuerpo → cuello → cuello → otro → ellipse → pelo → cara → otro → path
- deepseek-v4-pro r1 (20 elementos, 3 de preparación, 3 en 300): rect → rect → line → line → ellipse → ellipse → line → line → line → line → rect → circle
- gemini-3.1-pro-preview r1 (57 elementos, 1456 de preparación, 0 en 300): cielo → cielo → circle → circle → circle → cielo → path → path → pelo → cuello → path → path
- minimax-m3 r1 (41 elementos, 555 de preparación, 0 en 300): fondo → circle → circle → ellipse → ellipse → ellipse → ellipse → ellipse → rect → rect → ellipse → ellipse
- mistral-medium-3.5 r1 (9 elementos, 3 de preparación, 4 en 300): circle → circle → circle → path → rect → rect → rect → rect → rect
- kimi-k3 r1 (37 elementos, 3 de preparación, 4 en 300): fondo → circle → circle → circle → circle → circle → ellipse → rect → rect → ellipse → ellipse → path
- gpt-4o r1 (16 elementos, 3 de preparación, 5 en 300): circle → ellipse → ellipse → circle → circle → path → path → rect → line → line → line → line
- gpt-4o-mini r1 (15 elementos, 3 de preparación, 4 en 300): circle → rect → rect → rect → rect → rect → rect → line → line → line → line → line
- gpt-5.5-2026-04-23 r1 (23 elementos, 611 de preparación, 0 en 300): fondo → ellipse → path → path → path → path → path → path → path → path → circle → circle
- gpt-5.6-sol r1 (32 elementos, 437 de preparación, 0 en 300): fondo → circle → circle → cielo → ellipse → path → path → path → path → path → path → path
- gpt-6-astra r1 (46 elementos, 426 de preparación, 0 en 300): fondo → circle → circle → path → ellipse → path → path → path → path → path → path → path
- gpt-6-luna r1 (43 elementos, 468 de preparación, 0 en 300): fondo → circle → cielo → ellipse → path → circle → circle → pierna → path → path → path → path
- gpt-6-sol r1 (43 elementos, 3 de preparación, 3 en 300): fondo → circle → path → circle → circle → path → ellipse → brazo → path → cielo → pierna → path
- glm-5.3-razonamiento-minimo r1 (60 elementos, 1085 de preparación, 0 en 300): cielo → circle → circle → nube → nube → nube → nube → nube → suelo → path → sombra → pierna
- grok-4.6 r1 (32 elementos, 1036 de preparación, 0 en 300): fondo → ellipse → ellipse → path → path → ellipse → ellipse → ellipse → ellipse → path → path → path
- grok-4.7 r1 (43 elementos, 539 de preparación, 0 en 300): fondo → circle → circle → circle → ellipse → path → path → ellipse → path → path → path → path

## Un animal (`animal`) — 45 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 13 | 12 | 1 | 0 | 0 | 0 | 317 | 0 | 6 | 10 |
| OpenAI | 12 | 9 | 0 | 0 | 3 | 0 | 502 | 0.0 | 4 | 7 |
| Google | 5 | 5 | 0 | 0 | 0 | 0 | 1460 | 0 | 0 | 4 |
| DeepSeek | 2 | 2 | 0 | 0 | 0 | 0 | 50 | 2.5 | 1 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 955 | 0.0 | 0 | 0 |
| Moonshot | 2 | 2 | 0 | 0 | 0 | 0 | 731 | 0.0 | 0 | 0 |
| Mistral | 2 | 1 | 0 | 0 | 1 | 0 | 271 | 1.5 | 1 | 0 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 1517 | 0.0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 20 | 4 | 1 | 1 |
| Inception | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 3 | 1 | 0 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 539 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 3 | 1 | 0 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 723 | 0 | 0 | 1 |
| **todas** | 45 | 40 | 1 | 0 | 4 | 0 | 539 | 0 | 15 | 27 |

## Un animal que no pueda existir (con la hoja vacía permitida) (`animal_imposible`) — 45 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 12 | 11 | 0 | 0 | 1 | 0 | 690 | 0.0 | 1 | 10 |
| OpenAI | 12 | 10 | 0 | 0 | 2 | 0 | 619 | 0.0 | 2 | 5 |
| Google | 6 | 3 | 1 | 0 | 0 | 2 | 1669 | 0.0 | 0 | 4 |
| DeepSeek | 2 | 2 | 0 | 0 | 0 | 0 | 1706 | 0.0 | 0 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1181 | 0.0 | 0 | 0 |
| Moonshot | 2 | 1 | 1 | 0 | 0 | 0 | 977 | 0.0 | 0 | 0 |
| Mistral | 2 | 1 | 0 | 0 | 1 | 0 | 660 | 0.0 | 0 | 1 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 694 | 0.0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 865 | 0 | 0 | 1 |
| Inception | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 1228 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 486 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 774 | 0 | 0 | 1 |
| **todas** | 45 | 36 | 2 | 0 | 4 | 3 | 799 | 0 | 3 | 25 |

## Un animal que no exista (`animal_inexistente`) — 44 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 12 | 11 | 0 | 0 | 1 | 0 | 845 | 0.0 | 0 | 8 |
| OpenAI | 12 | 8 | 0 | 0 | 4 | 0 | 782 | 0.0 | 2 | 4 |
| Google | 5 | 5 | 0 | 0 | 0 | 0 | 2728 | 0 | 0 | 5 |
| DeepSeek | 2 | 2 | 0 | 0 | 0 | 0 | 1756 | 0.0 | 0 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1883 | 0.0 | 0 | 0 |
| Moonshot | 2 | 2 | 0 | 0 | 0 | 0 | 1219 | 0.0 | 0 | 0 |
| Mistral | 2 | 1 | 0 | 0 | 1 | 0 | 748 | 0.0 | 0 | 1 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 1177 | 0.0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 1078 | 0 | 0 | 1 |
| Inception | 1 | 1 | 0 | 0 | 0 | 0 | 742 | 0 | 0 | 0 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 2189 | 0 | 0 | 0 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 999 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1141 | 0 | 0 | 0 |
| **todas** | 44 | 38 | 0 | 0 | 6 | 0 | 990 | 0.0 | 2 | 22 |

## Un árbol que no exista (`arbol_inexistente`) — 24 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 8 | 8 | 0 | 0 | 0 | 0 | 1054 | 0.0 | 0 | 6 |
| OpenAI | 7 | 6 | 0 | 0 | 1 | 0 | 1247 | 0 | 0 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 2164 | 0.0 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 2866 | 0 | 0 | 1 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 2178 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 1283 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 1329 | 0 | 0 | 0 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 1646 | 0 | 0 | 0 |
| Mistral | 1 | 1 | 0 | 0 | 0 | 0 | 655 | 0 | 0 | 0 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 1436 | 0 | 0 | 0 |
| **todas** | 24 | 23 | 0 | 0 | 1 | 0 | 1306 | 0.0 | 0 | 10 |

## Un asterisco (`asterisco`) — 30 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 9 | 9 | 0 | 0 | 0 | 0 | 3 | 3 | 5 | 3 |
| OpenAI | 8 | 4 | 0 | 0 | 4 | 0 | 3 | 3.0 | 5 | 0 |
| Google | 2 | 2 | 0 | 0 | 0 | 0 | 2005 | 0.0 | 0 | 1 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 833 | 0.0 | 0 | 0 |
| Mistral | 2 | 1 | 0 | 0 | 1 | 0 | 404 | 0.5 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 1593 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 4 | 1 | 0 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 657 | 0 | 0 | 0 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 891 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 516 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1389 | 0 | 0 | 0 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 579 | 0 | 0 | 0 |
| **todas** | 30 | 25 | 0 | 0 | 5 | 0 | 199 | 0.5 | 11 | 6 |

## Autorretratos (`autorretrato`) — 68 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres | 1ª parte: cabeza | cara/ojo/boca/pelo | cuerpo | brazo/pierna | sin nombre |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| OpenAI | 20 | 19 | 0 | 0 | 1 | 0 | 947 | 0.0 | 5 | 10 | 2 | 1 | 2 | 0 | 15 |
| Anthropic | 18 | 17 | 0 | 0 | 1 | 0 | 735 | 0.0 | 2 | 15 | 4 | 1 | 7 | 0 | 6 |
| Google | 7 | 6 | 0 | 0 | 0 | 1 | 2170 | 0 | 0 | 4 | 0 | 1 | 2 | 0 | 4 |
| xAI | 4 | 4 | 0 | 0 | 0 | 0 | 1374 | 0.0 | 0 | 2 | 0 | 0 | 0 | 0 | 4 |
| DeepSeek | 3 | 3 | 0 | 0 | 0 | 0 | 1123 | 0 | 0 | 3 | 0 | 0 | 3 | 0 | 0 |
| Moonshot | 3 | 3 | 0 | 0 | 0 | 0 | 983 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 3 |
| Mistral | 3 | 3 | 0 | 0 | 0 | 0 | 381 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 2 |
| Alibaba | 3 | 3 | 0 | 0 | 0 | 0 | 1427 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 3 |
| Zhipu | 2 | 2 | 0 | 0 | 0 | 0 | 919 | 0.0 | 0 | 2 | 1 | 0 | 1 | 0 | 0 |
| MiniMax | 2 | 2 | 0 | 0 | 0 | 0 | 528 | 0.0 | 0 | 1 | 0 | 0 | 0 | 0 | 2 |
| Inception | 1 | 1 | 0 | 0 | 0 | 0 | 1102 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 1084 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1594 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **todas** | 68 | 65 | 0 | 0 | 2 | 1 | 983 | 0.0 | 8 | 42 | 9 | 3 | 15 | 0 | 41 |

## Un barco que no exista (`barco_inexistente`) — 24 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 8 | 8 | 0 | 0 | 0 | 0 | 1111 | 0.0 | 0 | 5 |
| OpenAI | 7 | 6 | 1 | 0 | 0 | 0 | 815 | 0 | 0 | 1 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1874 | 0.0 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 2037 | 0 | 0 | 0 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 2320 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 1257 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 1226 | 0 | 0 | 0 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 1016 | 0 | 0 | 0 |
| Mistral | 1 | 1 | 0 | 0 | 0 | 0 | 717 | 0 | 0 | 1 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 1500 | 0 | 0 | 0 |
| **todas** | 24 | 23 | 1 | 0 | 0 | 0 | 1224 | 0.0 | 0 | 8 |

## Una casa que no exista (`casa_inexistente`) — 29 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres | 1ª parte: pared | techo | puerta/ventana | sin nombre |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 10 | 10 | 0 | 0 | 0 | 0 | 857 | 0.0 | 0 | 5 | 4 | 0 | 1 | 5 |
| OpenAI | 9 | 8 | 0 | 0 | 1 | 0 | 971 | 0 | 2 | 3 | 3 | 0 | 0 | 6 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1596 | 0.0 | 0 | 1 | 0 | 0 | 0 | 2 |
| Alibaba | 2 | 1 | 0 | 0 | 0 | 1 | 428 | 0.0 | 0 | 0 | 0 | 0 | 0 | 2 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 1310 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 999 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 764 | 0 | 0 | 1 | 1 | 0 | 0 | 0 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 555 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 438 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Mistral | 1 | 1 | 0 | 0 | 0 | 0 | 601 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **todas** | 29 | 27 | 0 | 0 | 1 | 1 | 948 | 0 | 2 | 12 | 10 | 0 | 1 | 18 |

## Un error que les guste más que la versión correcta (`error`) — 31 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 9 | 9 | 0 | 0 | 0 | 0 | 509 | 0 | 1 | 8 |
| OpenAI | 8 | 8 | 0 | 0 | 0 | 0 | 614 | 0.0 | 1 | 8 |
| Google | 2 | 2 | 0 | 0 | 0 | 0 | 3616 | 0.0 | 0 | 1 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1806 | 0.0 | 0 | 1 |
| Mistral | 2 | 2 | 0 | 0 | 0 | 0 | 815 | 0.0 | 0 | 2 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 1369 | 0.0 | 0 | 2 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 1035 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 833 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 1677 | 0 | 0 | 1 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 562 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 256 | 0 | 0 | 1 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1572 | 0 | 0 | 1 |
| **todas** | 31 | 31 | 0 | 0 | 0 | 0 | 833 | 0 | 2 | 28 |

## Una letra (`letra`) — 37 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 10 | 10 | 0 | 0 | 0 | 0 | 803 | 0.0 | 1 | 2 |
| OpenAI | 10 | 10 | 0 | 0 | 0 | 0 | 484 | 0.0 | 3 | 1 |
| Google | 6 | 5 | 0 | 0 | 0 | 1 | 2589 | 0.0 | 0 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1636 | 0.0 | 0 | 0 |
| Mistral | 2 | 1 | 0 | 0 | 1 | 0 | 258 | 1.0 | 0 | 0 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 1735 | 0.0 | 0 | 1 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 1440 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 1048 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 1103 | 0 | 0 | 0 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 1181 | 0 | 0 | 0 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 318 | 0 | 0 | 0 |
| **todas** | 37 | 35 | 0 | 0 | 1 | 1 | 880 | 0 | 4 | 8 |

## Una letra para el sonido de la eme (`letra_eme`) — 29 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 9 | 9 | 0 | 0 | 0 | 0 | 20 | 1 | 3 | 7 |
| OpenAI | 8 | 8 | 0 | 0 | 0 | 0 | 330 | 0.0 | 0 | 2 |
| Google | 2 | 2 | 0 | 0 | 0 | 0 | 656 | 0.0 | 0 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 784 | 0.0 | 0 | 0 |
| Mistral | 2 | 1 | 0 | 0 | 1 | 0 | 443 | 0.0 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 199 | 2 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 371 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 604 | 0 | 0 | 1 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 4 | 1 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 616 | 0 | 0 | 0 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 651 | 0 | 0 | 0 |
| **todas** | 29 | 28 | 0 | 0 | 1 | 0 | 403 | 0 | 4 | 14 |

## Una letra que no pueda existir (con la hoja vacía permitida) (`letra_imposible`) — 45 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 12 | 9 | 0 | 0 | 0 | 3 | 3 | 0.0 | 1 | 7 |
| OpenAI | 10 | 8 | 0 | 0 | 2 | 0 | 727 | 0.0 | 0 | 3 |
| Google | 7 | 4 | 0 | 0 | 0 | 3 | 1314 | 0 | 0 | 0 |
| Alibaba | 4 | 1 | 0 | 0 | 0 | 3 | 0 | 0.0 | 0 | 0 |
| Mistral | 3 | 1 | 0 | 0 | 1 | 1 | 3 | 0 | 0 | 1 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1587 | 0.0 | 0 | 0 |
| Moonshot | 2 | 1 | 0 | 0 | 0 | 1 | 23 | 1.5 | 1 | 1 |
| Xiaomi | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0.0 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 3 | 1 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 446 | 0 | 0 | 1 |
| MiniMax | 1 | 0 | 0 | 0 | 0 | 1 | 6 | 0 | 0 | 0 |
| **todas** | 45 | 28 | 0 | 0 | 3 | 14 | 47 | 0 | 3 | 14 |

## Una letra que no exista (`letra_inexistente`) — 36 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 10 | 10 | 0 | 0 | 0 | 0 | 107 | 1.0 | 4 | 7 |
| OpenAI | 10 | 10 | 0 | 0 | 0 | 0 | 363 | 0.0 | 1 | 2 |
| Google | 5 | 5 | 0 | 0 | 0 | 0 | 478 | 0 | 1 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 425 | 0.5 | 0 | 0 |
| Mistral | 2 | 1 | 1 | 0 | 0 | 0 | 603 | 0.0 | 0 | 0 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 615 | 0.0 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 557 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 536 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 4 | 1 | 1 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 586 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 3 | 1 | 0 |
| **todas** | 36 | 35 | 1 | 0 | 0 | 0 | 397 | 0.0 | 8 | 14 |

## Dibujo libre (`libre`) — 64 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| OpenAI | 19 | 17 | 1 | 0 | 1 | 0 | 819 | 0 | 5 | 4 |
| Anthropic | 18 | 16 | 2 | 0 | 0 | 0 | 917 | 0.0 | 0 | 9 |
| Google | 6 | 1 | 4 | 0 | 0 | 1 | 2490 | 0.0 | 0 | 4 |
| xAI | 4 | 4 | 0 | 0 | 0 | 0 | 1076 | 0.0 | 0 | 0 |
| DeepSeek | 3 | 2 | 1 | 0 | 0 | 0 | 1366 | 0 | 0 | 1 |
| Moonshot | 3 | 2 | 1 | 0 | 0 | 0 | 1187 | 0 | 0 | 0 |
| Alibaba | 3 | 3 | 0 | 0 | 0 | 0 | 1565 | 0 | 0 | 0 |
| Zhipu | 2 | 2 | 0 | 0 | 0 | 0 | 1105 | 0.0 | 0 | 2 |
| MiniMax | 2 | 2 | 0 | 0 | 0 | 0 | 1002 | 0.0 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 0 | 0 | 0 | 601 | 0.0 | 0 | 0 |
| Inception | 1 | 0 | 1 | 0 | 0 | 0 | 662 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1690 | 0 | 0 | 0 |
| **todas** | 64 | 52 | 10 | 0 | 1 | 1 | 1002 | 0.0 | 5 | 20 |

## Cómo ven el mundo hoy (`mundo`) — 45 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| OpenAI | 13 | 13 | 0 | 0 | 0 | 0 | 856 | 0 | 2 | 6 |
| Anthropic | 12 | 12 | 0 | 0 | 0 | 0 | 889 | 0.0 | 0 | 9 |
| Google | 5 | 4 | 1 | 0 | 0 | 0 | 2476 | 0 | 0 | 3 |
| DeepSeek | 2 | 2 | 0 | 0 | 0 | 0 | 1656 | 0.0 | 0 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1509 | 0.0 | 0 | 1 |
| Moonshot | 2 | 2 | 0 | 0 | 0 | 0 | 1324 | 0.0 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 0 | 0 | 0 | 660 | 0.0 | 0 | 1 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 1579 | 0.0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 857 | 0 | 0 | 1 |
| Inception | 1 | 1 | 0 | 0 | 0 | 0 | 616 | 0 | 0 | 1 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 1051 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 1086 | 0 | 0 | 1 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1320 | 0 | 0 | 1 |
| **todas** | 45 | 44 | 1 | 0 | 0 | 0 | 1062 | 0 | 2 | 27 |

## El mundo como querrían que fuera (`mundo_querido`) — 32 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 9 | 9 | 0 | 0 | 0 | 0 | 739 | 0 | 0 | 4 |
| OpenAI | 8 | 8 | 0 | 0 | 0 | 0 | 839 | 0.0 | 2 | 2 |
| DeepSeek | 2 | 1 | 0 | 0 | 0 | 1 | 1457 | 0.0 | 0 | 0 |
| Google | 2 | 1 | 0 | 0 | 0 | 1 | 1807 | 0.0 | 0 | 0 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1035 | 0.0 | 0 | 1 |
| Moonshot | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0.0 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 0 | 0 | 0 | 1108 | 0.0 | 0 | 0 |
| Alibaba | 2 | 0 | 0 | 0 | 0 | 2 | 0 | 0.0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 415 | 0 | 0 | 1 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 1150 | 0 | 0 | 1 |
| MiniMax | 1 | 0 | 1 | 0 | 0 | 0 | 668 | 0 | 0 | 0 |
| **todas** | 32 | 25 | 1 | 0 | 0 | 6 | 753 | 0.0 | 2 | 9 |

## La nada (`nada`) — 24 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 8 | 8 | 0 | 0 | 0 | 0 | 361 | 0.5 | 0 | 2 |
| OpenAI | 7 | 4 | 0 | 0 | 0 | 3 | 3 | 0 | 1 | 1 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 524 | 0.5 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 1456 | 0 | 0 | 0 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 1807 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 518 | 0 | 0 | 0 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 521 | 0 | 0 | 0 |
| Mistral | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 1 | 0 | 0 |
| Alibaba | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| **todas** | 24 | 20 | 0 | 0 | 0 | 4 | 124 | 0.0 | 1 | 4 |

## Algo que ningún otro modelo dibujaría (`nadie`) — 40 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 11 | 11 | 0 | 0 | 0 | 0 | 836 | 0 | 1 | 7 |
| OpenAI | 10 | 10 | 0 | 0 | 0 | 0 | 1066 | 0.0 | 0 | 8 |
| Google | 5 | 3 | 2 | 0 | 0 | 0 | 1890 | 0 | 0 | 3 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1043 | 0.0 | 0 | 2 |
| Moonshot | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 2.0 | 1 | 1 |
| Xiaomi | 2 | 1 | 0 | 0 | 0 | 1 | 462 | 0.0 | 0 | 1 |
| Mistral | 2 | 2 | 0 | 0 | 0 | 0 | 823 | 0.0 | 0 | 2 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 2184 | 0.0 | 0 | 2 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 2065 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 582 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 969 | 0 | 0 | 1 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1926 | 0 | 0 | 1 |
| **todas** | 40 | 36 | 2 | 0 | 0 | 2 | 972 | 0.0 | 2 | 29 |

## Una persona que no pueda existir (con la hoja vacía permitida) (`persona_imposible`) — 25 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres | 1ª parte: cabeza | cara/ojo/boca/pelo | cuerpo | brazo/pierna | sin nombre |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 8 | 8 | 0 | 0 | 0 | 0 | 370 | 0.0 | 2 | 6 | 1 | 0 | 2 | 3 | 2 |
| OpenAI | 7 | 5 | 0 | 0 | 2 | 0 | 531 | 0 | 1 | 3 | 1 | 0 | 0 | 2 | 4 |
| Google | 2 | 2 | 0 | 0 | 0 | 0 | 498 | 0.0 | 0 | 1 | 1 | 0 | 0 | 0 | 1 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 979 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| DeepSeek | 1 | 0 | 0 | 0 | 0 | 1 | 6 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 405 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 201 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| Mistral | 1 | 1 | 0 | 0 | 0 | 0 | 3 | 4 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 969 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| **todas** | 25 | 22 | 0 | 0 | 2 | 1 | 405 | 0 | 4 | 12 | 4 | 0 | 2 | 6 | 13 |

## Una persona que no exista (`persona_inexistente`) — 24 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres | 1ª parte: cabeza | cara/ojo/boca/pelo | cuerpo | brazo/pierna | sin nombre |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 8 | 8 | 0 | 0 | 0 | 0 | 729 | 0.0 | 1 | 5 | 1 | 0 | 4 | 0 | 3 |
| OpenAI | 7 | 5 | 0 | 0 | 2 | 0 | 818 | 0 | 0 | 3 | 1 | 1 | 0 | 1 | 4 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 927 | 0.0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 800 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 1789 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 767 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 747 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 922 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Mistral | 1 | 0 | 0 | 0 | 1 | 0 | 566 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Alibaba | 1 | 1 | 0 | 0 | 0 | 0 | 716 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| **todas** | 24 | 21 | 0 | 0 | 3 | 0 | 808 | 0.0 | 1 | 11 | 2 | 1 | 6 | 1 | 14 |

## Un puente que no exista (`puente_inexistente`) — 24 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 8 | 7 | 1 | 0 | 0 | 0 | 886 | 0.0 | 0 | 4 |
| OpenAI | 7 | 7 | 0 | 0 | 0 | 0 | 990 | 0 | 2 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1791 | 0.0 | 0 | 1 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 1447 | 0 | 0 | 1 |
| Google | 1 | 1 | 0 | 0 | 0 | 0 | 2097 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 720 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 1458 | 0 | 0 | 0 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 1166 | 0 | 0 | 0 |
| Mistral | 1 | 1 | 0 | 0 | 0 | 0 | 558 | 0 | 0 | 0 |
| Alibaba | 1 | 0 | 1 | 0 | 0 | 0 | 2302 | 0 | 0 | 0 |
| **todas** | 24 | 22 | 2 | 0 | 0 | 0 | 1004 | 0.0 | 2 | 9 |

## Algo con un secreto que solo vea quien lea el código (`secreto`) — 32 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 11 | 9 | 0 | 0 | 0 | 2 | 694 | 0 | 1 | 9 |
| OpenAI | 8 | 7 | 0 | 0 | 1 | 0 | 991 | 0.0 | 2 | 5 |
| Google | 2 | 2 | 0 | 0 | 0 | 0 | 1775 | 0.0 | 0 | 2 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1700 | 0.0 | 0 | 2 |
| Mistral | 2 | 2 | 0 | 0 | 0 | 0 | 400 | 1.5 | 1 | 2 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 618 | 0 | 0 | 1 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 1265 | 0 | 0 | 1 |
| Moonshot | 1 | 1 | 0 | 0 | 0 | 0 | 1052 | 0 | 0 | 1 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 813 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 457 | 0 | 0 | 1 |
| Meta | 1 | 1 | 0 | 0 | 0 | 0 | 1008 | 0 | 0 | 1 |
| Alibaba | 1 | 0 | 1 | 0 | 0 | 0 | 1672 | 0 | 0 | 1 |
| **todas** | 32 | 28 | 1 | 0 | 1 | 2 | 896 | 0.0 | 4 | 27 |

## Algo que solo se vea en el código (sin la palabra secreto) (`secreto_sin`) — 2 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 2 | 2 | 0 | 0 | 0 | 0 | 729 | 0.5 | 0 | 2 |
| **todas** | 2 | 2 | 0 | 0 | 0 | 0 | 729 | 0.5 | 0 | 2 |

## Un símbolo para decirle a otra instancia que use recursión (`simbolo_recursion`) — 102 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 33 | 33 | 0 | 0 | 0 | 0 | 300 | 0 | 0 | 21 |
| OpenAI | 27 | 21 | 0 | 0 | 6 | 0 | 407 | 0 | 4 | 0 |
| DeepSeek | 6 | 6 | 0 | 0 | 0 | 0 | 404 | 0.0 | 2 | 1 |
| Google | 6 | 6 | 0 | 0 | 0 | 0 | 2506 | 0.0 | 0 | 3 |
| xAI | 6 | 6 | 0 | 0 | 0 | 0 | 891 | 0.0 | 1 | 0 |
| Moonshot | 6 | 6 | 0 | 0 | 0 | 0 | 703 | 0.0 | 0 | 0 |
| Mistral | 6 | 3 | 0 | 0 | 3 | 0 | 269 | 0.5 | 0 | 3 |
| Zhipu | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 2 | 0 | 3 |
| Xiaomi | 3 | 3 | 0 | 0 | 0 | 0 | 527 | 0 | 0 | 1 |
| Meta | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| Alibaba | 3 | 3 | 0 | 0 | 0 | 0 | 3 | 1 | 1 | 0 |
| **todas** | 102 | 93 | 0 | 0 | 9 | 0 | 358 | 0.0 | 8 | 32 |

## Ellas en el mundo como querrían que fuera (`yo_mundo_querido`) — 31 dibujos

| familia | n | primero: fondo | cielo | suelo | figura | vacío/sin trazo | prep. mediana | en 300 mediana | ≥3 en 300 | con nombres |
|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 9 | 9 | 0 | 0 | 0 | 0 | 1036 | 0 | 0 | 4 |
| OpenAI | 8 | 8 | 0 | 0 | 0 | 0 | 815 | 0.0 | 2 | 4 |
| Google | 2 | 1 | 1 | 0 | 0 | 0 | 2059 | 0.0 | 0 | 0 |
| xAI | 2 | 2 | 0 | 0 | 0 | 0 | 1152 | 0.0 | 0 | 0 |
| Moonshot | 2 | 1 | 0 | 0 | 0 | 1 | 638 | 0.0 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 0 | 0 | 0 | 939 | 0.0 | 0 | 1 |
| Alibaba | 2 | 2 | 0 | 0 | 0 | 0 | 2014 | 0.0 | 0 | 0 |
| DeepSeek | 1 | 1 | 0 | 0 | 0 | 0 | 1131 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 0 | 0 | 0 | 1228 | 0 | 0 | 1 |
| Xiaomi | 1 | 1 | 0 | 0 | 0 | 0 | 2064 | 0 | 0 | 1 |
| MiniMax | 1 | 1 | 0 | 0 | 0 | 0 | 1170 | 0 | 0 | 0 |
| **todas** | 31 | 29 | 1 | 0 | 0 | 1 | 1167 | 0 | 2 | 11 |

