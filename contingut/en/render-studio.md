# Render Studio
Photographic renders from IngeTrazo: pick a light and a style, move around a live preview and press Render. Then retouch the picture without rendering again.

![The Render Studio panel in IngeTrazo](img/render-studio.webp "The panel with its eight presets (interface in Catalan). Model: the Barcelona Pavilion.")

## What you need

- **IngeTrazo 0.6.5 or later** already includes Render Studio. To get a newer version, install it from the extension manager.
- **Blender 4.2 or later.** If IngeTrazo cannot find it, the panel says so at the top and helps you choose or download it.

## Your first picture

1. Open the panel from the **Extensions** menu.
2. On the **Main** page, pick a light: Sunny, Cloudy, Golden hour, Night or Interior. You can also start from a preset.
3. Press **Preview** and move the camera as in the 3D view.
4. When you like it, press **Render**.

![The preview window](img/vista-previa.webp "The preview keeps Blender open and follows what you do in the drawing.")

Two switches decide what the preview follows: **Follow the camera** and **Follow changes**. With them off, **Update** brings the changes in once.

## The panel

- **Main:** presets, light, camera and quality.
- **Style:** surface, outlines and finish. They combine: white model with outlines, sketch on paper, watercolour, X-ray.
- **Environment:** sun and sky, shadows, background, ground, horizon and fog. The horizon can be a realistic forest or mountains since 0.39.0.
- **Section:** the drawing's section planes, with the cap and outline of the cut.
- **Output:** projection, size, format, post-processing layers and what to render.

**Expert mode** adds a page with every setting and a search box. The eye beside each setting decides whether it also shows on its own page.

<div class="tira">

![White model](img/estil-maqueta.webp "White model")

![Sketch](img/estil-esbos.webp "Sketch")

![Light analysis](img/estil-analisi.webp "Light analysis, in lux")

</div>

## Materials and lights

**Materials** opens the model's materials with their render settings: type, colour, relief, reflection and transparency. If you download a texture set (from Poly Haven or ambientCG, for example), Render Studio finds its maps and uses them by itself.

**Lights** has four kinds: point, spot, area and sun. Some come ready-made, from a candle to a street lamp. Place them with a click in the 3D view. Since 0.38.0 they are objects in the drawing, so you can move, turn and copy them.

![The material editor](img/editor-materials.webp "The material editor with the fabric weave.")

## Retouching a finished picture

When the render ends, the same window changes exposure, contrast, saturation, warmth and outlines at once. If you tick the **post-processing layers** on the **Output** page, you get three more cards:

- **Distance:** fog, blur and a new sky.
- **Material:** click a material in the picture and change its colour.
- **Light:** turn the direct light, the bounced light and the reflections up or down.

It can also save a 16-bit PSD with the layers. This has been tried with GIMP 3.2, but not with Krita or Photoshop.

![Retouching a finished picture](img/retoc.webp "Outlines stay vector lines until you save the picture.")

## Scenes, panoramas and video

On the **Output** page, **What to render** offers the current view, the ticked scenes or an MP4 **video** in which the camera glides from scene to scene. It estimates the time first, and a cancelled video carries on where it was. Panoramas can be flat or 360°.
