# Render Studio
Renders fotogràfics des d'IngeTrazo: tries una llum i un estil, et mous per una vista prèvia en viu i fas la captura. Després la pots retocar sense tornar a renderitzar.

![El tauler de Render Studio dins d'IngeTrazo](img/render-studio.webp "El tauler, amb els vuit predefinits. Model: Pavelló de Barcelona.")

## Què necessites

- **IngeTrazo 0.6.5 o posterior** ja porta Render Studio. Per tenir-ne una versió més nova, instal·la-la des del gestor d'extensions.
- **Blender 4.2 o posterior.** Si IngeTrazo no el troba, el tauler ho diu a dalt i t'ajuda a triar-lo o a baixar-lo.

## La primera imatge

1. Obre el tauler des del menú **Extensions**.
2. A la pestanya **Principal**, tria una llum: Sol, Núvol, Hora daurada, Nit o Interior. També pots partir d'un predefinit.
3. Prem **Vista prèvia** i mou la càmera com a la vista 3D.
4. Quan t'agradi, prem **Captura**.

![La finestra de vista prèvia](img/vista-previa.webp "La vista prèvia manté el Blender obert i segueix el que fas al dibuix.")

Dos interruptors decideixen què segueix la vista prèvia: **Segueix la càmera** i **Segueix els canvis**. Si els apagues, **Actualitza** porta els canvis un sol cop.

## El tauler

- **Principal:** predefinits, llum, càmera i qualitat.
- **Estil:** superfície, contorns i acabat. Es combinen: maqueta blanca amb contorns, esbós sobre paper, aquarel·la, raig X.
- **Entorn:** sol i cel, ombres, fons, terra, horitzó i boira. L'horitzó pot ser un bosc o unes muntanyes realistes des de la 0.39.0.
- **Secció:** els plans de tall del dibuix, amb la tapa i el contorn del tall.
- **Sortida:** projecció, mida, format, capes de post-processat i què es renderitza.

El **mode expert** afegeix una pestanya amb tots els ajustos i un cercador. L'ull de cada ajust decideix si també surt a la seva pestanya.

<div class="tira">

![Maqueta blanca](img/estil-maqueta.webp "Maqueta blanca")

![Esbós](img/estil-esbos.webp "Esbós")

![Anàlisi de llum](img/estil-analisi.webp "Anàlisi de llum, en lux")

</div>

## Materials i llums

**Materials** obre els materials del model amb els seus ajustos de render: tipus, color, relleu, reflex i transparència. Si baixes un joc de textures (de Poly Haven o ambientCG, per exemple), Render Studio troba els mapes i els fa servir tot sol.

**Llums** en té de quatre menes: puntual, focus, àrea i sol. N'hi ha de preparades, des d'una espelma fins a un fanal de carrer. Es col·loquen amb un clic a la vista 3D i, des de la 0.38.0, són objectes del dibuix: les pots moure, girar i copiar.

![L'editor de materials](img/editor-materials.webp "L'editor de materials amb la trama de teixit.")

## Retocar la imatge acabada

Quan acaba la captura, la mateixa finestra permet canviar l'exposició, el contrast, la saturació, la calidesa i els contorns a l'instant. Si a **Sortida** marques les **capes de post-processat**, hi ha tres targetes més:

- **Distància:** boira, desenfocament i un cel nou.
- **Material:** clica un material a la imatge i canvia'n el color.
- **Llum:** puja o baixa la llum directa, la rebotada i els reflexos.

També pot desar un PSD de 16 bits amb les capes. S'ha provat amb el GIMP 3.2, però no amb el Krita ni amb el Photoshop.

![Retoc d'una imatge acabada](img/retoc.webp "Els contorns són línies vectorials fins que deses la imatge.")

## Escenes, panoràmiques i vídeo

A **Sortida**, a **Què renderitzar**, tries la vista actual, les escenes marcades o un **vídeo** MP4 en què la càmera va d'una escena a l'altra. Primer calcula quant trigarà, i un vídeo cancel·lat continua on era. Les panoràmiques poden ser planes o de 360°.
