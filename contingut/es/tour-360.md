# Render Studio 360 Tour
Marca puntos de vista en el modelo y obtén una visita virtual de 360° en un solo archivo HTML, que se abre en cualquier navegador, también en el móvil.

![Zonas, puntos y etiquetas en el panel](img/tour.webp "Las zonas y los puntos de la visita, sobre el modelo del Pabellón (interfaz en catalán).")

**[Abre la visita de muestra del Pabellón](https://moominot.github.io/ingetrazo-render-studio-tour/docs/exemples/pavello-mies/pavello-mies.html)**, hecha con esta extensión: ocho puntos, dos mapas y un vídeo del recorrido.

![La visita de muestra, abierta en el navegador](img/visita-mostra.webp "La visita de muestra, en el punto de llegada.")

La muestra lleva interruptores (hora del día, pared de luz y mobiliario) y botones dentro de las etiquetas, ambos desde la 0.6.0.

## Qué necesitas

Render Studio y Blender 4.2 o posterior.

## La primera visita

1. **Crea una zona** y, con la zona elegida, pulsa **Añadir punto** y haz clic en el suelo. Cada punto es una escena, con el ojo a 1,6 m.
2. **Ponle la luz.** Con un punto seleccionado, **Vista previa** abre la ventana de Render Studio desde ese lugar. Cada punto puede tener un cielo distinto.
3. **Haz el mapa.** El botón de mapa de cada zona crea uno isométrico, cortado a la altura de los ojos, o usa una escena tuya.
4. **Añade etiquetas** con texto, imágenes y vídeos enlazados.
5. Elige el título, el tema y la resolución (1024 para probar, 2048 o 4096) y pulsa **Generar**.

Los enlaces entre puntos se calculan solos según lo que se ve desde cada lugar. Si vuelves a generar la visita, solo se rehacen los puntos que han cambiado.

## Interruptores y etiquetas

![Un interruptor abierto en la visita](img/tour-interruptors.webp "El interruptor de la hora del día, abierto, y el del mobiliario.")

**Interruptores.** Cambian la panorámica sin moverte del sitio: luces encendidas o apagadas, otro mobiliario, otra hora.

1. Selecciona un punto, pulsa **Añade una acción** y haz clic donde debe ir el botón.
2. Pon las opciones. La primera es lo que ya se ve; cada una de las demás tiene una escena propia.
3. Selecciona cada opción en el árbol, ajusta el modelo o la luz y pulsa el botón de actualizar.

**Botones a otros puntos.** Dentro de una etiqueta puedes poner botones que llevan a otros puntos. Con varios, la etiqueta hace de ascensor.

## En el móvil y con gafas

La visita tiene giroscopio, modo Cardboard y realidad virtual en el navegador. Los tres solo funcionan si el archivo se sirve por https, por ejemplo con GitHub Pages. En modo Cardboard, todo se hace mirando: los puntos, las etiquetas y el menú. El giroscopio y el modo Cardboard se han probado con un Xiaomi 17T.

### Buscamos probadores con gafas VR

El modo de realidad virtual para gafas como las Meta Quest **todavía no se ha probado con un aparato real**. Si tienes unas, abre la [visita de muestra](https://moominot.github.io/ingetrazo-render-studio-tour/docs/exemples/pavello-mies/pavello-mies.html) con el navegador de las gafas y [cuéntanos cómo ha ido en GitHub](https://github.com/moominot/ingetrazo-render-studio-tour/issues): qué modelo tienes, si puedes entrar y si puedes moverte de un punto a otro. El modo Cardboard, con el móvil dentro de unas gafas de cartón, es otro.
