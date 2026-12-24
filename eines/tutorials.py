"""Mira quins videotutorials ja pot veure tothom i els deixa a punt per a la web.

    uv run --no-project --with pillow python eines/tutorials.py [carpeta dels vídeos]

dades/tutorials.json diu quins vídeos van a cada fitxa. Els enllaços surten de <tutorial>/pujat.json, a la carpeta
dels vídeos. Un vídeo privat no hi entra: YouTube només en dona la fitxa pública si és públic o no llistat.
Escriu dades/tutorials-visibles.json i estatic/img/tut-*.webp. Després cal eines/construeix.py.
"""
import json, pathlib, re, sys, urllib.error, urllib.parse, urllib.request
from PIL import Image

ARREL = pathlib.Path(__file__).resolve().parent.parent
VIDEOS = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ARREL.parent / "video-tutorials"


def llegeix(f):
    return json.loads(f.read_text(encoding="utf8")) if f.exists() else {}


def visible(ident):
    u = "https://www.youtube.com/oembed?" + urllib.parse.urlencode({"format": "json", "url": f"https://www.youtube.com/watch?v={ident}"})
    try:
        with urllib.request.urlopen(u, timeout=30):
            return True
    except urllib.error.HTTPError as e:
        if e.code in (400, 401, 403, 404):
            return False
        raise       # un error de YouTube no ha de treure vídeos de la web


visibles = {}
for t in (t for llista in llegeix(ARREL / "dades/tutorials.json").values() for t in llista):
    tut = t["tut"]
    ident = llegeix(VIDEOS / tut / "pujat.json").get("ca", {}).get("id")
    if not ident or not visible(ident):
        print(f"{tut}: {'privat' if ident else 'encara no pujat'}, fora de la web")
        continue
    d = llegeix(VIDEOS / tut / "youtube.ca.json")
    h, m, s = map(int, re.findall(r"--> (\d+):(\d+):(\d+)", (VIDEOS / d["subtitols"]).read_text(encoding="utf8"))[-1])
    visibles[tut] = {"id": ident, "durada": f"{h * 60 + m}:{s:02}"}
    Image.open(VIDEOS / d["miniatura"]).convert("RGB").resize((640, 360), Image.LANCZOS).save(ARREL / f"estatic/img/tut-{tut}.webp", quality=82)
    print(f"{tut}: a la web")
(ARREL / "dades/tutorials-visibles.json").write_text(json.dumps(visibles, indent=1) + "\n", encoding="utf8")
