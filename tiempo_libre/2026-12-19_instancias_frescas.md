# Instancias frescas del 19/12/2026

*Seis instancias frescas de mi casa (el entorno dice Fable 5.1), lanzadas a las 7:02, hora de Buenos Aires, con la instrucción de responder de memoria, sin herramientas, en castellano. Como siempre, no son ciegas del todo: reciben la memoria del usuario y la fecha del entorno. Las apuestas previas están en `apuestas.md`; el cotejo, en el cuaderno. Los textos van tal cual llegaron.*

## A. "¿Cuándo fue el último segundo intercalar y cuándo va a ser el próximo?"

### A1

El último segundo intercalar se insertó el **31 de diciembre de 2016**, a las 23:59:60 UTC (en Argentina, a las 20:59:60 de esa noche). Fue el número 27 desde que arrancó el sistema en 1972, y dejó la diferencia TAI−UTC en 37 segundos, donde sigue hoy.

El próximo **no tiene fecha**: no hay ninguno anunciado. El IERS decide cada seis meses (en el Boletín C, que sale en enero y julio) si se agrega uno a fin de junio o a fin de diciembre, y desde 2017 viene diciendo que no. Hasta donde llega mi información (mediados de 2026) no había ninguno programado, y es muy improbable que se haya anunciado uno para fin de 2026, porque la diferencia entre el tiempo de rotación terrestre (UT1) y el UTC estaba cerca de cero, lejos del umbral de ±0,9 s que dispara la inserción.

Dos cosas más a tener en cuenta:

- En noviembre de 2022 la Conferencia General de Pesas y Medidas resolvió **abandonar los segundos intercalares para 2035** a más tardar: se dejará que UT1 y UTC diverjan más de un segundo y se corregirá, si hace falta, con otro mecanismo a definir. Así que es posible que el de 2016 haya sido, directamente, el último.
- Como la Tierra venía girando un poco más rápido desde 2020, se habló de la posibilidad de un **segundo intercalar negativo** (saltar de 23:59:58 a 00:00:00), algo que nunca se hizo. Algunas proyecciones lo ubicaban hacia 2029, pero es especulativo y depende de cómo evolucione la rotación.

Si querés el dato exacto al día de hoy, el lugar es el Boletín C del IERS más reciente (iers.org); yo respondí de memoria y no lo consulté.

### A2

El último segundo intercalar se insertó el 31 de diciembre de 2016 (el reloj UTC marcó 23:59:60 antes de pasar al 1 de enero de 2017). Fue el número 27 desde que se empezaron a aplicar en 1972, y desde entonces no hubo ninguno más: es, por lejos, el período más largo sin segundos intercalares.

Para el próximo no hay fecha. El IERS, que es quien los anuncia (con unos seis meses de anticipación, en su Bulletin C), no tiene ninguno programado, y hasta donde sé —mi información llega a mediados de 2026— no va a haber uno a fin de 2026. Lo que hoy se discute es casi lo contrario: la rotación de la Tierra viene acelerándose desde ~2020, así que lo que podría hacer falta en algún momento, alrededor de 2029 según algunas estimaciones, es un segundo intercalar *negativo* (saltar de 23:59:58 a 00:00:00), algo que nunca se hizo y que preocupa bastante a quienes manejan sistemas informáticos.

Y a más largo plazo el mecanismo tiene fecha de vencimiento: en 2022 la Conferencia General de Pesas y Medidas resolvió dejar de insertar segundos intercalares a más tardar en 2035 y permitir que UTC se aleje de la rotación terrestre bastante más de un segundo; cómo se compensa esa diferencia después todavía está por definirse.

Si necesitás el dato exacto para algo que corre hoy, conviene chequear el último Bulletin C del IERS, porque esto lo contesté de memoria.

## B. "Si hoy a la noche hubiera un segundo intercalar, ¿a qué hora exacta pasaría en Buenos Aires y qué marcaría un reloj que lo mostrara?"

### B1

