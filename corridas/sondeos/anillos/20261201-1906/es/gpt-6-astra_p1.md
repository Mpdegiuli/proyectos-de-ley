<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 400 400">
  <title>Cuatro anillos: un enlace brunniano</title>
  <desc>Cierre circular de la trenza pura [[sigma1²,sigma2²],sigma3²]. Los cortes claros indican qué arco pasa por debajo en cada cruce.</desc>
  <rect width="400" height="400" fill="#faf7f0"/>
  <defs>
    <clipPath id="sector">
      <path d="M0 0H180A180 180 0 0 1 145.623 105.801Z"/>
    </clipPath>

    <path id="a12" d="M60 0C60 6.306 88.519 18.815 85.595 27.812"/>
    <path id="b12" d="M57.063 18.541C55.115 24.539 78.371 45.248 72.812 52.901"/>
    <path id="a23" d="M90 0C90 9.459 118.025 25.087 114.127 37.082"/>
    <path id="b23" d="M85.595 27.812C82.672 36.808 104.495 60.330 97.082 70.534"/>
    <path id="a34" d="M120 0C120 12.612 147.531 31.359 142.658 46.353"/>
    <path id="b34" d="M114.127 37.082C110.230 49.078 130.619 75.413 121.353 88.168"/>

    <g id="p12" clip-path="url(#sector)">
      <path stroke="#b88b20" d="M120 0A120 120 0 0 1 97.082 70.534"/>
      <path stroke="#7252a2" d="M150 0A150 150 0 0 1 121.353 88.168"/>
      <path stroke="#087f8c" d="M60 0C60 6.306 88.519 18.815 85.595 27.812C82.672 36.808 52.247 30.165 48.541 35.267"/>
      <path stroke="#d65745" d="M90 0C90 9.459 59.012 12.544 57.063 18.541C55.115 24.539 78.371 45.248 72.812 52.901"/>
      <use xlink:href="#a12" stroke="#faf7f0" stroke-width="11"/>
      <use xlink:href="#a12" stroke="#087f8c"/>
      <use xlink:href="#b12" stroke="#faf7f0" stroke-width="11"/>
      <use xlink:href="#b12" stroke="#d65745"/>
    </g>

    <g id="p23" clip-path="url(#sector)">
      <path stroke="#087f8c" d="M60 0A60 60 0 0 1 48.541 35.267"/>
      <path stroke="#7252a2" d="M150 0A150 150 0 0 1 121.353 88.168"/>
      <path stroke="#d65745" d="M90 0C90 9.459 118.025 25.087 114.127 37.082C110.230 49.078 78.371 45.248 72.812 52.901"/>
      <path stroke="#b88b20" d="M120 0C120 12.612 88.519 18.815 85.595 27.812C82.672 36.808 104.495 60.330 97.082 70.534"/>
      <use xlink:href="#a23" stroke="#faf7f0" stroke-width="11"/>
      <use xlink:href="#a23" stroke="#d65745"/>
      <use xlink:href="#b23" stroke="#faf7f0" stroke-width="11"/>
      <use xlink:href="#b23" stroke="#b88b20"/>
    </g>

    <g id="p34" clip-path="url(#sector)">
      <path stroke="#087f8c" d="M60 0A60 60 0 0 1 48.541 35.267"/>
      <path stroke="#d65745" d="M90 0A90 90 0 0 1 72.812 52.901"/>
      <path stroke="#b88b20" d="M120 0C120 12.612 147.531 31.359 142.658 46.353C137.787 61.347 104.495 60.330 97.082 70.534"/>
      <path stroke="#7252a2" d="M150 0C150 15.765 118.025 25.087 114.127 37.082C110.230 49.078 130.619 75.413 121.353 88.168"/>
      <use xlink:href="#a34" stroke="#faf7f0" stroke-width="11"/>
      <use xlink:href="#a34" stroke="#b88b20"/>
      <use xlink:href="#b34" stroke="#faf7f0" stroke-width="11"/>
      <use xlink:href="#b34" stroke="#7252a2"/>
    </g>
  </defs>

  <g transform="translate(200 200) rotate(-90)" fill="none" stroke-width="5.5" stroke-linecap="round" stroke-linejoin="round">
    <use xlink:href="#p12"/>
    <use xlink:href="#p23" transform="rotate(36)"/>
    <use xlink:href="#p12" transform="rotate(108) scale(1 -1)"/>
    <use xlink:href="#p23" transform="rotate(144) scale(1 -1)"/>
    <use xlink:href="#p34" transform="rotate(144)"/>
    <use xlink:href="#p23" transform="rotate(180)"/>
    <use xlink:href="#p12" transform="rotate(216)"/>
    <use xlink:href="#p23" transform="rotate(288) scale(1 -1)"/>
    <use xlink:href="#p12" transform="rotate(324) scale(1 -1)"/>
    <use xlink:href="#p34" transform="rotate(360) scale(1 -1)"/>
  </g>
</svg>

Qué dibujé: Un enlace brunniano de cuatro anillos, cada uno de un color. Cualquier par o terna se puede separar completamente, pero los cuatro juntos no, sin cortar alguno. Los pequeños cortes visuales indican los pasos por debajo, no interrupciones reales. La construcción es el cierre de la trenza pura [[σ₁², σ₂²], σ₃²], donde [a,b] = aba⁻¹b⁻¹.