# CTE Escaleras y rampas
Levanta una escalera o una rampa a partir de la planta dibujada y dice si cumple las medidas del DB SUA 1 del Código Técnico.

![Tipos de escalera](img/escales.webp "Rectas, en L, en U, curvas y helicoidales, cada una desde su planta.")

## Cómo funciona

1. Pon el dibujo de la planta dentro de un **grupo** y selecciónalo.
2. Pulsa **Levantar la escalera**.
3. Haz clic en el punto de llegada o escribe la altura.
4. Ajústala: un entero cambia el número de contrahuellas y una medida como `2,90` o `3m` cambia la altura.

Entiende contornos cerrados, con líneas de peldaño o sin ellas, líneas abiertas y círculos. En los giros puedes elegir rellano o peldaños compensados, y la construcción puede ser maciza, con losa o con pletinas.

## Rampas

Sobre las mismas plantas, elige **Rampa**. Puedes dejar que llene la planta o pedir una pendiente, por ejemplo `8`. Los tramos demasiado largos se parten con rellanos.

![Tipos de rampa](img/rampes.webp "Las mismas plantas, con rampa.")

## La comprobación

![El recuadro DB SUA 1](img/db-sua.webp "El veredicto para cada uso. Los motivos aparecen al pasar el ratón (interfaz en catalán).")

El panel dice si **cumple** o **no cumple** para cada uso. El reparto automático no busca cumplir: sigue la regla de 60 a 65 cm (dos contrahuellas y una huella).

**No sustituye la lectura de la norma ni el criterio del técnico.** No comprueba, entre otras cosas, pasamanos, barandillas, altura libre ni la anchura según la ocupación. El texto oficial está en [codigotecnico.org](https://www.codigotecnico.org/).
