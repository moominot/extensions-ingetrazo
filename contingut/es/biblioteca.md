# Biblioteca de Render Studio
Modelos, materiales, fondos de 360° y luces en un solo sitio: los del dibujo, los de tus carpetas y los de webs gratuitas. También funciona sin Render Studio.

![Tres pestañas de la Biblioteca](img/biblioteca.webp "Modelos del dibujo, materiales de ambientCG y luces preparadas (interfaz en catalán).")

## Cómo funciona

1. Abre la pestaña de la Biblioteca y elige **Modelos**, **Materiales**, **Fondos** o **Luces**.
2. En **Dónde buscar**, elige el dibujo, tu catálogo o una web.
3. Elige un elemento y pulsa **Insertar**. Un modelo sigue el cursor hasta que haces clic; un material carga el bote de pintura; un fondo pasa a ser el cielo de 360°.

La pestaña **Luces** necesita Render Studio 0.38.0 o posterior.

## Tu catálogo

- **Añadir una carpeta al catálogo…**, en el menú, incorpora cualquier carpeta del ordenador. Puedes hacer que se vigile en tiempo real: lo que descargas en ella aparece enseguida. También dices si contiene de todo o solo modelos, materiales, fondos o luces.
- **Fotos de 360°:** las panorámicas en JPG o PNG de una carpeta marcada como **Fondos** sirven de cielo.
- **Guardar** lleva al catálogo un modelo, un material o una luz del dibujo.
- **Archivo…** inserta un archivo sin añadirlo al catálogo: IGZ, SKP, glTF, GLB, OBJ, DAE, STL, DXF, DWG o IES. El DWG aún no se ha probado.
- Con el botón derecho, **Categorías…** pone categorías a cualquier elemento, y después puedes filtrar por ellas.

![La Biblioteca dentro de IngeTrazo](img/biblioteca-programa.webp "Perfiles de luz de dominio público, con el tema oscuro.")

## Webs gratuitas

**Poly Haven** (modelos, materiales y fondos) y **ambientCG** (materiales y fondos) tienen licencia CC0: puedes usarlos en cualquier proyecto. Los materiales llegan con todos los mapas y a tamaño real.

## Modelos pesados: proxies

**Insertar como proxy** pone en el dibujo un volumen ligero en lugar del modelo. Render Studio renderiza en su sitio el modelo completo. Con el botón derecho puedes mostrar el original o volver al proxy.

![Una mesa como proxy y como modelo completo](img/proxies.webp "A la izquierda, los proxies; a la derecha, el modelo completo.")

## Personas y animales

En **Modelos**, elige **En línea: Personas**. Son 74 figuras ligeras (47 personas y grupos, y 27 animales), ya con su postura, que se descargan cuando las usas. Ocho caminan o corren, y Render Studio 0.38.0 las hace avanzar en los vídeos.

![Cuatro personas caminando](img/caminants.mp4 "Cuatro de las figuras que caminan. Vídeo hecho directamente con Blender.")

![Toda la colección](img/persones.webp "La colección completa.")

Están hechas a partir de los avatares Microsoft Rocketbox (© 2020 Microsoft, licencia MIT). Se pueden usar en trabajos comerciales. La colección no es oficial de Microsoft.

## Módulos opcionales: IKEA y BIMobject

Son dos extensiones aparte y **no oficiales**, sin ninguna relación con estas empresas. No incluyen ningún modelo: cada persona los descarga bajo las condiciones de uso de cada web. La primera vez aparece un aviso que hay que aceptar.

<div class="tira dos">

![El aviso del módulo de IKEA](img/ikea-avis.webp "El aviso inicial del módulo de IKEA.")

![El aviso del módulo de BIMobject](img/bim-avis.webp "El aviso inicial del módulo de BIMobject.")

</div>

- **Muebles de IKEA:** busca por nombre o número de artículo y coloca el mueble a tamaño real, en la capa de su categoría y con clase IFC. **Tejido o color** cambia el modelo elegido o los que ya están en el dibujo. Usa servicios web que no son públicos y puede dejar de funcionar.
- **Objetos BIM:** busca en BIMobject con tu clave de desarrollador. Sin clave, **Web** abre la búsqueda en el navegador y **Archivo…** inserta lo que descargues. La búsqueda con una clave real aún no se ha probado.

Con la Biblioteca 0.10.0 o posterior, los dos aparecen en la pestaña **Modelos**, dentro de **Dónde buscar**. Con una anterior, o sin la Biblioteca, tienen pestaña propia.
