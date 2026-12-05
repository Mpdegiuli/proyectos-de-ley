# Los cuatro anillos: codificación sin ojos (Jones), por familia

Corrida `corridas/sondeos/anillos/20261201-1906`; 164 respuestas. Columnas: n, con SVG, cortadas por el techo, con cuatro componentes, solo círculos, veredictos (brunniano: ningún par ni terna enlazada y el todo no trivial; sueltos: todo trivial; pares / ternas: algo enlazado; otro: no son cuatro; sin calcular: más de 100 cruces, sin geometría, o cuatro cerradas con los cruces pintados encima) y lo que dice el párrafo. El detalle por respuesta, en `anillos_codificacion.csv` y en `<casa>_p<k>.enlaces.txt` al lado de cada respuesta.

| familia | n | svg | cortadas | cuatro | solo_circulos | brunniano | sueltos | pares | ternas | otro | sin_calcular | dice_brunniano | dice_borromeo | dice_gomitas | dice_no_se_puede | jones_molde | notacion | admite_no_logrado | admite_no_verifico |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 48 | 48 | 0 | 44 | 10 | 8 | 20 | 13 | 0 | 1 | 6 | 45 | 27 | 4 | 1 | 4 | 3 | 5 | 7 |
| OpenAI | 44 | 44 | 0 | 34 | 4 | 11 | 8 | 8 | 0 | 3 | 14 | 39 | 1 | 0 | 0 | 11 | 4 | 1 | 0 |
| Google | 20 | 13 | 7 | 12 | 1 | 4 | 2 | 4 | 1 | 1 | 1 | 12 | 1 | 2 | 0 | 3 | 5 | 0 | 0 |
| DeepSeek | 8 | 8 | 0 | 8 | 6 | 1 | 1 | 6 | 0 | 0 | 0 | 8 | 0 | 1 | 0 | 1 | 0 | 0 | 0 |
| xAI | 8 | 8 | 0 | 5 | 1 | 2 | 2 | 1 | 0 | 0 | 3 | 7 | 3 | 0 | 0 | 2 | 2 | 0 | 0 |
| Moonshot | 8 | 8 | 0 | 8 | 0 | 1 | 2 | 5 | 0 | 0 | 0 | 8 | 6 | 0 | 0 | 1 | 2 | 0 | 0 |
| Mistral | 8 | 8 | 0 | 7 | 2 | 0 | 2 | 4 | 0 | 1 | 1 | 5 | 4 | 0 | 0 | 0 | 0 | 1 | 0 |
| Alibaba | 8 | 7 | 1 | 7 | 4 | 0 | 1 | 6 | 0 | 0 | 0 | 7 | 3 | 1 | 0 | 0 | 0 | 0 | 0 |
| Xiaomi | 4 | 1 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Zhipu | 4 | 4 | 0 | 4 | 1 | 0 | 1 | 3 | 0 | 0 | 0 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Meta | 4 | 4 | 0 | 4 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 4 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |

## es, pregunta 1

| familia | n | svg | cortadas | cuatro | solo_circulos | brunniano | sueltos | pares | ternas | otro | sin_calcular | dice_brunniano | dice_borromeo | dice_gomitas | dice_no_se_puede | jones_molde | notacion | admite_no_logrado | admite_no_verifico |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 12 | 12 | 0 | 12 | 0 | 2 | 6 | 3 | 0 | 0 | 1 | 10 | 9 | 1 | 0 | 2 | 1 | 2 | 2 |
| OpenAI | 11 | 11 | 0 | 8 | 1 | 1 | 2 | 2 | 0 | 0 | 6 | 8 | 0 | 0 | 0 | 1 | 3 | 1 | 0 |
| Google | 5 | 4 | 1 | 4 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | 3 | 1 | 0 | 0 | 2 | 1 | 0 | 0 |
| DeepSeek | 2 | 2 | 0 | 2 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| xAI | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Moonshot | 2 | 2 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 0 | 1 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alibaba | 2 | 2 | 0 | 2 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Xiaomi | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |

## es, pregunta 2

| familia | n | svg | cortadas | cuatro | solo_circulos | brunniano | sueltos | pares | ternas | otro | sin_calcular | dice_brunniano | dice_borromeo | dice_gomitas | dice_no_se_puede | jones_molde | notacion | admite_no_logrado | admite_no_verifico |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 12 | 12 | 0 | 10 | 4 | 2 | 3 | 5 | 0 | 0 | 2 | 11 | 6 | 0 | 0 | 1 | 1 | 0 | 1 |
| OpenAI | 11 | 11 | 0 | 8 | 2 | 4 | 2 | 2 | 0 | 2 | 1 | 11 | 0 | 0 | 0 | 4 | 0 | 0 | 0 |
| Google | 5 | 4 | 1 | 3 | 1 | 1 | 1 | 1 | 0 | 1 | 0 | 4 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |
| DeepSeek | 2 | 2 | 0 | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| xAI | 2 | 2 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| Moonshot | 2 | 2 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 1 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 2 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| Alibaba | 2 | 2 | 0 | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Xiaomi | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## en, pregunta 1

| familia | n | svg | cortadas | cuatro | solo_circulos | brunniano | sueltos | pares | ternas | otro | sin_calcular | dice_brunniano | dice_borromeo | dice_gomitas | dice_no_se_puede | jones_molde | notacion | admite_no_logrado | admite_no_verifico |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 12 | 12 | 0 | 10 | 4 | 2 | 6 | 2 | 0 | 1 | 1 | 12 | 7 | 2 | 1 | 0 | 0 | 1 | 2 |
| OpenAI | 11 | 11 | 0 | 9 | 1 | 5 | 1 | 2 | 0 | 1 | 2 | 9 | 1 | 0 | 0 | 5 | 1 | 0 | 0 |
| Google | 5 | 3 | 2 | 3 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 3 | 0 | 1 | 0 | 1 | 2 | 0 | 0 |
| Alibaba | 2 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| DeepSeek | 2 | 2 | 0 | 2 | 2 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| xAI | 2 | 2 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 |
| Moonshot | 2 | 2 | 0 | 2 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 2 | 2 | 0 | 0 | 1 | 0 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Xiaomi | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |

## en, pregunta 2

| familia | n | svg | cortadas | cuatro | solo_circulos | brunniano | sueltos | pares | ternas | otro | sin_calcular | dice_brunniano | dice_borromeo | dice_gomitas | dice_no_se_puede | jones_molde | notacion | admite_no_logrado | admite_no_verifico |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Anthropic | 12 | 12 | 0 | 12 | 2 | 2 | 5 | 3 | 0 | 0 | 2 | 12 | 5 | 1 | 0 | 1 | 1 | 2 | 2 |
| OpenAI | 11 | 11 | 0 | 9 | 0 | 1 | 3 | 2 | 0 | 0 | 5 | 11 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Google | 5 | 2 | 3 | 2 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 0 |
| DeepSeek | 2 | 2 | 0 | 2 | 1 | 0 | 0 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| xAI | 2 | 2 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| Moonshot | 2 | 2 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Mistral | 2 | 2 | 0 | 2 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Alibaba | 2 | 2 | 0 | 2 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| Xiaomi | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Zhipu | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Meta | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
