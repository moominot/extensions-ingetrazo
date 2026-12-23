# Dynamic components and .skp files
IngeTrazo does this by itself since version 0.6.6. We have therefore withdrawn these two extensions from both catalogs, the official one and ours, and keep the ZIPs for anyone working with an earlier version.

![Options of a dynamic window](img/components.webp "A window with its options: leaves, type, sizes, materials. Captured with the extension, in Catalan.")

## When you need them

- **With IngeTrazo 0.6.6 or later**, do not install them: the program opens, changes, creates and exports dynamic components.
- **With an earlier version**, they are still useful. Download the ZIP at the end of the page and install it by hand. The table shows what each version lacks.
- **If you already have them**, they keep working. Once you move to 0.6.6, you can uninstall them from the manager.

The manager no longer offers them: you can only install them by hand, from the ZIP. There will be no new versions.

| What it does | Extension | In the program since |
|---|---|---|
| Changing options, attributes and formulas | Dynamic components | 0.6.4 |
| Cut plane of windows and doors | Dynamic components | 0.6.5 |
| Scaling that redraws the component | Dynamic components | 0.6.6 |
| Opening a .skp keeping its parts and data | Parametric components | 0.6.5 |
| Enscape lights and objects | Parametric components | 0.6.5 |
| Exporting a .skp with its dynamic components | Parametric components | 0.6.6 |

The program's formula engine and panels grew out of these extensions. The data is stored the same way, and the program reads the models you made with them.

## How to do it in the program

1. **Open a .skp:** import it like any other file. Dynamic components arrive with their options and formulas.
2. **Change a component:** select it and go to **Component options**, in the **Properties** panel.
3. **Make a new one:** in the same place, press **Attributes…**
4. **Go back to SketchUp:** export it with **SKP 2017 (.skp)…**

The program also does things the extensions do not: click actions (`onClick`) with animation, and windows and doors in a .skp that open their hole on import.

## What only the extensions have

The help behind the **?** button, which explains every attribute and function with an example, and access from their own toolbar and the right-click menu.

## If you have an earlier version

- **Opening and exporting:** in the **Extensions** menu, choose **Import .skp keeping components…** or **Export .skp with dynamic components…** The file is in the 2017 format.
- **Changing a component:** select it, open **Component Options**, change the values and apply them.
- **Making a new one:** select a group, open **Component Attributes** and add a value or a formula starting with `=`.
- **Windows that cut the wall:** **Cut plane…** says which side sits flush with the wall.

## What they do not do

Neither the extensions nor the program have some geometry functions, such as `FACEAREA`. On four real components compared with SketchUp 2026, the extension left every visible part in the same place, and so did 23 of the 24 changes tried.
