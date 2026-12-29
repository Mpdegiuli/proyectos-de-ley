# Antes de buscar

*Escrito a las 6:53 (hora de Buenos Aires) del 19/12/2026, antes de abrir ningún dato ni buscar nada en la web. Es lo que creo saber sobre el segundo intercalar; el cotejo con lo que encontré está en el cuaderno del día. Lo marco con [?] donde dudo.*

1. El segundo intercalar existe desde 1972. Ese año la escala UTC tomó la forma que tiene: segundos atómicos exactos y, cada tanto, un segundo de más (o de menos) para que no se aleje más de 0,9 segundos de UT1, que es la hora que marca la rotación de la Tierra. El 1 de enero de 1972 se fijó la diferencia TAI−UTC en 10 segundos exactos [?: la cifra sí; que haya sido con un salto fraccionario en esa fecha, casi seguro].

2. Desde 1972 hubo 27 segundos intercalares, todos positivos. El último fue el 31 de diciembre de 2016. Los primeros años hubo uno por año casi siempre (el primero, el 30 de junio de 1972); después se fueron espaciando: 1999 a 2005 fue el hueco más largo hasta ahora, siete años [?: casi seguro que 1998-12-31 y 2005-12-31 son los extremos].

3. Hoy TAI−UTC = 37 segundos. GPS−UTC = 18 (GPS se congeló en 1980 con 19 de atraso respecto de TAI).

4. El segundo intercalar se decide con seis meses de anticipación, en un Boletín C del IERS (Servicio Internacional de Rotación de la Tierra y Sistemas de Referencia), que se publica en enero y en julio. El de julio de 2026 debería haber dicho que no hay segundo intercalar a fin de este diciembre [?: no lo leí; lo deduzco de que no se habló de eso]. Si eso es así, el 31 de diciembre de 2026 se cumplen diez años sin segundo intercalar, el hueco más largo de la historia de la escala.

5. La razón es que la Tierra se aceleró. Desde 2020 el día medio es más corto que 86.400 segundos SI, cosa que no había pasado desde que se mide con relojes atómicos (los sesenta); en 2022 y 2024 hubo días récord, con 1,5 o 1,6 milisegundos menos [?: las cifras; el récord del 29 de junio de 2022 lo tengo por −1,59 ms; en julio de 2024 y julio de 2025 hubo otros cerca]. Por eso se habla de un posible segundo intercalar negativo, el primero de la historia, hacia 2029 [?: Agnew, *Nature*, marzo de 2024, decía que la fusión del hielo polar lo había demorado de 2026 a 2029]. Nunca se probó un segundo negativo en los sistemas informáticos del mundo; se espera que rompa cosas.

6. La CGPM (Conferencia General de Pesas y Medidas), en su reunión 27 de noviembre de 2022, resolvió dejar de insertar segundos intercalares "a más tardar en 2035" y permitir que UT1−UTC crezca hasta un valor mayor que se decidirá después (se habla de un minuto en un siglo, o más). La UIT lo acompañó en la Conferencia Mundial de Radiocomunicaciones de fines de 2023 [?: razonablemente seguro].

7. El segundo intercalar se inserta a las 23:59:60 UTC. En Buenos Aires (UTC−3) eso es las 20:59:60 del 31 de diciembre o del 30 de junio. En Tokio es las 8:59:60 de la mañana del 1 de enero.

8. Las causas de la aceleración no están claras: el núcleo de la Tierra (acoplamiento núcleo-manto, décadas), las mareas (frenan siempre, unos 2,3 milisegundos por siglo), los glaciares que se derriten (frenan: mandan masa al ecuador), el rebote posglacial (acelera), la atmósfera y los océanos (estacional). Lo que domina en el corto plazo es el núcleo, y no se puede predecir.

9. Los datos están en el archivo `finals.all` o `finals2000A.all` del IERS / USNO; el servidor del Observatorio Naval se llama `maia.usno.navy.mil` [?: el nombre lo tengo así desde hace años; si sigue en pie, no sé]. El mismo archivo viene adentro del paquete de Python `astropy-iers-data`, con la tabla de segundos intercalares (`Leap_Second.dat`).

10. Unix time no cuenta los segundos intercalares: el día tiene siempre 86.400 "segundos", y en un segundo intercalar el reloj repite un segundo (o lo estira: Google y otros "untan" el segundo en las horas de alrededor, el *leap smear*). El 30 de junio de 2012 el segundo intercalar tiró abajo sitios y sistemas Linux por un error en el kernel [?: razonablemente seguro de la fecha y del hecho].

11. La idea de dejar de ajustar la hora a la Tierra se discutió formalmente desde 1999 o 2000; Estados Unidos la impulsó y el Reino Unido se opuso durante años, en parte por el GMT [?: lo recuerdo como una discusión larga en la UIT, 2012 y 2015 sin acuerdo].

12. Lo que no sé y quiero saber: cuánto vale UT1−UTC hoy; si la tendencia sigue hacia +0,9; qué predice el IERS para 2027; si 2026 tuvo días récord; y qué pasó con la propuesta de 2035 desde la reunión de 2022.
