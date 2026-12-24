# Render Studio
Renders fotográficos desde IngeTrazo: eliges una luz y un estilo, te mueves por una vista previa en vivo y haces la captura. Después puedes retocarla sin volver a renderizar.

![El panel de Render Studio dentro de IngeTrazo](img/render-studio.webp "El panel, con los ocho preajustes (interfaz en catalán). Modelo: Pabellón de Barcelona.")

## Qué necesitas

- **IngeTrazo 0.6.5 o posterior** ya incluye Render Studio. Para tener una versión más nueva, instálala desde el gestor de extensiones.
- **Blender 4.2 o posterior.** Si IngeTrazo no lo encuentra, el panel lo dice arriba y te ayuda a elegirlo o a descargarlo.

## La primera imagen

1. Abre el panel desde el menú **Extensiones**.
2. En la pestaña **Principal**, elige una luz: Sol, Nubes, Hora dorada, Noche o Interior. También puedes partir de un preajuste.
3. Pulsa **Vista previa** y mueve la cámara como en la vista 3D.
4. Cuando te guste, pulsa **Captura**.

![La ventana de vista previa](img/vista-previa.webp "La vista previa mantiene Blender abierto y sigue lo que haces en el dibujo.")

Dos interruptores deciden qué sigue la vista previa: **Seguir la cámara** y **Seguir los cambios**. Si los apagas, **Actualizar** trae los cambios una sola vez.

## El panel

- **Principal:** preajustes, luz, cámara y calidad.
- **Estilo:** superficie, contornos y acabado. Se combinan: maqueta blanca con contornos, boceto sobre papel, acuarela, rayos X.
- **Entorno:** sol y cielo, sombras, fondo, suelo, horizonte y niebla. El horizonte puede ser un bosque o unas montañas realistas desde la 0.39.0.
- **Sección:** los planos de corte del dibujo, con la tapa y el contorno del corte.
- **Salida:** proyección, tamaño, formato, capas de postprocesado y qué se renderiza.

El **modo experto** añade una pestaña con todos los ajustes y un buscador. El ojo de cada ajuste decide si también aparece en su pestaña.

<div class="tira">

![Maqueta blanca](img/estil-maqueta.webp "Maqueta blanca")

![Boceto](img/estil-esbos.webp "Boceto")

![Análisis de luz](img/estil-analisi.webp "Análisis de luz, en lux")

</div>

## Materiales y luces

**Materiales** abre los materiales del modelo con sus ajustes de render: tipo, color, relieve, reflejo y transparencia. Si descargas un juego de texturas (de Poly Haven o ambientCG, por ejemplo), Render Studio encuentra los mapas y los usa por sí solo.

**Luces** tiene cuatro clases: puntual, foco, área y sol. Hay luces preparadas, desde una vela hasta una farola. Se colocan con un clic en la vista 3D y, desde la 0.38.0, son objetos del dibujo: puedes moverlas, girarlas y copiarlas.

![El editor de materiales](img/editor-materials.webp "El editor de materiales con la trama de tejido.")

## Retocar la imagen terminada

Cuando acaba la captura, la misma ventana permite cambiar la exposición, el contraste, la saturación, la calidez y los contornos al instante. Si en **Salida** marcas las **capas de postprocesado**, hay tres tarjetas más:

- **Distancia:** niebla, desenfoque y un cielo nuevo.
- **Material:** haz clic en un material de la imagen y cambia su color.
- **Luz:** sube o baja la luz directa, la rebotada y los reflejos.

También puede guardar un PSD de 16 bits con las capas. Se ha probado con GIMP 3.2, pero no con Krita ni con Photoshop.

![Retoque de una imagen terminada](img/retoc.webp "Los contornos son líneas vectoriales hasta que guardas la imagen.")

## Escenas, panorámicas y vídeo

En **Salida**, en **Qué renderizar**, eliges la vista actual, las escenas marcadas o un **vídeo** MP4 en el que la cámara va de una escena a otra. Primero calcula cuánto tardará, y un vídeo cancelado continúa donde estaba. Las panorámicas pueden ser planas o de 360°.
