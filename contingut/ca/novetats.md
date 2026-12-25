# Novetats
Què ha canviat a cada extensió, amb la més recent a dalt.

## Desembre de 2026

### 26 de desembre · Estils per a Render Studio

**Quaranta-nou estils per baixar.** Bauhaus, cianotip, manga, pop art, autocrom o clau baixa: un clic canvia els colors, els contorns, les ombres i el fons del render. Són a la pàgina [Estils](estils.html), gratuïts i sense obligació de citar ningú, i funcionen amb Render Studio 0.39.0.

- **Comparteix els teus:** la mateixa pàgina explica com enviar-los.
- Les imatges d'exemple són fetes amb Cycles. Amb EEVEE no s'han provat i poden sortir diferents.

### 25 de desembre · Plant Studio 0.3.1

**Enfiladisses en parets grans.** L'heura ja no deixa un costat de la paret buit, i la buguenvíl·lea conserva les fulles. Es continua respectant el límit de triangles: si fulles i flors no hi caben, se'n posen menys de totes dues.

- El missatge de sota el botó Planta es llegeix més bé.
- El panell i els noms de les plantes són en 18 idiomes més. No els ha revisat ningú que els parli de naixement.

Les plantes són esquemàtiques: no pretenen ser fidels a la realitat.

### 24 de desembre · Render Studio 360 Tour 0.6.1

Al mòbil, amb el giroscopi, un interruptor de dues opcions canviava tot sol cada dos segons mentre el miraves. Ara canvia un sol cop, i no hi torna fins que mires a un altre lloc i tornes. S'ha provat en un mòbil simulat. Per corregir una visita ja publicada, torna-la a generar: no es refà cap panoràmica.

### 24 de desembre · Render Studio 360 Tour 0.6.0

