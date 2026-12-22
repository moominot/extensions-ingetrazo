# Components dinàmics i fitxers .skp
Dues extensions per continuar fent servir els components dinàmics de SketchUp a IngeTrazo: obrir-los, canviar-ne les opcions, fer-ne de nous i tornar-los a exportar.

![Opcions d'una finestra dinàmica](img/components.webp "Una finestra amb les seves opcions: fulles, tipus, mides, materials.")

## Quines dues

- **Components paramètrics des de .skp** obre i desa fitxers .skp conservant els components i les dades de cada peça. També porta les escenes i les llums d'Enscape.
- **Components dinàmics: opcions i fórmules** canvia les opcions i en crea de nous. No necessita cap fitxer .skp.

Cada una s'instal·la per separat i funciona sola.

## Obrir i exportar un .skp

1. Al menú **Extensions**, tria **Importa .skp mantenint els components…**.
2. Treballa-hi com vulguis.
3. Per tornar a SketchUp, tria **Exporta .skp amb components dinàmics…**. El fitxer és de format 2017, que obren totes les versions posteriors.

## Canviar un component

1. Selecciona'l i obre **Opcions del component**.
2. Canvia els valors i prem **Aplica**. Es redibuixa: còpies, peces amagades, mides, girs i materials.

També pots fer servir l'eina **Escala**: només surten els tiradors que el component permet, i en acabar es redibuixa en lloc d'estirar-se.

## Fer-ne un de nou

1. Selecciona un grup i obre **Atributs del component**.
2. Afegeix-hi un atribut: el component passa a ser dinàmic.
3. Escriu un valor o una fórmula que comenci amb `=`, i decideix què en veurà qui el faci servir.

El botó **?** explica cada atribut i cada funció amb un exemple.

## Finestres que tallen el mur

**Pla de tall…** diu quin costat del component va arran de paret, i una fletxa mostra cap on talla. El forat segueix la mida de la finestra.

## Què no fa

No hi ha OnClick, animacions ni algunes funcions de geometria com `FACEAREA`. En quatre components reals comparats amb SketchUp 2026, totes les peces visibles van quedar al mateix lloc, i també 23 dels 24 canvis provats.
