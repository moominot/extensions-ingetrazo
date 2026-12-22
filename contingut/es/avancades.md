# Versiones avanzadas
Las extensiones y versiones nuevas salen primero en nuestro catálogo. Al gestor de IngeTrazo llegan cuando el catálogo oficial las ha revisado.

{versions}

**Antes de instalar ninguna:** una extensión es código Python con el mismo acceso al ordenador que IngeTrazo, y las versiones avanzadas no han pasado la revisión oficial. Instálalas solo si confías en ellas.

## Con el gestor

Sirve para las extensiones que **aún no están en el catálogo oficial**. Hace falta IngeTrazo 0.6.3 o posterior, y el catálogo solo se añade una vez.

1. Abre **Extensiones ▸ Gestionar extensiones…**.
2. Pulsa **Fuentes…** y después **Añadir URL de catálogo**.
3. Pega esta dirección:

{cataleg}

4. Instala la extensión desde la lista y reinicia IngeTrazo.

## A mano

Sirve para tener una versión más nueva de una extensión que **ya está en el catálogo oficial**. En ese caso, el gestor siempre muestra la oficial, aunque sea más antigua.

1. Descarga el ZIP desde la columna **Avanzada** de la tabla.
2. Si ya tienes la extensión, desinstálala desde el gestor.
3. Elige **Abrir carpeta de complementos** en el menú de extensiones y, después, cierra IngeTrazo.
4. Descomprime ahí el ZIP. Debe quedar, por ejemplo, `plugins/asset_manager/__init__.py`, sin ninguna carpeta intermedia.
5. Vuelve a abrir IngeTrazo.

El gestor no actualiza las extensiones instaladas a mano. Para volver a la versión oficial, sustitúyela desde el gestor.

## ¿Has encontrado un error?

Cuéntalo en la pestaña **Issues** del repositorio de la extensión, con la versión de IngeTrazo y la de la extensión. El enlace está al pie de cada manual.
