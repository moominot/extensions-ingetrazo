# Render Studio Library
Models, materials, 360° backgrounds and lights in one place: from the drawing, from your own folders and from free websites. It works without Render Studio too.

![Three pages of the Library](img/biblioteca.webp "Models in the drawing, materials from ambientCG and ready-made lights (interface in Catalan).")

## How it works

1. Open the Library tab and choose **Models**, **Materials**, **Backgrounds** or **Lights**.
2. Under **Where to look**, choose the drawing, your catalog or a website.
3. Pick an item and press **Insert**. A model follows the cursor until you click; a material loads the paint bucket; a background becomes the 360° sky.

The **Lights** page needs Render Studio 0.38.0 or later.

## Your catalog

- **Add a catalog folder…**, in the menu, takes in any folder on your computer. It can be watched in real time, so whatever you download into it shows up at once. You also say whether it holds everything, or only models, materials, backgrounds or lights.
- **360° photos:** JPG or PNG panoramas in a folder marked as **Backgrounds** can be used as the sky.
- **Save** keeps a model, material or light from the drawing in the catalog.
- **File…** inserts a file without adding it to the catalog: IGZ, SKP, glTF, GLB, OBJ, DAE, STL, DXF, DWG or IES. DWG has not been tried yet.
- Right-click and **Categories…** gives any item categories, which you can then filter by.

![The Library inside IngeTrazo](img/biblioteca-programa.webp "Public-domain light profiles, with the dark theme.")

## Free websites

**Poly Haven** (models, materials and backgrounds) and **ambientCG** (materials and backgrounds) are CC0, so you can use them in any project. Materials arrive with all their maps and at real size.

## Heavy models: proxies

**Insert as proxy** puts a light volume in the drawing instead of the model. Render Studio renders the full model in its place. Right-click to show the original or go back to the proxy.

![A table as a proxy and as the full model](img/proxies.webp "Left, the proxies; right, the full model.")

## People and animals

On **Models**, choose **Online: People**. There are 74 light figures (47 people and groups, and 27 animals), already posed and downloaded as you use them. Eight of them walk or run, and Render Studio 0.38.0 moves them along in videos.

![Four people walking](img/caminants.mp4 "Four of the walking figures. Video made directly in Blender.")

![The whole collection](img/persones.webp "The whole collection.")

They are made from the Microsoft Rocketbox avatars (© 2020 Microsoft, MIT licence) and may be used in commercial work. The collection is not an official Microsoft one.

## Optional modules: IKEA and BIMobject

These are two separate, **unofficial** extensions with no connection to either company. They hold no models: each person downloads them under the terms of use of each website. The first time, a notice appears that you have to accept.

<div class="tira dos">

![The IKEA module's notice](img/ikea-avis.webp "The first notice of the IKEA module.")

![The BIMobject module's notice](img/bim-avis.webp "The first notice of the BIMobject module.")

</div>

- **IKEA furniture:** search by name or article number and place the piece at real size, on the layer of its category and with an IFC class. **Fabric or colour** changes the chosen model or the ones already in the drawing. It uses web services that are not public and may stop working. Its interface is in Catalan and Spanish, with English as the fallback.
- **BIM objects:** search BIMobject with your own developer key. Without a key, **Web** opens the search in your browser and **File…** inserts what you download. The search with a real key has not been tried yet.

With Library 0.10.0 or later, both appear on the **Models** page, under **Where to look**. With an earlier one, or without the Library, each has its own tab.
