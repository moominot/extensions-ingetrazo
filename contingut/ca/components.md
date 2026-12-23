# Components dinàmics i fitxers .skp
IngeTrazo ja ho fa sol des de la versió 0.6.6. Per això hem retirat aquestes dues extensions dels dos catàlegs, l'oficial i el nostre, i en deixem els ZIP per a qui treballa amb una versió anterior.

![Opcions d'una finestra dinàmica](img/components.webp "Una finestra amb les seves opcions: fulles, tipus, mides, materials. Captura feta amb l'extensió.")

## Quan calen

- **Amb IngeTrazo 0.6.6 o posterior**, no les instal·lis: el programa obre, canvia, crea i exporta components dinàmics.
- **Amb una versió anterior**, encara et serveixen. Baixa'n el ZIP al final de la pàgina i instal·la'l a mà. La taula diu què falta a cada versió.
- **Si ja les tens**, continuen funcionant. Quan passis a la 0.6.6, les pots desinstal·lar des del gestor.

El gestor ja no les ofereix: només s'instal·len a mà, amb el ZIP. No tindran versions noves.

| Què fa | Extensió | Al programa des de |
|---|---|---|
| Canviar opcions, atributs i fórmules | Components dinàmics | 0.6.4 |
| Pla de tall de finestres i portes | Components dinàmics | 0.6.5 |
| Escalar redibuixant el component | Components dinàmics | 0.6.6 |
| Obrir un .skp conservant les peces i les dades | Components paramètrics | 0.6.5 |
| Llums i objectes d'Enscape | Components paramètrics | 0.6.5 |
| Exportar un .skp amb els components dinàmics | Components paramètrics | 0.6.6 |

El motor de fórmules i els panells del programa parteixen d'aquestes extensions. Les dades es desen igual, i el programa llegeix els models que hi vas fer.

## Com es fa al programa

1. **Obrir un .skp:** importa'l com qualsevol altre fitxer. Els components dinàmics arriben amb les opcions i les fórmules.
2. **Canviar un component:** selecciona'l i ves a **Opcions del component**, al tauler **Propietats**.
3. **Fer-ne un de nou:** al mateix lloc, prem **Atributs…**
4. **Tornar a SketchUp:** exporta'l amb **SKP 2017 (.skp)…**

El programa també fa coses que les extensions no fan: les accions de clic (`onClick`) amb animació, i les finestres i portes d'un .skp que obren el forat en importar-les.

## Què només tenen les extensions

L'ajuda del botó **?**, que explica cada atribut i cada funció amb un exemple, i l'accés des d'una barra pròpia i del menú del botó dret.

## Si tens una versió anterior

- **Obrir i exportar:** al menú **Extensions**, tria **Importa .skp mantenint els components…** o **Exporta .skp amb components dinàmics…** El fitxer és de format 2017.
- **Canviar un component:** selecciona'l, obre **Opcions del component**, canvia els valors i aplica'ls.
- **Fer-ne un de nou:** selecciona un grup, obre **Atributs del component** i afegeix-hi un valor o una fórmula que comenci per `=`.
- **Finestres que tallen el mur:** **Pla de tall…** diu quin costat queda arran de la paret.

## Què no fan

Ni les extensions ni el programa tenen algunes funcions de geometria, com `FACEAREA`. En quatre components reals comparats amb SketchUp 2026, l'extensió va deixar totes les peces visibles al mateix lloc, i també 23 dels 24 canvis provats.
