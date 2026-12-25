# Extensions per a IngeTrazo: la web

Manuals, novetats i versions avançades de les extensions, en català, castellà i anglès:
**https://moominot.github.io/extensions-ingetrazo/**

- `contingut/<llengua>/*.md`: els textos. La primera línia és el títol i la segona, l'entrada.
- `dades/`: els textos de la portada, les targetes i les versions.
- `estatic/`: l'estil, el codi i les imatges.
- `docs/`: la web construïda, que és el que publica GitHub Pages. No s'edita a mà.

Per actualitzar-la:

```
uv run --no-project python eines/versions.py
uv run --no-project --with markdown==3.7 python eines/construeix.py
```

Per posar al dia la galeria d'estils, abans de construir-la (surten del [repositori d'estils](https://github.com/moominot/ingetrazo-render-styles)):

```
uv run --no-project python eines/estils.py
```

Per afegir a les fitxes els videotutorials que ja siguin públics, abans de construir-la:

```
uv run --no-project --with pillow python eines/tutorials.py
```

Les versions surten del [catàleg oficial](https://github.com/ingelibre/ingetrazo-extensions) i del [catàleg propi](https://github.com/moominot/ingetrazo-cataleg).

La web és independent. IngeTrazo és un projecte d'[ingelibre](https://github.com/ingelibre/ingetrazo). Les figures de persones vénen de Microsoft Rocketbox (© 2020 Microsoft, llicència MIT).
