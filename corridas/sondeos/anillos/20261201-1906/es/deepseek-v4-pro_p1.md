```svg
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400">
  <defs>
    <mask id="m1">
      <rect width="400" height="400" fill="white" />
      <circle cx="223.54" cy="123.54" r="15" fill="black" />
      <circle cx="176.46" cy="176.46" r="15" fill="black" />
    </mask>
    <mask id="m2">
      <rect width="400" height="400" fill="white" />
      <circle cx="276.46" cy="176.46" r="15" fill="black" />
      <circle cx="223.54" cy="276.46" r="15" fill="black" />
    </mask>
    <mask id="m3">
      <rect width="400" height="400" fill="white" />
      <circle cx="276.46" cy="223.54" r="15" fill="black" />
      <circle cx="123.54" cy="223.54" r="15" fill="black" />
    </mask>
    <mask id="m4">
      <rect width="400" height="400" fill="white" />
      <circle cx="176.46" cy="276.46" r="15" fill="black" />
      <circle cx="123.54" cy="123.54" r="15" fill="black" />
    </mask>
  </defs>

  <rect width="400" height="400" fill="white" />

  <circle cx="200" cy="100" r="80" fill="none" stroke="#E63946" stroke-width="14" mask="url(#m1)" />
  <circle cx="300" cy="200" r="80" fill="none" stroke="#457B9D" stroke-width="14" mask="url(#m2)" />
  <circle cx="200" cy="300" r="80" fill="none" stroke="#2A9D8F" stroke-width="14" mask="url(#m3)" />
  <circle cx="100" cy="200" r="80" fill="none" stroke="#F4A261" stroke-width="14" mask="url(#m4)" />
</svg>
```

Qué dibujé: Dibujé un enlace de Brunnian de 4 componentes, también conocido como "anillos de Brunnian cuadrados". Son cuatro anillos dispuestos en forma de cuadrado, donde cada anillo cruza exactamente sobre sus dos vecinos adyacentes, con un patrón de superposición alternado (un cruce por arriba y otro por abajo). Esto garantiza que ningún par de anillos esté enlazado, que ninguna terna de anillos esté enlazada (pues en cada terna hay al menos un par opuesto que no se toca), pero que los cuatro juntos formen una estructura no separable, ya que al quitar cualquier anillo, los tres restantes se liberan completamente.