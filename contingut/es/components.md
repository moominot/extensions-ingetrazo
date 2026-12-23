# Componentes dinámicos y archivos .skp
IngeTrazo ya lo hace solo desde la versión 0.6.6. Por eso hemos retirado estas dos extensiones de los dos catálogos, el oficial y el nuestro, y dejamos los ZIP para quien trabaja con una versión anterior.

![Opciones de una ventana dinámica](img/components.webp "Una ventana con sus opciones: hojas, tipo, medidas, materiales. Captura hecha con la extensión, en catalán.")

## Cuándo hacen falta

- **Con IngeTrazo 0.6.6 o posterior**, no las instales: el programa abre, cambia, crea y exporta componentes dinámicos.
- **Con una versión anterior**, todavía te sirven. Descarga el ZIP al final de la página e instálalo a mano. La tabla dice qué le falta a cada versión.
- **Si ya las tienes**, siguen funcionando. Cuando pases a la 0.6.6, puedes desinstalarlas desde el gestor.

El gestor ya no las ofrece: solo se instalan a mano, con el ZIP. No tendrán versiones nuevas.

| Qué hace | Extensión | En el programa desde |
|---|---|---|
| Cambiar opciones, atributos y fórmulas | Componentes dinámicos | 0.6.4 |
| Plano de corte de ventanas y puertas | Componentes dinámicos | 0.6.5 |
| Escalar redibujando el componente | Componentes dinámicos | 0.6.6 |
| Abrir un .skp conservando las piezas y los datos | Componentes paramétricos | 0.6.5 |
| Luces y objetos de Enscape | Componentes paramétricos | 0.6.5 |
| Exportar un .skp con los componentes dinámicos | Componentes paramétricos | 0.6.6 |

El motor de fórmulas y los paneles del programa parten de estas extensiones. Los datos se guardan igual, y el programa lee los modelos que hiciste con ellas.

## Cómo se hace en el programa

1. **Abrir un .skp:** impórtalo como cualquier otro archivo. Los componentes dinámicos llegan con sus opciones y fórmulas.
2. **Cambiar un componente:** selecciónalo y ve a **Opciones del componente**, en el panel **Propiedades**.
3. **Hacer uno nuevo:** en el mismo sitio, pulsa **Atributos…**
4. **Volver a SketchUp:** expórtalo con **SKP 2017 (.skp)…**

El programa también hace cosas que las extensiones no hacen: las acciones de clic (`onClick`) con animación, y las ventanas y puertas de un .skp que abren su hueco al importarlas.

## Qué tienen solo las extensiones

La ayuda del botón **?**, que explica cada atributo y cada función con un ejemplo, y el acceso desde una barra propia y el menú del botón derecho.

## Si tienes una versión anterior

- **Abrir y exportar:** en el menú **Extensiones**, elige **Importar .skp conservando los componentes…** o **Exportar .skp con componentes dinámicos…** El archivo es de formato 2017.
- **Cambiar un componente:** selecciónalo, abre **Opciones del componente**, cambia los valores y aplícalos.
- **Hacer uno nuevo:** selecciona un grupo, abre **Atributos del componente** y añade un valor o una fórmula que empiece por `=`.
- **Ventanas que cortan el muro:** **Plano de corte…** dice qué lado queda a ras de la pared.

## Qué no hacen

Ni las extensiones ni el programa tienen algunas funciones de geometría, como `FACEAREA`. En cuatro componentes reales comparados con SketchUp 2026, la extensión dejó todas las piezas visibles en el mismo sitio, y también 23 de los 24 cambios probados.
