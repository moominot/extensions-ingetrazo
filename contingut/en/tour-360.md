# Render Studio 360 Tour
Mark viewpoints on the model and get a 360° virtual tour in a single HTML file, which opens in any browser, phones included.

![Zones, points and labels in the panel](img/tour.webp "The tour's zones and points on the Pavilion model (interface in Catalan).")

**[Open the sample tour of the Pavilion](https://moominot.github.io/ingetrazo-render-studio-tour/docs/exemples/pavello-mies/pavello-mies.html)**, made with this extension: eight points, two maps and a video walk-through.

![The sample tour, open in the browser](img/visita-mostra.webp "The sample tour, at the arrival point.")

The sample has switches (time of day, light wall and furniture) and buttons inside labels, both available since 0.6.0.

## What you need

Render Studio and Blender 4.2 or later.

## Your first tour

1. **Create a zone** and, with it chosen, press **Add point** and click on the floor. Each point is a scene, with the eye at 1.6 m.
2. **Light it.** With a point selected, **Preview** opens Render Studio's window from that spot. Each point can have a different sky.
3. **Make the map.** Each zone's map button makes an isometric one, cut at eye level, or uses a scene of yours.
4. **Add labels** with text, pictures and linked videos.
5. Choose the title, theme and resolution (1024 to try it out, 2048 or 4096) and press **Generate**.

Links between points are worked out from what can be seen from each spot. When you generate the tour again, only the points that changed are rendered.

## Switches and labels

![A switch open in the tour](img/tour-interruptors.webp "The time of day switch, open, and the furniture one.")

**Switches.** They change the panorama without moving you: lights on or off, other furniture, another hour.

1. Select a point, press **Add action** and click where its button goes.
2. Fill in the options. The first is what is already shown; each of the others has a scene of its own.
3. Select each option in the tree, adjust the model or the light and press the update button.

**Buttons to other points.** A label can hold buttons that lead to other points. With several, it works as a lift.

## On a phone and with a headset

The tour has gyroscope, Cardboard and in-browser virtual reality modes. All three only work when the file is served over https, for example from GitHub Pages. In Cardboard mode everything is done by looking: points, labels and the menu. The gyroscope and Cardboard mode have been tested with a Xiaomi 17T.

### VR headset testers wanted

The virtual reality mode for headsets such as Meta Quest **has not been tested on a real device yet**. If you have one, open the [sample tour](https://moominot.github.io/ingetrazo-render-studio-tour/docs/exemples/pavello-mies/pavello-mies.html) in the headset's browser and [tell us how it went on GitHub](https://github.com/moominot/ingetrazo-render-studio-tour/issues): which model you have, whether you can enter and whether you can move from one point to another. Cardboard mode, with a phone inside a cardboard viewer, is a separate one.
