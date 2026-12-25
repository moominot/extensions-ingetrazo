# News
What changed in each extension, newest first.

## December 2026

### 26 December · Styles for Render Studio

**Forty-nine styles to download.** Bauhaus, blueprint, manga, pop art, autochrome or low key: one click changes the render's colours, outlines, shadows and background. They are on the [Styles](estils.html) page, free and with no need to credit anyone, and they work with Render Studio 0.39.0.

- **Share yours:** the same page says how to send them.
- The example pictures were made with Cycles. They have not been tried with EEVEE and may look different there.

### 25 December · Plant Studio 0.3.1

**Climbers on large walls.** Ivy no longer leaves one side of the wall bare, and bougainvillea keeps its leaves. The triangle limit is still respected: when leaves and flowers do not fit, there are fewer of both.

- The message under the Plant button is easier to read.
- The panel and the plant names are in 18 more languages. They have not been checked by native speakers.

The plants are schematic: they do not aim to be true to life.

### 24 December · Render Studio 360 Tour 0.6.1

On a phone with the gyroscope, a switch with two options changed back and forth by itself every couple of seconds while you looked at it. Now it changes once, and again only after you look away and back. Tested on a simulated phone. To correct a tour you have already published, generate it again: no panorama is rendered again.

### 24 December · Render Studio 360 Tour 0.6.0

These are the changes you will notice most. The full list is on [GitHub](https://github.com/moominot/ingetrazo-render-studio-tour/releases/tag/v0.6.0).

**Switches.** A button on the model changes the panorama without moving you: lights, furniture, time of day. A point can have several, and one can depend on another.

![A switch open in the tour](img/tour-interruptors.webp "The time of day switch, open, and the furniture one.")

- **Labels:** they can hold buttons to other points, open only with a click and no longer cover each other.
- **Gyroscope:** with the phone held sideways, labels and arrows stay upright. What you keep in the centre opens by itself, and touch still works.
- **Smoother movement** with the gyroscope and in Cardboard.
- **Full-screen videos**, in Cardboard too when they are MP4 files. YouTube and Vimeo do not play there.
- **Each point's light:** every panorama has the light of its own scene. Before, they could all come out with the first one's.

The smoother movement, full-screen videos and new labels have only been tested on a simulated phone. To have all this in a tour you have already published, generate it again.

### 24 December · Render Studio 0.39.0

These are the changes you will notice most. The full list is on [GitHub](https://github.com/moominot/ingetrazo-render-studio/releases/tag/v0.39.0).

**Big models and lawns with EEVEE.** The live preview moves much faster over grass, and big models no longer lose shadows when the graphics card has enough memory.

**Realistic forest and mountains.** They are in **Environment**, under the horizon. The look's sky and clouds show above them and its sun lights them, so they change with the hour, at night too.

![The Pavilion with a forest behind it](img/bosc.webp "The Barcelona Pavilion with the realistic forest behind it.")

- **Glass:** a double-sided option for panes drawn as a single face, and **translucency** for opal glass.
- **Pick a material** with a click on the preview's picture.
- **360° photos with the sky cut out:** the gap is filled with the look's sky.
- **Outlines of big models:** the window no longer stops for minutes on each render.
- **Lawns:** the ground under the grass no longer glitters.
- **Size of a material's picture:** a change reaches every face that wears it, moved, turned and imported ones included. Those you scaled by hand keep theirs.
- **Sliders in Materials and Lights:** the change is applied when you let go, and they no longer stick.

### 23 December · Render Studio 360 Tour 0.5.2

Panoramas now use the materials you have set in Render Studio: double-sided glass, relief, maps. Until now the Tour did not read them, and glass drawn as a single face could show a circle. To correct a tour you have already published, generate it again.

### 23 December · Render Studio 360 Tour 0.5.1

When a tour has been generated, the panel says «Done» again even if there are warnings about the links. Those warnings are now translated and name the points. There is no need to generate your tours again.

### 22 December · Render Studio 0.38.0

These are the changes you will notice most. The full list is on [GitHub](https://github.com/moominot/ingetrazo-render-studio/releases/tag/v0.38.0).

**Better-lit exteriors with EEVEE.** The fast engine measures the light that bounces around the model. Shaded areas are no longer lit as if nothing stood in the way, and the preview follows the camera more smoothly.

![Before and now with EEVEE](img/eevee.webp "The same view with EEVEE: before on the left, now on the right.")

**People walking in videos.** The Library's walking people move straight ahead, the way they face.

![Four people walking](img/caminants.mp4 "Four of the walking figures. Video made directly in Blender.")

**Natural fabric.** A weave relief with threads at real size, for linen and cotton.

![Velvet and natural fabric](img/teixits.webp "The same seat with the velvet preset and with the natural fabric one (labels in Catalan).")

- **Lights:** each new light is an object in the drawing, which you can move, turn and copy with IngeTrazo's own tools.
- **Blender files:** the material and light editors open `.blend` files.
- **Materials:** replace one with another, see where one is used and merge copies.
- **Favourite backgrounds:** a star keeps the backgrounds you want in every drawing.
- **Depth of field:** the control tells you which f-number it matches.

### 22 December · Render Studio Library 0.10.0

- **People and animals:** 74 light figures, already posed.
- **IKEA and BIMobject** appear on the Models page if you have their modules.
- **360° photos** in JPG or PNG as backgrounds, from your own folders.
- **What is in each folder:** you say so when you add it, and it only shows on the pages it belongs to.

### 22 December · IKEA furniture 0.5.0 and BIM objects 0.3.0

With Library 0.10.0, both appear in it as sources instead of having a tab of their own.

### 22 December · LivePath 0.6.0

You can type the length of the segment you are drawing. On slopes, a wall's profile stays vertical or square to the path.

### 20 December · Render Studio Library 0.9.0

A new **Lights** page, a redesigned window, a **File…** button that takes more formats, and named materials.

![The new Library](img/biblioteca.webp "The Library's new window (interface in Catalan).")

### 20 December · IKEA furniture 0.4.0 and BIM objects 0.2.0

First version of the Library's two optional, unofficial modules. They are only in the early catalog.

### 20 December · Render Studio 0.37.0

A right-click menu in the material list: select everything that wears a material, paint, duplicate, save, delete and rename.

### 18 December · Render Studio 0.36.1

Everything works again with Blender 4.2 to 4.5, thanks to fixes by Marco Sumari.

### 17 December · Render Studio 0.36.0

**Video:** the camera glides from scene to scene and you get an MP4. It includes gentle ripples on water and a time estimate up front.

### 17 December · Render Studio 360 Tour 0.5.0

Cardboard menu at eye level, zoom by gaze and project information.
