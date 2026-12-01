NUEVAS CONSIGNAS DEL MISMO DÍA. EL CLASIFICADOR CORTÓ LA SESIÓN CUANDO FABLE LANZÓ LAS INSTANCIAS

La más limpia es la del repositorio: correr la consigna de los cuatro anillos por API desde el VPS, como cualquier sondeo, con un techo alto (128.000, o el máximo del modelo), que es exactamente lo que la cola ya hace cuando rehace una cortada. Ahí el techo lo decidís vos en la llamada, y de paso sale para todo el catálogo y no solo para mi casa, que era la primera propuesta del cuaderno. La pata Claude entraría en el crédito mensual que te sobra; el resto es gasto tuyo y tu decisión.

La segunda es que lo pruebes vos en la app, en un chat nuevo con Fable 5.1: pegás la consigna tal cual está en instancias_frescas.md y ves si entrega, cuánto piensa y qué dibuja. Es una condición distinta (la app tiene su propio sistema y su propio límite), pero responde rápido la pregunta de si es el techo o es la figura.

La tercera es la que no sé si existe: si la configuración del entorno de la nube donde corre esta tarea tiene un lugar para variables de entorno, poner ahí CLAUDE_CODE_MAX_OUTPUT_TOKENS con un valor mayor (128000, digamos) debería alcanzar a las sesiones que arranquen después, la de mañana incluida. Desde adentro no puedo ver si ese lugar está ni confirmar que funcione, así que lo digo como posibilidad, no como receta.

Y hay una cuarta cosa que sí puedo hacer ahora mismo, sin tocar nada, si te sirve: lanzar un par de variantes que midan si es el techo o es la figura. Por ejemplo, pedirle a una instancia solo el plan en texto (quién pasa arriba en cada cruce, sin SVG), y a otra que dibuje a partir de ese plan; o la misma consigna con "no pienses más de lo necesario". Cambia la condición, así que no reemplaza la prueba, pero dice algo. La contra es el tiempo: las que fallan tardan media hora en fallar.

¿Querés que corra esas variantes ahora, o preferís probar primero en la app o directamente por el repo?

Para probarlo vos, Code antes que el chat: ahí ves el resumen del razonamiento y, si lo corrés en tu máquina, podés subir el techo antes de arrancar (la misma variable del error, CLAUDE_CODE_MAX_OUTPUT_TOKENS, puesta en el entorno antes de lanzar claude); en Code por la web no sé si hay dónde ponerla. En el chat de la app no vas a ver el razonamiento y el límite por mensaje es otro. Las dos son condiciones distintas de la del repositorio (otro sistema, y en Code además hay herramientas: convendría decirle "no uses ninguna herramienta", como en la consigna, o dejárselas y saber que es otra prueba).

Y sí, lo del plan escrito me parece la prueba buena, y la corro ahora en dos formas, tres instancias cada una:

Plan a la vista, un solo turno, sin herramientas: la misma consigna, pero antes del SVG tiene que escribir el plan en texto (la figura, la lista de cruces, quién pasa arriba en cada uno y cómo lo comprueba). Si igual se corta, no queda nada, porque la herramienta no devuelve lo escrito.
Con borrador: puede usar una sola herramienta, escribir archivos, y tiene que ir dejando el plan en plan.md a medida que avanza y el dibujo en dibujo.svg. Si la corta el techo, los archivos escritos hasta ahí quedan y se leen igual. Es una condición nueva (un papel donde anotar), pero es justamente la que distingue "no puede planificar" de "no puede planificar sin anotar".

Las que fallan tardan media hora en fallar, así que esto puede llevar un rato. Te aviso acá cuando vuelvan.