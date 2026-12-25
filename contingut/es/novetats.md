# Novedades
Qué ha cambiado en cada extensión, con lo más reciente arriba.

## Diciembre de 2026

### 26 de diciembre · Estilos para Render Studio

**Cuarenta y nueve estilos para descargar.** Bauhaus, cianotipo, manga, pop art, autocromo o clave baja: un clic cambia los colores, los contornos, las sombras y el fondo del render. Están en la página [Estilos](estils.html), gratis y sin obligación de citar a nadie, y funcionan con Render Studio 0.39.0.

- **Comparte los tuyos:** la misma página explica cómo enviarlos.
- Las imágenes de ejemplo están hechas con Cycles. Con EEVEE no se han probado y pueden salir distintas.

### 25 de diciembre · Plant Studio 0.3.1

**Trepadoras en paredes grandes.** La hiedra ya no deja un lado de la pared vacío, y la buganvilla conserva las hojas. Se sigue respetando el límite de triángulos: si hojas y flores no caben, se ponen menos de ambas.

- El mensaje de debajo del botón Planta se lee mejor.
- El panel y los nombres de las plantas están en 18 idiomas más. No los ha revisado ningún hablante nativo.

Las plantas son esquemáticas: no pretenden ser fieles a la realidad.

### 24 de diciembre · Render Studio 360 Tour 0.6.1

En el móvil, con el giroscopio, un interruptor de dos opciones cambiaba solo cada dos segundos mientras lo mirabas. Ahora cambia una sola vez, y no vuelve a hacerlo hasta que miras a otro sitio y vuelves. Se ha probado en un móvil simulado. Para corregir una visita ya publicada, vuelve a generarla: no se rehace ninguna panorámica.

### 24 de diciembre · Render Studio 360 Tour 0.6.0

