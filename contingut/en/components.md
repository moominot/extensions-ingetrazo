# Dynamic components and .skp files
Two extensions to keep using SketchUp's dynamic components in IngeTrazo: open them, change their options, make new ones and export them back.

![Options of a dynamic window](img/components.webp "A window with its options: leaves, type, sizes, materials (in Catalan).")

## The two extensions

- **Parametric components from .skp** opens and saves .skp files keeping the components and each part's data. It also brings in scenes and Enscape lights.
- **Dynamic components: options and formulas** changes options and makes new components. It needs no .skp file.

Each installs separately and works on its own.

## Opening and exporting a .skp

1. In the **Extensions** menu, choose **Import .skp keeping components…**.
2. Work on it as you like.
3. To go back to SketchUp, choose **Export .skp with dynamic components…**. The file is in the 2017 format, which every later version opens.

## Changing a component

1. Select it and open **Component Options**.
2. Change the values and apply them. It is redrawn: copies, hidden parts, sizes, rotations and materials.

You can also use the **Scale** tool: only the handles the component allows are shown, and when you finish it is redrawn instead of stretched.

## Making a new one

1. Select a group and open **Component Attributes**.
2. Add an attribute, and the component becomes dynamic.
3. Type a value or a formula starting with `=`, and decide what its users will see.

The **?** button explains every attribute and function with an example.

## Windows that cut the wall

**Cut plane…** says which side of the component sits flush with the wall, and an arrow shows which way it cuts. The hole follows the window's size.

## What it does not do

There is no OnClick, no animation, and no geometry functions such as `FACEAREA`. On four real components compared with SketchUp 2026, every visible part ended up in the same place, and so did 23 of the 24 changes tried.
