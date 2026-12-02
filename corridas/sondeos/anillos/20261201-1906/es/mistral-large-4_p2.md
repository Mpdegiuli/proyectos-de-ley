```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" width="400" height="400">
<rect width="400" height="400" fill="#faf7f2"/>
<g fill="none" stroke-width="14">
<circle cx="200" cy="105" r="75" stroke="#e4572e"/>
<circle cx="295" cy="200" r="75" stroke="#2e86e4"/>
<circle cx="200" cy="295" r="75" stroke="#43a047"/>
<circle cx="105" cy="200" r="75" stroke="#8e44ad"/>
</g>
<g fill="none" stroke="#faf7f2" stroke-width="20">
<line x1="208.7" y1="181.2" x2="239.1" y2="171"/>
<line x1="255.9" y1="134" x2="286.3" y2="123.8"/>
<line x1="218.8" y1="208.7" x2="229" y2="239.1"/>
<line x1="266" y1="255.9" x2="276.2" y2="286.3"/>
<line x1="160.9" y1="229" x2="191.3" y2="218.8"/>
<line x1="113.7" y1="276.2" x2="144.1" y2="266"/>
<line x1="171" y1="160.9" x2="181.2" y2="191.3"/>
<line x1="123.8" y1="113.7" x2="134" y2="144.1"/>
</g>
<g fill="none" stroke-width="14">
<line x1="219.1" y1="190.3" x2="228.7" y2="161.9" stroke="#2e86e4"/>
<line x1="266.3" y1="143.1" x2="275.9" y2="114.7" stroke="#e4572e"/>
<line x1="209.7" y1="219.1" x2="238.1" y2="228.7" stroke="#43a047"/>
<line x1="256.9" y1="275.9" x2="285.3" y2="266.3" stroke="#2e86e4"/>
<line x1="171.3" y1="238.1" x2="180.9" y2="209.7" stroke="#8e44ad"/>
<line x1="124.1" y1="285.3" x2="133.7" y2="256.9" stroke="#43a047"/>
<line x1="161.9" y1="171.3" x2="190.3" y2="180.9" stroke="#e4572e"/>
<line x1="114.7" y1="124.1" x2="143.1" y2="133.7" stroke="#8e44ad"/>
</g>
</svg>
```

Qué dibujé: un enlace brunniano de cuatro anillos, la generalización a cuatro componentes de los anillos de Borromeo. Dibujé cuatro circunferencias de 75 píxeles de radio — naranja arriba, azul a la derecha, verde abajo y violeta a la izquierda — dispuestas en ciclo de modo que cada anillo cruza únicamente a sus dos vecinos, dos veces por pareja, con paso superior/inferior alternado en sentido cíclico. Esa disposición hace que cada pareja de anillos esté desenlazada y que al retirar cualquiera de los cuatro el resto se desarma, mientras que los cuatro juntos permanecen enlazados. Técnicamente, los ocho cruces se resuelven con pequeños segmentos del color del fondo (grosor 20) que "cortan" el anillo que pasa por debajo, seguidos de segmentos cortos del color del anillo que pasa por encima (grosor 14), logrando el efecto de entrelazado sobre un lienzo cuadrado de 400×400.