Estas son las novedades más visibles. La lista completa, en inglés, está en [GitHub](https://github.com/moominot/ingetrazo-render-studio-tour/releases/tag/v0.6.0).

**Interruptores.** Un botón en el modelo cambia la panorámica sin moverte del sitio: luces, mobiliario, hora del día. Un punto puede tener varios, y uno puede depender de otro.

![Un interruptor abierto en la visita](img/tour-interruptors.webp "El interruptor de la hora del día, abierto, y el del mobiliario.")

- **Etiquetas:** pueden llevar botones a otros puntos, se abren solo con un clic y ya no se tapan entre ellas.
- **Giroscopio:** con el móvil en horizontal, las etiquetas y las flechas quedan derechas. Lo que mantienes en el centro se abre solo, y puedes seguir tocando la pantalla.
- **Movimiento más suave** con el giroscopio y con Cardboard.
- **Vídeos a pantalla completa**, también con Cardboard si son MP4. Los de YouTube y Vimeo no se ven ahí.
- **Luz de cada punto:** cada panorámica sale con la luz de su escena. Antes podían salir todas con la de la primera.

El movimiento suave, los vídeos a pantalla completa y las etiquetas nuevas solo se han probado en un móvil simulado. Para tenerlo en una visita ya publicada, vuelve a generarla.

### 24 de diciembre · Render Studio 0.39.0

Estas son las novedades más visibles. La lista completa, en inglés, está en [GitHub](https://github.com/moominot/ingetrazo-render-studio/releases/tag/v0.39.0).

**Modelos grandes y césped con EEVEE.** La vista previa se mueve mucho más rápido sobre el césped, y ya no faltan sombras en los modelos grandes si la tarjeta gráfica tiene memoria suficiente.

**Bosques y montañas realistas.** Están en **Entorno**, dentro del horizonte. El cielo y las nubes del aspecto se ven por encima, y el sol los ilumina: cambian con la hora, también de noche.

![El Pabellón con un bosque al fondo](img/bosc.webp "El Pabellón de Barcelona con el bosque realista al fondo.")

- **Vidrios:** opción de doble cara para los dibujados con una sola cara, y **translucidez** para hacer vidrio opal.
- **Elegir un material** con un clic en la imagen de la vista previa.
- **Fotos de 360° con el cielo recortado:** el hueco se llena con el cielo del aspecto.
- **Contornos de los modelos grandes:** la ventana ya no se queda parada unos minutos en cada render.
- **Césped:** el suelo de debajo ya no hace puntos brillantes.
- **Tamaño de la imagen de un material:** el cambio llega a todas las caras que lo llevan, también a las movidas, giradas o importadas. Las que has escalado a mano no cambian.
- **Deslizadores de Materiales y Luces:** el cambio se aplica al soltarlos, y ya no se atascan.

### 23 de diciembre · Render Studio 360 Tour 0.5.2

Las panorámicas ahora usan los materiales que has ajustado en Render Studio: vidrios de doble cara, relieves, mapas. Hasta ahora el Tour no los leía, y en los vidrios dibujados con una sola cara podía verse un círculo. Para corregir una visita ya publicada, vuelve a generarla.

### 23 de diciembre · Render Studio 360 Tour 0.5.1

Al terminar de generar la visita, el panel vuelve a decir «Hecho» aunque haya avisos sobre los enlaces. Esos avisos ahora salen traducidos y con el nombre de los puntos. No hace falta volver a generar las visitas.

### 22 de diciembre · Render Studio 0.38.0

Estas son las novedades más visibles. La lista completa, en inglés, está en [GitHub](https://github.com/moominot/ingetrazo-render-studio/releases/tag/v0.38.0).

**Exteriores mejor iluminados con EEVEE.** El motor rápido mide la luz que rebota alrededor del modelo. Lo que queda en sombra ya no sale iluminado como si no hubiera nada delante, y la vista previa sigue la cámara con más fluidez.

![Antes y ahora con EEVEE](img/eevee.webp "La misma vista con EEVEE: a la izquierda, antes; a la derecha, ahora.")

**Gente que camina en los vídeos.** Las personas de la Biblioteca que caminan avanzan en línea recta, hacia donde miran.

![Cuatro personas caminando](img/caminants.mp4 "Cuatro de las figuras que caminan. Vídeo hecho directamente con Blender.")

**Tejido natural.** Un relieve de trama con los hilos a tamaño real, para lino y algodón.

![Terciopelo y tejido natural](img/teixits.webp "El mismo asiento con el preajuste de terciopelo y con el de tejido natural.")

- **Luces:** cada luz nueva es un objeto del dibujo, que puedes mover, girar y copiar con las herramientas de IngeTrazo.
- **Archivos de Blender:** los editores de materiales y de luces abren archivos `.blend`.
- **Materiales:** sustituir uno por otro, ver dónde se usa y fusionar copias.
- **Fondos favoritos:** una estrella guarda los fondos que quieres tener en todos los dibujos.
- **Profundidad de campo:** el control dice qué número f le corresponde.

### 22 de diciembre · Biblioteca de Render Studio 0.10.0

- **Personas y animales:** 74 figuras ligeras, ya con su postura.
- **IKEA y BIMobject** salen dentro de la pestaña Modelos, si tienes sus módulos.
- **Fotos de 360°** en JPG o PNG como fondo, desde tus carpetas.
- **Qué hay en cada carpeta:** lo dices al añadirla, y solo sale en las pestañas que le tocan.

### 22 de diciembre · Muebles de IKEA 0.5.0 y Objetos BIM 0.3.0

Con la Biblioteca 0.10.0, los dos salen en ella como fuentes en lugar de tener pestaña propia.

### 22 de diciembre · LivePath 0.6.0

Puedes escribir la longitud del tramo que dibujas. En pendientes, el perfil del muro se mantiene vertical o perpendicular al trazo.

### 20 de diciembre · Biblioteca de Render Studio 0.9.0

Pestaña nueva de **Luces**, ventana renovada, botón **Archivo…** con más formatos y materiales con nombre.

![La Biblioteca nueva](img/biblioteca.webp "La ventana nueva de la Biblioteca (interfaz en catalán).")

### 20 de diciembre · Muebles de IKEA 0.4.0 y Objetos BIM 0.2.0

Primera versión de los dos módulos opcionales y no oficiales de la Biblioteca. Solo están en el catálogo avanzado.

### 20 de diciembre · Render Studio 0.37.0

Menú del botón derecho en la lista de materiales: seleccionar todo lo que lleva un material, pintar, duplicar, guardar, eliminar y cambiar el nombre.

### 18 de diciembre · Render Studio 0.36.1

Vuelve a funcionar todo con Blender 4.2 a 4.5, gracias a las correcciones de Marco Sumari.

### 17 de diciembre · Render Studio 0.36.0

**Vídeo:** la cámara va de una escena a otra y sale un MP4. Incluye ondas suaves en el agua y un cálculo previo del tiempo.

### 17 de diciembre · Render Studio 360 Tour 0.5.0

Menú de Cardboard a la altura de los ojos, zoom con la mirada e información del proyecto.
