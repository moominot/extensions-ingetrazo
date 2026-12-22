# CTE Stairs and ramps
Raises a stair or a ramp from its drawn plan and says whether it meets the sizes in DB SUA 1 of the Spanish building code (CTE).

![Kinds of stair](img/escales.webp "Straight, L, U, curved and helical, each from its own plan.")

## How it works

1. Put the plan drawing in a **group** and select it.
2. Press **Raise the stair**.
3. Click the arrival point or type the height.
4. Adjust it: a whole number changes the number of risers, and a size such as `2.90` or `3m` changes the height.

It understands closed outlines, with or without tread lines, open lines and circles. At the turns you can choose a landing or balanced winders, and the build can be solid, a slab or side plates.

## Ramps

On the same plans, choose **Ramp**. Let it fill the plan or ask for a slope, for example `8`. Runs that are too long are split with landings.

![Kinds of ramp](img/rampes.webp "The same plans, as ramps.")

## The check

![The DB SUA 1 box](img/db-sua.webp "The verdict for each use. Hover to see the reasons (interface in Catalan).")

The panel says whether the stair or ramp complies for each use. The automatic layout does not aim to comply: it follows the 60 to 65 cm rule (two risers and one tread).

**It does not replace reading the code or a professional's judgement.** Among other things, it does not check handrails, railings, headroom or the width required by occupancy. The official text is at [codigotecnico.org](https://www.codigotecnico.org/).
