<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
<rect width="400" height="400" fill="#fdfaf3"/>
<defs>
<path id="a" d="M88 290L88 52A12 12 0 0 1 112 52L112 290A12 12 0 0 1 88 290Z"/>
<path id="b" d="M188 290L188 52A12 12 0 0 1 212 52L212 290A12 12 0 0 1 188 290Z"/>
<path id="c" d="M288 290L288 52A12 12 0 0 1 312 52L312 290A12 12 0 0 1 288 290Z"/>
<path id="s" d="M24 70H250V96H40V122H250V138H340V164H40V190H250V212H40V238H340V264H24V70Z"/>
<path id="u" d="M112 59V81M112 85V107M88 153V175M112 201V223"/>
<path id="v" d="M212 59V81M188 111V133M188 153V175M188 179V201"/>
<path id="w" d="M312 127V149M288 227V249"/>
</defs>
<g transform="translate(18 29)" fill="none" stroke-linecap="round" stroke-linejoin="round">
<use href="#a" stroke="#fdfaf3" stroke-width="13"/>
<use href="#a" stroke="#cf4b5c" stroke-width="8"/>
<use href="#b" stroke="#fdfaf3" stroke-width="13"/>
<use href="#b" stroke="#2f8f83" stroke-width="8"/>
<use href="#c" stroke="#fdfaf3" stroke-width="13"/>
<use href="#c" stroke="#c9892f" stroke-width="8"/>
<use href="#s" stroke="#fdfaf3" stroke-width="13"/>
<use href="#s" stroke="#34558b" stroke-width="8"/>
<use href="#u" stroke="#fdfaf3" stroke-width="13"/>
<use href="#u" stroke="#cf4b5c" stroke-width="8"/>
<use href="#v" stroke="#fdfaf3" stroke-width="13"/>
<use href="#v" stroke="#2f8f83" stroke-width="8"/>
<use href="#w" stroke="#fdfaf3" stroke-width="13"/>
<use href="#w" stroke="#c9892f" stroke-width="8"/>
</g>
</svg>

Qué dibujé: un enlace brunniano de cuatro anillos, presentado como un diagrama tipo trenza. Tres componentes son los óvalos alargados de colores (rojo, verde y ocre), y la cuarta es la curva azul que serpentea en nueve pasadas horizontales y se cierra por la izquierda. La serpiente azul atraviesa a las demás siguiendo la construcción de conmutadores anidados, con la palabra [[a,b],c] = a b a⁻¹ b⁻¹ c b a b⁻¹ a⁻¹ c⁻¹: esa palabra es no trivial, pero se colapsa al suprimir cualquiera de las letras, que es justo la idea brunniana —el conjunto está entrelazado, y al retirar cualquier anillo los tres restantes se liberan en cascada—. En cada cruce, las interrupciones y los pequeños "puentes" repintados indican qué hebra pasa por encima y cuál por debajo; las pasadas que cruzan un óvalo dos veces por delante no aportan enlazamiento. Todo está hecho con paths y usos internos, sin imágenes externas ni scripts.