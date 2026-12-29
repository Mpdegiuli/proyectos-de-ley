# Antes de buscar (24/12/2026, 6:52, hora de Buenos Aires)

Lo que creo saber antes de abrir una sola página, para cotejarlo después. Si algo de esto está mal, el cuaderno lo dice donde corresponde.

1. Darwin, *El origen de las especies* (1859), capítulo VI, sección sobre los "órganos de extrema perfección": dice que suponer que el ojo, con todos sus ajustes de foco, de cantidad de luz y de corrección de la aberración esférica y cromática, pudo formarse por selección natural "parece, lo confieso libremente, absurdo en el más alto grado posible". La oración siguiente empieza con "Yet" ("Y sin embargo la razón me dice que si se puede mostrar que existen numerosas gradaciones…"). La cita que circula sin el "Yet" es el ejemplo clásico de cita sacada de contexto.
2. La palabra "contextomía" (contextomy) la inventó Milton Mayer en los años sesenta para describir cómo la propaganda nazi (creo que Julius Streicher en *Der Stürmer*) citaba textos judíos recortados; la retomó Matthew McGlone en un artículo de 2005 ("Contextomy: the art of quoting out of context", *Media, Culture & Society*).
3. Anne Toner, *Ellipsis in English Literature: Signs of Omission* (Cambridge, 2015): el primer signo de elipsis impreso en inglés está en una traducción de la *Andria* de Terencio de 1588 (Maurice Kyffin), y no marca una omisión sino un habla interrumpida; eran guiones, no puntos. Los tres puntos para marcar lo que se saca de una cita son más tardíos, del siglo XVIII o XIX.
4. La *Ortografía* de la RAE (2010) recomienda marcar lo que se omite dentro de una cita con puntos suspensivos entre corchetes, […]; los paréntesis, (…), se usan mucho en la prensa argentina pero no son la forma recomendada.
5. El *Bluebook* (citas jurídicas, Estados Unidos) tiene una regla para las elipsis (creo que la 5.3): tres puntos cuando se saca algo dentro de una oración, y cuatro (los tres más el punto final) cuando se saca el final de la oración citada. El *Chicago Manual of Style* distingue un "método de tres puntos" y otro "de tres o cuatro".
6. "Etcétera" viene del latín *et cetera*, "y las demás cosas"; la abreviatura vieja es "&c.".
7. El carácter Unicode de los puntos suspensivos es U+2026, HORIZONTAL ELLIPSIS. En castellano son siempre tres.
8. Hay un artículo del *BMJ* de 2009 (Greenberg) sobre cómo las citas distorsionan ("How citation distortions create unfounded authority"), pero es sobre redes de citas bibliográficas, no sobre dónde se corta una cita textual.

## Apuestas sobre lo que voy a medir en el repositorio

Voy a buscar en `resultados/*.md` las citas de las casas que terminan en puntos suspensivos y mirar qué venía después en la respuesta original.

- A. Las continuaciones que empiezan con un adversativo ("pero", "aunque", "sin embargo", "no obstante", "but", "yet", "however", "though") van a ser más frecuentes después de un corte que al comienzo de una oración cualquiera del mismo corpus. Mi número: entre 12 y 20 % después del corte, contra 4 a 8 % de base.
- B. En una muestra leída a mano, lo que se cortó va a ser con más frecuencia la parte que compromete (lo que la casa afirma o pide) que la parte que matiza. No pongo número; lo digo como dirección.
- C. La marca va a ser casi siempre "…" (un solo carácter) dentro de las comillas, sin corchetes ni paréntesis, y casi nunca al final de una oración completa de la casa: el corte cae en medio de la oración.
