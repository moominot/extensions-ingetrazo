# Render Studio 360 Tour
Marca punts de vista al model i en surt una visita virtual de 360° en un sol fitxer HTML, que s'obre a qualsevol navegador, també al mòbil.

![Zones, punts i etiquetes al tauler](img/tour.webp "Les zones i els punts de la visita, sobre el model del Pavelló.")

**[Obre la visita de mostra del Pavelló](https://moominot.github.io/ingetrazo-render-studio-tour/docs/exemples/pavello-mies/pavello-mies.html)**, feta amb aquesta extensió: vuit punts, dos mapes i un vídeo del recorregut.

![La visita de mostra, oberta al navegador](img/visita-mostra.webp "La visita de mostra, al punt d'arribada.")

La mostra porta interruptors (hora del dia, paret de llum i mobiliari) i botons dins les etiquetes, tots dos des de la 0.6.0.

## Què necessites

Render Studio i Blender 4.2 o posterior.

## La primera visita

1. **Crea una zona** i, amb la zona triada, prem **Afegeix punt** i clica al terra. Cada punt és una escena, amb l'ull a 1,6 m.
2. **Posa-hi la llum.** Amb un punt seleccionat, **Vista prèvia** obre la finestra de Render Studio des d'aquell lloc. Cada punt pot tenir un cel diferent.
3. **Fes el mapa.** El botó de mapa de cada zona en crea un d'isomètric, tallat a l'alçada dels ulls, o fa servir una escena teva.
4. **Afegeix etiquetes** amb text, imatges i vídeos enllaçats.
5. Tria el títol, el tema i la resolució (1024 per provar, 2048 o 4096) i prem **Genera**.

Els enllaços entre punts es calculen sols segons què es veu des de cada lloc. Si tornes a generar la visita, només es refan els punts que han canviat.

## Interruptors i etiquetes

![Un interruptor obert a la visita](img/tour-interruptors.webp "L'interruptor de l'hora del dia, obert, i el del mobiliari.")

**Interruptors.** Canvien la panoràmica sense moure't de lloc: llums enceses o apagades, un altre mobiliari, una altra hora.

1. Selecciona un punt, prem **Afegeix una acció** i clica on ha d'anar el botó.
2. Posa-hi les opcions. La primera és el que ja es veu; cada una de les altres té una escena pròpia.
3. Selecciona cada opció a l'arbre, ajusta el model o la llum i prem el botó d'actualitzar.

**Botons a altres punts.** Dins d'una etiqueta pots posar botons que porten a altres punts. Amb uns quants, l'etiqueta fa d'ascensor.

## Al mòbil i amb ulleres

La visita té giroscopi, mode Cardboard i realitat virtual al navegador. Tots tres només funcionen si el fitxer es serveix per https, per exemple amb GitHub Pages. En mode Cardboard, tot es fa mirant: els punts, les etiquetes i el menú. El giroscopi i el mode Cardboard s'han provat amb un Xiaomi 17T.

### Busquem provadors amb ulleres VR

El mode de realitat virtual per a ulleres com les Meta Quest **encara no s'ha provat amb un aparell real**. Si en tens, obre la [visita de mostra](https://moominot.github.io/ingetrazo-render-studio-tour/docs/exemples/pavello-mies/pavello-mies.html) amb el navegador de les ulleres i [explica'ns com ha anat a GitHub](https://github.com/moominot/ingetrazo-render-studio-tour/issues): quin model tens, si hi pots entrar i si et pots moure d'un punt a l'altre. El mode Cardboard, amb el mòbil dins unes ulleres de cartró, és un altre.
