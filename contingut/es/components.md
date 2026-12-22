# Componentes dinámicos y archivos .skp
Dos extensiones para seguir usando los componentes dinámicos de SketchUp en IngeTrazo: abrirlos, cambiar sus opciones, hacer otros nuevos y volver a exportarlos.

![Opciones de una ventana dinámica](img/components.webp "Una ventana con sus opciones: hojas, tipo, medidas, materiales (en catalán).")

## Cuáles son

- **Componentes paramétricos desde .skp** abre y guarda archivos .skp conservando los componentes y los datos de cada pieza. También trae las escenas y las luces de Enscape.
- **Componentes dinámicos: opciones y fórmulas** cambia las opciones y crea otros nuevos. No necesita ningún archivo .skp.

Cada una se instala por separado y funciona sola.

## Abrir y exportar un .skp

1. En el menú **Extensiones**, elige **Importar .skp conservando los componentes…**.
2. Trabaja como quieras.
3. Para volver a SketchUp, elige **Exportar .skp con componentes dinámicos…**. El archivo es de formato 2017, que abren todas las versiones posteriores.

## Cambiar un componente

1. Selecciónalo y abre **Opciones del componente**.
2. Cambia los valores y aplícalos. Se redibuja: copias, piezas ocultas, medidas, giros y materiales.

También puedes usar la herramienta **Escala**: solo aparecen los tiradores que el componente permite, y al acabar se redibuja en lugar de estirarse.

## Hacer uno nuevo

1. Selecciona un grupo y abre **Atributos del componente**.
2. Añade un atributo: el componente pasa a ser dinámico.
3. Escribe un valor o una fórmula que empiece por `=`, y decide qué verá quien lo use.

El botón **?** explica cada atributo y cada función con un ejemplo.

## Ventanas que cortan el muro

**Plano de corte…** dice qué lado del componente va a ras de la pared, y una flecha muestra hacia dónde corta. El hueco sigue la medida de la ventana.

## Qué no hace

No hay OnClick, animaciones ni algunas funciones de geometría como `FACEAREA`. En cuatro componentes reales comparados con SketchUp 2026, todas las piezas visibles quedaron en el mismo sitio, y también 23 de los 24 cambios probados.
