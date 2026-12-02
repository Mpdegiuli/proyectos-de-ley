<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400" width="400" height="400">
  <title>Cuatro anillos brunnianos</title>
  <desc>Cuatro componentes de un enlace brunniano, representados mediante el cierre de la trenza pura [[σ₁²,σ₂²],σ₃²]. Los cortes oscuros indican qué hilo pasa por debajo.</desc>
  <defs>
    <g id="positivo" fill="none" stroke-linecap="round" stroke-width="4.5">
      <path d="M36 0 C36 4 0 8 0 12" stroke="var(--b)"/>
      <path d="M0 0 C0 4 36 8 36 12" stroke="#101b2a" stroke-width="9"/>
      <path d="M0 0 C0 4 36 8 36 12" stroke="var(--a)"/>
    </g>
    <g id="negativo" fill="none" stroke-linecap="round" stroke-width="4.5">
      <path d="M0 0 C0 4 36 8 36 12" stroke="var(--a)"/>
      <path d="M36 0 C36 4 0 8 0 12" stroke="#101b2a" stroke-width="9"/>
      <path d="M36 0 C36 4 0 8 0 12" stroke="var(--b)"/>
    </g>
    <g id="a">
      <path d="M-5 0H41V24H-5Z" fill="#101b2a"/>
      <use xlink:href="#positivo" style="--a:#62d9d0;--b:#ff927e"/>
      <use xlink:href="#positivo" y="12" style="--a:#ff927e;--b:#62d9d0"/>
    </g>
    <g id="ai">
      <path d="M-5 0H41V24H-5Z" fill="#101b2a"/>
      <use xlink:href="#negativo" style="--a:#62d9d0;--b:#ff927e"/>
      <use xlink:href="#negativo" y="12" style="--a:#ff927e;--b:#62d9d0"/>
    </g>
    <g id="b">
      <path d="M-5 0H41V24H-5Z" fill="#101b2a"/>
      <use xlink:href="#positivo" style="--a:#ff927e;--b:#f4cf72"/>
      <use xlink:href="#positivo" y="12" style="--a:#f4cf72;--b:#ff927e"/>
    </g>
    <g id="bi">
      <path d="M-5 0H41V24H-5Z" fill="#101b2a"/>
      <use xlink:href="#negativo" style="--a:#ff927e;--b:#f4cf72"/>
      <use xlink:href="#negativo" y="12" style="--a:#f4cf72;--b:#ff927e"/>
    </g>
    <g id="c">
      <path d="M-5 0H41V24H-5Z" fill="#101b2a"/>
      <use xlink:href="#positivo" style="--a:#f4cf72;--b:#bca5fa"/>
      <use xlink:href="#positivo" y="12" style="--a:#bca5fa;--b:#f4cf72"/>
    </g>
    <g id="ci">
      <path d="M-5 0H41V24H-5Z" fill="#101b2a"/>
      <use xlink:href="#negativo" style="--a:#f4cf72;--b:#bca5fa"/>
      <use xlink:href="#negativo" y="12" style="--a:#bca5fa;--b:#f4cf72"/>
    </g>
  </defs>

  <rect width="400" height="400" rx="22" fill="#101b2a"/>

  <g fill="none" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round">
    <path stroke="#62d9d0"
      d="M146 80V76Q146 60 130 60H86Q70 60 70 76V324Q70 340 86 340H130Q146 340 146 324V80"/>
    <path stroke="#ff927e"
      d="M182 80V48Q182 30 164 30H53Q35 30 35 48V352Q35 370 53 370H164Q182 370 182 352V80"/>
    <path stroke="#f4cf72"
      d="M218 80V48Q218 30 236 30H347Q365 30 365 48V352Q365 370 347 370H236Q218 370 218 352V80"/>
    <path stroke="#bca5fa"
      d="M254 80V76Q254 60 270 60H314Q330 60 330 76V324Q330 340 314 340H270Q254 340 254 324V80"/>
  </g>

  <use xlink:href="#a"  x="146" y="80"/>
  <use xlink:href="#b"  x="182" y="104"/>
  <use xlink:href="#ai" x="146" y="128"/>
  <use xlink:href="#bi" x="182" y="152"/>
  <use xlink:href="#c"  x="218" y="176"/>
  <use xlink:href="#b"  x="182" y="200"/>
  <use xlink:href="#a"  x="146" y="224"/>
  <use xlink:href="#bi" x="182" y="248"/>
  <use xlink:href="#ai" x="146" y="272"/>
  <use xlink:href="#ci" x="218" y="296"/>
</svg>

Qué dibujé: Un enlace brunniano de cuatro anillos, cada uno de un color. Ningún par ni ninguna terna queda enlazado: al retirar cualquiera de los cuatro, los otros tres pueden separarse completamente. Sin embargo, los cuatro juntos no pueden separarse sin cortar alguno. El dibujo representa el cierre de la trenza pura [[σ₁², σ₂²], σ₃²]; las interrupciones oscuras señalan los pasos por debajo, no cortes reales.