Les novetats més visibles són aquestes. La llista sencera, en anglès, és a [GitHub](https://github.com/moominot/ingetrazo-render-studio-tour/releases/tag/v0.6.0).

**Interruptors.** Un botó al model canvia la panoràmica sense moure't de lloc: llums, mobiliari, hora del dia. Un punt en pot tenir uns quants, i un pot dependre d'un altre.

![Un interruptor obert a la visita](img/tour-interruptors.webp "L'interruptor de l'hora del dia, obert, i el del mobiliari.")

- **Etiquetes:** poden dur botons a altres punts, s'obren només amb un clic i ja no es tapen entre elles.
- **Giroscopi:** amb el mòbil en horitzontal, les etiquetes i les fletxes queden dretes. El que mantens al centre s'obre sol, i pots continuar tocant la pantalla.
- **Moviment més suau** amb el giroscopi i amb Cardboard.
- **Vídeos a pantalla completa**, també amb Cardboard si són MP4. Els de YouTube i Vimeo no s'hi veuen.
- **Llum de cada punt:** cada panoràmica surt amb la llum de la seva escena. Abans podien sortir totes amb la de la primera.

El moviment suau, els vídeos a pantalla completa i les etiquetes noves només s'han provat en un mòbil simulat. Per posar-ho en una visita ja publicada, torna-la a generar.

### 24 de desembre · Render Studio 0.39.0

Les novetats més visibles són aquestes. La llista sencera, en anglès, és a [GitHub](https://github.com/moominot/ingetrazo-render-studio/releases/tag/v0.39.0).

**Models grans i gespa amb EEVEE.** La vista prèvia es mou molt més de pressa sobre la gespa, i ja no falten ombres als models grans si la targeta gràfica té prou memòria.

**Boscos i muntanyes realistes.** Són a **Entorn**, dins l'horitzó. El cel i els núvols de l'aspecte es veuen per damunt, i el sol els il·lumina: canvien amb l'hora, també de nit.

![El Pavelló amb un bosc al fons](img/bosc.webp "El Pavelló de Barcelona amb el bosc realista al fons.")

- **Vidres:** opció de doble cara per als dibuixats amb una sola cara, i **translucidesa** per fer vidre opal.
- **Triar un material** amb un clic a la imatge de la vista prèvia.
- **Fotos de 360° amb el cel retallat:** el forat s'omple amb el cel de l'aspecte.
- **Contorns dels models grans:** la finestra ja no queda aturada uns minuts a cada render.
- **Gespa:** el terra de sota ja no fa punts brillants.
- **Mida de la imatge d'un material:** el canvi arriba a totes les cares que el porten, també a les mogudes, girades o importades. Les que tens escalades a mà no canvien.
- **Lliscadors de Materials i Llums:** el canvi s'aplica en deixar-los anar, i ja no s'encallen.

### 23 de desembre · Render Studio 360 Tour 0.5.2

Les panoràmiques ara fan servir els materials que has ajustat a Render Studio: vidres de doble cara, relleus, mapes. Fins ara el Tour no els llegia, i als vidres dibuixats amb una sola cara s'hi podia veure un cercle. Per corregir una visita ja publicada, torna-la a generar.

### 23 de desembre · Render Studio 360 Tour 0.5.1

En acabar de generar la visita, el tauler torna a dir «Fet» encara que hi hagi avisos sobre els enllaços. Aquests avisos ara surten traduïts i amb el nom dels punts. No cal tornar a generar les visites.

### 22 de desembre · Render Studio 0.38.0

Les novetats més visibles són aquestes. La llista sencera, en anglès, és a [GitHub](https://github.com/moominot/ingetrazo-render-studio/releases/tag/v0.38.0).

**Exteriors més ben il·luminats amb EEVEE.** El motor ràpid mesura la llum que rebota al voltant del model. El que queda a l'ombra ja no surt il·luminat com si no hi hagués res al davant, i la vista prèvia segueix la càmera amb més fluïdesa.

![Abans i ara amb EEVEE](img/eevee.webp "La mateixa vista amb EEVEE: a l'esquerra, abans; a la dreta, ara.")

**Gent que camina als vídeos.** Les persones de la Biblioteca que caminen avancen en línia recta, cap on miren.

![Quatre persones caminant](img/caminants.mp4 "Quatre de les figures que caminen. Vídeo fet directament amb el Blender.")

**Teixit natural.** Un relleu de trama amb els fils a mida real, per a lli i cotó.

![Vellut i teixit natural](img/teixits.webp "El mateix seient amb el preset de vellut i amb el de teixit natural.")

- **Llums:** cada llum nova és un objecte del dibuix, que pots moure, girar i copiar amb les eines d'IngeTrazo.
- **Fitxers de Blender:** els editors de materials i de llums obren fitxers `.blend`.
- **Materials:** substituir-ne un per un altre, veure on es fa servir i fusionar còpies.
- **Fons preferits:** una estrella desa els fons que vols tenir a tots els dibuixos.
- **Profunditat de camp:** el control diu quin número f li correspon.

### 22 de desembre · Biblioteca de Render Studio 0.10.0

- **Persones i animals:** 74 figures lleugeres, ja amb la postura feta.
- **IKEA i BIMobject** surten dins la pestanya Models, si tens els seus mòduls.
- **Fotos de 360°** en JPG o PNG com a fons, des de les teves carpetes.
- **Què hi ha a cada carpeta:** ho dius en afegir-la, i només surt a les pestanyes que toca.

### 22 de desembre · Mobles d'IKEA 0.5.0 i Objectes BIM 0.3.0

Amb la Biblioteca 0.10.0, tots dos hi surten com a fonts en lloc de tenir pestanya pròpia.

### 22 de desembre · LivePath 0.6.0

Pots escriure la longitud del tram que dibuixes. En pendents, el perfil del mur es manté vertical o perpendicular al traç.

### 20 de desembre · Biblioteca de Render Studio 0.9.0

Pestanya nova de **Llums**, finestra renovada, botó **Fitxer…** amb més formats i materials amb nom.

![La Biblioteca nova](img/biblioteca.webp "La finestra nova de la Biblioteca.")

### 20 de desembre · Mobles d'IKEA 0.4.0 i Objectes BIM 0.2.0

Primera versió dels dos mòduls opcionals i no oficials de la Biblioteca. Només són al catàleg avançat.

### 20 de desembre · Render Studio 0.37.0

Menú del botó dret a la llista de materials: seleccionar tot el que porta un material, pintar, duplicar, desar, eliminar i canviar el nom.

### 18 de desembre · Render Studio 0.36.1

Torna a funcionar tot amb el Blender 4.2 a 4.5, gràcies a les correccions de Marco Sumari.

### 17 de desembre · Render Studio 0.36.0

**Vídeo:** la càmera va d'una escena a l'altra i en surt un MP4. Inclou ones suaus a l'aigua i un càlcul previ del temps.

### 17 de desembre · Render Studio 360 Tour 0.5.0

Menú de Cardboard a l'altura dels ulls, zoom amb la mirada i informació del projecte.
