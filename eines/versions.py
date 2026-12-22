"""Llegeix els dos catàlegs i n'escriu les versions a dades/versions.json.
Les extensions retirades són a dades/retirades.json, que s'escriu a mà.

    uv run --no-project python eines/versions.py
"""
import json, pathlib, urllib.request

ARREL = pathlib.Path(__file__).resolve().parent.parent
OFICIAL = "https://raw.githubusercontent.com/ingelibre/ingetrazo-extensions/main/catalog.json"
PROPI = "https://raw.githubusercontent.com/moominot/ingetrazo-cataleg/main/online/catalog.json"


def llegeix(url):
    with urllib.request.urlopen(url, timeout=30) as r:
        d = json.load(r)
    return {e["id"]: e for e in (d if isinstance(d, list) else d["extensions"])}


oficial, propi = llegeix(OFICIAL), llegeix(PROPI)
surt = {i: {"avancada": e["version"], "zip": e["download"], "oficial": oficial.get(i, {}).get("version")}
        for i, e in sorted(propi.items())}
(ARREL / "dades/versions.json").write_text(json.dumps(surt, indent=1) + "\n", encoding="utf8")
for i, v in surt.items():
    print(f"{i:16} oficial {v['oficial'] or '-':8} avançada {v['avancada']}")