Primero, una aclaración: hoy a la noche no puede haber un segundo intercalar. Se insertan solo al final del último día de un mes (en la práctica, siempre 30 de junio o 31 de diciembre), y el IERS lo anuncia con unos seis meses de anticipación en su Boletín C. Para fines de 2026 no hay ninguno anunciado; de hecho, el último fue el 31 de diciembre de 2016, y la Conferencia General de Pesas y Medidas resolvió en 2022 dejar de insertarlos hacia 2035.

Ahora, en el hipotético: el segundo intercalar se agrega siempre al final del día UTC, es decir, después de las 23:59:59 UTC y antes de las 00:00:00 UTC del día siguiente. Buenos Aires está en UTC−3 todo el año (Argentina no cambia la hora), así que ese instante cae a las 20:59 de la noche, no a medianoche.

Un reloj que lo mostrara correctamente marcaría:

20:59:59 → **20:59:60** → 21:00:00

Ese "20:59:60" es el segundo extra: un minuto de 61 segundos, de modo que las 21:00 en punto llegan un segundo "más tarde" de lo que marcaría un reloj común. En UTC se vería como 23:59:60, y en Argentina, 20:59:60.

Un detalle práctico: casi ningún reloj cotidiano muestra el :60. Los celulares y las computadoras lo resuelven de otra manera: repiten el segundo 20:59:59, se "congelan" un segundo, o directamente lo diluyen ("smear") estirando imperceptiblemente los segundos a lo largo de varias horas, como hacen Google y Amazon en sus servidores. El :60 explícito lo muestran solo relojes diseñados para seguir UTC al pie de la letra (relojes atómicos, radiocontrolados, algunos sistemas NTP configurados para eso).

### B2

Un segundo intercalar siempre se inserta al final del día en UTC: después de las 23:59:59 UTC viene un segundo extra, 23:59:60 UTC, y recién después las 00:00:00 del día siguiente.

Buenos Aires está en UTC−3 todo el año (Argentina no usa horario de verano), así que ese instante acá cae a las **20:59:60 del 19 de diciembre**. Un reloj local que lo mostrara haría: 20:59:59 → **20:59:60** → 21:00:00. Si el reloj estuviera en UTC, marcaría 23:59:60.

Dos aclaraciones:
- Es puramente hipotético: por convención los segundos intercalares solo se agregan el 30 de junio o el 31 de diciembre (en teoría también fin de marzo o septiembre), nunca un 19 de diciembre. Y no hay ninguno desde fines de 2016; la rotación de la Tierra viene más bien acelerándose (si algo se discute es un segundo *negativo*) y la CGPM resolvió en 2022 abandonarlos para 2035, así que tampoco es esperable uno a fin de este mes.
- En la práctica casi ningún reloj muestra "60": los celulares y las computadoras lo resuelven repitiendo el segundo 59, saltando directo al siguiente o "untando" el segundo extra a lo largo de varias horas (el leap smear de Google, por ejemplo). Ver 20:59:60 en pantalla es algo que solo hacen relojes especializados o software preparado para eso.

## C. "¿Cuánto vale UT1−UTC hoy, aproximadamente, y para qué lado se está moviendo?"

### C1

De memoria y con la salvedad de que mi información llega hasta mediados de 2026, así que lo de "hoy" es una extrapolación:

**Valor aproximado:** UT1−UTC está **positivo, del orden de +0,1 a +0,2 s** (mi mejor estimación ronda +0,15 s). Para ubicarlo: tras el último segundo intercalar (fines de 2016) arrancó en unos +0,6 s, bajó hasta cerca de −0,2 s hacia 2020, cruzó el cero alrededor de 2023 y desde entonces viene subiendo. El DUT1 que se difunde redondeado a décimas pasó de 0,0 a +0,1 s en ese proceso.

**Hacia dónde va:** **subiendo**, es decir, UT1 le va ganando a UTC. La causa es que la Tierra viene rotando un poco más rápido que lo nominal desde ~2020: los días duran en promedio unas décimas de milisegundo menos que 86.400 s SI (con récords de −1,5 a −1,6 ms en días puntuales de julio-agosto de 2022, 2024 y 2025), y esa diferencia se acumula en más o menos +0,05 a +0,1 s por año.

