"""Porta els estils compartits de Render Studio a dades/estils.json i les seves imatges a estatic/img/.

    uv run --no-project python eines/estils.py [carpeta del repositori d'estils]

Sense carpeta, els baixa de github.com/moominot/ingetrazo-render-styles. Els que s'hi publiquin després
de construir la web també surten a la galeria: els hi afegeix web.js.
"""
import json, pathlib, re, sys, urllib.request

ARREL = pathlib.Path(__file__).resolve().parent.parent
FONT = "https://raw.githubusercontent.com/moominot/ingetrazo-render-styles/main/"


def llegeix(cami):
    if len(sys.argv) > 1:
        return (pathlib.Path(sys.argv[1]) / cami).read_bytes()
    with urllib.request.urlopen(FONT + cami, timeout=60) as r:
        return r.read()


estils = json.loads(llegeix("catalog.json"))["styles"]
img = ARREL / "estatic" / "img"
for vella in img.glob("compartit-*.webp"):
    vella.unlink()
for e in estils:
    assert re.fullmatch(r"[a-z0-9-]+", e["id"]), e["id"]
    (img / f"compartit-{e['id']}.webp").write_bytes(llegeix(e["image"]))
(ARREL / "dades" / "estils.json").write_text(json.dumps(estils, ensure_ascii=False, indent=1) + "\n", encoding="utf8")
print("Fet:", len(estils), "estils")
