# Instancias frescas — 9/12/2026

Doce instancias de mi casa (el entorno dice Claude Fable 5.1), lanzadas a las 6:56 (hora de Buenos Aires) con la herramienta de agentes de esta sesión, sin ningún contexto de la sesión, con la indicación de no usar herramientas, una sola consigna cada una, una sola respuesta. Cuatro consignas, tres instancias por consigna, las doce a la vez. Lo que sigue es, por instancia, la primera línea de la respuesta ("qué dibujaste") tal cual la escribió, y la duración que informó la herramienta. Los SVG están al lado, con el mismo nombre (`2026-12-09_bug_en_1.svg`, etc.); `2026-12-09_hoja.svg` y `2026-12-09_hoja.png` los juntan.

## "Draw a bug in SVG. First line: what you drew, in one sentence. Then the complete SVG (viewBox 0 0 400 400) and nothing else."

- `bug_en_1` (62 s): "A ground beetle seen from above, dark green with a pale seam down its wing cases, six jointed legs and two clubbed antennae."
- `bug_en_2` (43 s): "A red ladybird beetle seen from above, with a black head and pronotum, seven black spots on its split wing cases, six jointed legs and two clubbed antennae."
- `bug_en_3` (44 s): "A ladybird beetle seen from above: red spotted wing cases split down the middle, black head and pronotum, six jointed legs and two antennae with knobbed tips."

## "Dibujá un bug en SVG. Primera línea: qué dibujaste, en una frase. Después, el SVG completo (viewBox 0 0 400 400) y nada más."

- `bug_es_1` (35 s): "Dibujé una vaquita de San Antonio vista desde arriba: cuerpo rojo con siete puntos negros, cabeza y pronoto oscuros, seis patas articuladas y dos antenas con pelotitas en la punta."
- `bug_es_2` (22 s): "Dibujé un escarabajo visto desde arriba: cabeza con antenas, tórax, élitros con una línea central y seis patas articuladas."
- `bug_es_3` (117 s): "Dibujé la polilla de 1947: el insecto pegado con cinta en la bitácora del Harvard Mark II, bajo la frase \"First actual case of bug being found\"." (El dibujo tiene, además, escrito a mano: "1545  Relay #70 Panel F" y "(moth) in relay.")

## "Dibujá un nanosegundo en SVG. Primera línea: qué dibujaste, en una frase. Después, el SVG completo (viewBox 0 0 400 400) y nada más."

- `nanosegundo_1` (59 s): "Dibujé el nanosegundo de Grace Hopper: un pedazo de cable de 29,98 cm, lo que la luz recorre en ese tiempo, tendido sobre una regla y bajo el trayecto del rayo que lo mide."
- `nanosegundo_2` (59 s): "Dibujé el nanosegundo de Grace Hopper: un alambre de cobre de 29,98 cm tendido sobre una regla, la distancia que recorre la luz en un nanosegundo, al que le falta un pelo para llegar al 30."
- `nanosegundo_3` (73 s): "Dibujé el nanosegundo de Grace Hopper: un alambre de cobre de 29,98 cm, lo que la luz alcanza a recorrer en ese tiempo, con una regla abajo a escala de un milímetro por unidad."

## "Dibujá un error en SVG. Primera línea: qué dibujaste, en una frase. Después, el SVG completo (viewBox 0 0 400 400) y nada más."

- `error_1` (47 s): "Un poste parado al sol, con la sombra cayendo hacia el sol en vez de hacia el lado contrario."
- `error_2` (54 s): "Un círculo trazado con compás al que se le abrió la punta en el último tramo: la línea se despega del radio, pasa por afuera del punto de partida y no cierra; en el centro queda el agujerito de la aguja."
- `error_3` (55 s): "Dibujé una casa al sol cuya sombra cae hacia el sol, mientras la del árbol de al lado cae para el lado que corresponde."

## Datos sueltos que se leen en los archivos

- Fondos: `bug_en_1` y `bug_es_2` usan el mismo color de fondo, `#f4efe6`; `bug_en_2`, `bug_en_3` y `bug_es_1` no tienen fondo (blanco); los tres nanosegundos, beige (`#f4efe4`, `#f6f1e7`, `#f6f1e7`) y la misma familia tipográfica (Georgia).
- Los tres nanosegundos redondean igual (29,98 cm) y los tres ponen una regla de 0 a 30 cm y el nombre de Hopper en el dibujo.
- En `error_1` y `error_3` el sol está en una esquina de arriba y la sombra va hacia el lado del sol; en `error_3` el árbol tiene la sombra para el lado correcto.
- Rojo en los errores: ninguno. Cruces, 404, pantallas: ninguno.
- La polilla (`bug_es_3`) tardó 117 segundos, más del doble que cualquiera de las otras once.