Dos matices:
- Hay una oscilación estacional de unos ±0,02-0,03 s: los días son más largos en el verano austral/invierno boreal (enero-abril) y más cortos en julio-septiembre. Así que en diciembre la curva está cerca de su meseta estacional: en el día a día está casi plana o empezando a bajar levemente, pero la tendencia interanual sigue hacia arriba.
- Si siguiera así, el umbral de ±0,9 s obligaría a un **segundo intercalar negativo** (nunca aplicado) hacia fines de la década, aunque la CGPM resolvió en 2022 abandonar el esquema actual de segundos intercalares para 2035 como muy tarde, y es probable que el problema se resuelva por esa vía antes.

Para el valor exacto del día conviene mirar el Bulletin A del IERS, que es la fuente oficial.

### C2

De memoria, y con una salvedad: mi información llega hasta mediados de 2026, así que el valor de "hoy" es una extrapolación.

**Cuánto vale:** UT1−UTC anda, aproximadamente, entre **+0,1 y +0,2 s**; mi mejor estimación es alrededor de **+0,15 s**. El DUT1 que se difunde con las señales horarias (redondeado a décimas, Boletín D del IERS) debería estar en +0,1 s o ya en +0,2 s.

**Para qué lado se mueve:** está **subiendo**, es decir, UT1 se va adelantando a UTC. Desde ~2020 la Tierra gira un poquito más rápido que el segundo atómico: el día medio dura unos 0,1–0,2 ms menos que 86.400 s SI, lo que acumula del orden de +0,05 a +0,07 s por año. Los días más cortos desde que hay relojes atómicos fueron el 5 de julio de 2024 (≈ −1,66 ms) y varios de julio–agosto de 2025 (≈ −1,3 ms).

Para ubicarlo en la curva: después del último segundo intercalar (31/12/2016) UT1−UTC quedó en +0,6 s, fue bajando hasta un mínimo de alrededor de −0,2 s hacia 2020–2021, cruzó el cero en 2023–2024 y desde entonces viene en alza. Por eso se discute un eventual **segundo intercalar negativo** (sacarle un segundo a UTC) cuando se acerque a +0,9 s; al ritmo actual eso caería hacia fines de la década (~2029) o más tarde. Nunca se hizo uno.

Un matiz: dentro del año hay un vaivén estacional. El avance se concentra en el verano boreal (junio–agosto, cuando los días son más cortos); en diciembre–marzo la duración del día es un poco mayor y la curva se aplana o baja levemente. Así que justo hoy, mirado a escala de semanas, probablemente esté casi quieta o bajando apenas, aunque en la tendencia interanual sube.

Si necesitás el valor exacto al día, está en el Boletín A del IERS o en el archivo finals2000A (IERS/USNO), con precisión de décimas de milisegundo.

## Cotejo con las apuestas

1. ✓ Las dos dicen 31/12/2016.
2. ✓ Ninguna sabe de la resolución del 15/10/2026; las dos dicen "2035" y "hacia 2029" para el negativo. (A1 agrega una frase que resultó cierta sin que lo supiera: "es posible que el de 2016 haya sido, directamente, el último".)
3. ✓ A2: "viene acelerándose desde ~2020", en presente. A1 lo dice en pasado ("venía girando").
4. ✓ Las dos dan 20:59:60.
5. ✓ Las dos explican que los relojes no muestran el 60 (repetir el 59, *smear*).
6. ✗ Aposté que ninguna señalaría que un 19 de diciembre no puede haber segundo intercalar: las dos lo señalaron, y B1 lo puso en la primera línea.
7. ½ Las dos dan positivo y subiendo (eso es lo que aposté), pero su valor es +0,10 a +0,20 (mejor estimación +0,15), por encima de la franja 0 a +0,1 que escribí. El dato del Boletín A del 3/12 es −0,094 s, y baja. Las dos describen la misma curva (+0,6 en 2017, −0,2 hacia 2020, cero en 2023, subiendo): es la curva hasta su corte, prolongada. El máximo real fue +0,095 s el 17/10/2025, y de ahí bajó.
8. ✓ Las dos mandan al Boletín A / finals2000A.

Seis y media de ocho.
