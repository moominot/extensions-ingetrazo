"""Construeix la web a docs/ (GitHub Pages) i una prèvia d'una sola pàgina a previa/.

    uv run --no-project --with markdown==3.7 python eines/construeix.py

El text és a contingut/<llengua>/*.md i a dades/*.json. Les versions les posa eines/versions.py.
"""
import html, json, pathlib, re, shutil
import markdown

ARREL = pathlib.Path(__file__).resolve().parent.parent
LLENGUES = ("ca", "es", "en")
CATALEG = "https://raw.githubusercontent.com/moominot/ingetrazo-cataleg/main/online/catalog.json"
GH = "https://github.com/moominot/"
ESBORRANY = False      # posa la franja d'esborrany i evita que els cercadors indexin


def dades(nom):
    return json.loads((ARREL / "dades" / nom).read_text(encoding="utf8"))


T, EXT, NOMS, VER, RET, TUT, VIS, ESTILS = (dades(n + ".json") for n in ("textos", "extensions", "noms", "versions", "retirades", "tutorials", "tutorials-visibles", "estils"))
SLUGS = [e["slug"] for e in EXT]
PAGINES = ["index", "estils", "novetats", "avancades"] + SLUGS
REPO_ESTILS = GH + "ingetrazo-render-styles"
esc = html.escape


def adreca(t):
    return (f'<div class="adreca"><code>{CATALEG}</code><button class="boto" type="button" data-copia="{CATALEG}" '
            f'data-fet="{t["copiat"]}">{t["copia"]}</button></div>')


def taula(ll, ids):
    t = T[ll]
    files = ""
    if all(i in RET for i in ids):      # retirades del catàleg: només el ZIP
        caps = f'<th>{t["taula"][0]}</th><th>ZIP</th>'
        files = "".join(f'<tr><td>{NOMS[i][ll]}</td><td><a href="{esc(RET[i]["zip"])}">{RET[i]["versio"]}</a></td></tr>' for i in ids)
        return f'<div class="taula"><table><thead><tr>{caps}</tr></thead><tbody>{files}</tbody></table></div>'
    for i in ids:
        v = VER[i]
        nova = v["oficial"] != v["avancada"]
        files += (f'<tr><td>{NOMS[i][ll]}</td><td>{v["oficial"] or t["encara_no"]}</td><td>'
                  + (f'<a href="{esc(v["zip"])}">{v["avancada"]}</a>' if nova else t["igual"]) + "</td></tr>")
    caps = "".join(f"<th>{c}</th>" for c in t["taula"])
    return f'<div class="taula"><table><thead><tr>{caps}</tr></thead><tbody>{files}</tbody></table></div>'


def tutorials(ll, slug):
    """Els videotutorials de la fitxa que ja pot veure tothom (eines/tutorials.py). Si no n'hi ha cap, res."""
    t = T[ll]
    files = "".join(f'<li><a href="https://www.youtube.com/watch?v={VIS[x["tut"]]["id"]}"><img src="img/tut-{x["tut"]}.webp" alt="" width="640" height="360" loading="lazy">'
                    f'<b>{x["titol"][ll]}</b></a><span>{VIS[x["tut"]]["durada"]}</span></li>' for x in TUT.get(slug, []) if x["tut"] in VIS)
    return files and f'<section class="tutorials"><h2 id="{slug}-s0">{t["tut_titol"]}</h2><p>{t["tut_text"]}</p><ul>{files}</ul></section>'


def galeria(ll):
    """Els estils compartits (eines/estils.py). Els que es publiquin després els afegeix web.js, amb el catàleg de data-estils."""
    t = T[ll]
    base = REPO_ESTILS.replace("github.com", "raw.githubusercontent.com") + "/main/"
    out = ""
    for grup, titol in t["estils_grups"].items():
        files = ""
        for e in (e for e in ESTILS if e["category"] == grup):
            autor = f'<a href="{esc(e["author_url"])}">{esc(e["author"])}</a>' if e["author_url"].startswith("https://") else esc(e["author"])
            files += (f'<li data-id="{e["id"]}"><img src="img/compartit-{e["id"]}.webp" alt="" loading="lazy"><h3>{esc(e["names"].get(ll) or e["name"])}</h3>'
                      f'<p>{esc(e["descriptions"].get(ll) or e["description"])}</p><p class="autor">{t["estil_de"]} {autor}</p>'
                      f'<a class="boto" href="{REPO_ESTILS}/raw/main/{esc(e["file"])}">{t["baixa"]}</a></li>')
        out += (f'<h2>{titol}</h2><ul class="estils" data-estils="{base}" data-grup="{grup}" '
                f'data-de="{t["estil_de"]}" data-baixa="{t["baixa"]}">{files}</ul>')
    return out


def figura(m):
    a = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
    src = a["src"]
    if src.endswith(".mp4"):
        dins = (f'<video src="{src}" poster="{src[:-4]}.webp" aria-label="{a["alt"]}" autoplay muted loop playsinline '
                'controls preload="metadata"></video>')
    else:
        dins = f'<img src="{src}" alt="{a["alt"]}" loading="lazy">'
    return f'<figure>{dins}<figcaption>{a.get("title", "")}</figcaption></figure>'


def cos(ll, slug):
    """(títol, entrada, HTML, [(id, títol de secció)]) d'una pàgina de contingut."""
    text = (ARREL / "contingut" / ll / f"{slug}.md").read_text(encoding="utf8")
    cap, entrada, resta = text.split("\n", 2)
    resta = resta.replace('<div class="tira', '<div markdown="1" class="tira')
    h = markdown.markdown(resta, extensions=["tables", "md_in_html"])
    h = re.sub(r"<p>\s*<img ([^>]*?)/?>\s*</p>", figura, h)
    h = h.replace("{nou}", f'<span class="nou">{T[ll]["nou"]}</span>')
    h = h.replace("<p>{versions}</p>", taula(ll, [i for e in EXT for i in e["ids"] if i not in RET]))
    h = h.replace("<p>{estils}</p>", galeria(ll))
    h = h.replace("<p>{cataleg}</p>", adreca(T[ll]))
    h = re.sub(r"(?<!taula\">)<table>\n(.*?)</table>", r'<div class="taula"><table>\1</table></div>', h, flags=re.S)
    # Una llista tallada per l'adreça continua numerant on era.
    h = re.sub(r'(<div class="adreca">.*?</div>\s*)<ol>', r'\1<ol start="4">', h, flags=re.S)
    seccions = []

    def titol(m):
        seccions.append((f"s{len(seccions) + 1}", m.group(1)))
        return f'<h2 id="{slug}-s{len(seccions)}">{m.group(1)}</h2>'
    h = re.sub(r"<h2>(.*?)</h2>", titol, h)
    assert "{" not in re.sub(r"<code>.*?</code>", "", h), (ll, slug)
    return cap[2:], entrada, h, seccions


def principal(ll, slug, url):
    t = T[ll]
    if slug == "index":
        llums = "".join(f'<img src="img/llum-{k}.webp" data-nom="{k}" alt="{esc(v)}"{" class=on" if k == "sol" else " loading=lazy"}>'
                        for k, v in t["llum"].items())
        botons = "".join(f'<button type="button" data-llum="{k}" aria-pressed="{str(k == "sol").lower()}">{v}</button>'
                         for k, v in t["llum"].items())
        ext = "".join(f'<li id="x-{e["slug"]}"><a href="{url(ll, e["slug"])}"><img src="img/{e["img"]}.webp" alt="" loading="lazy">'
                      f'<h3>{cos(ll, e["slug"])[0]}</h3><p>{e["frase"][ll]}</p></a></li>' for e in EXT)
        return f'''<section class="hero"><div class="escena">{llums}<img class="dibuix" src="img/hero-dibuix.webp" alt=""><i class="linia"></i><input type="range" min="0" max="100" value="42" aria-label="{t["compara"]}"></div><div class="sota">
<div class="llosa"><h1>{t["h1"]}</h1><p>{t["entrada"]}</p><a class="boto" href="{url(ll, "index", "extensions")}">{t["boto1"]}</a><a class="segon" href="{url(ll, "avancades")}">{t["boto2"]}</a></div>
<div class="llums"><div role="group" aria-label="{t["llums"]}">{botons}</div><p>{t["peu_hero"]}</p></div></div></section>
<section class="banda marge" id="{url(ll, "index", "extensions").split("#")[-1]}"><div class="dins"><h2>{t["ext_titol"]}</h2><ul class="llista">{ext}</ul></div></section>
<section class="banda marge nova"><div class="dins"><video src="img/caminants.mp4" poster="img/caminants.webp" autoplay muted loop playsinline controls aria-label="{esc(t["nov_titol"])}"></video>
<div><h2>{t["nov_titol"]}</h2><p>{t["nov_text"]}</p><a href="{url(ll, "novetats")}">{t["nov_link"]}</a></div></div></section>
<section class="banda marge abans"><div class="dins"><h2>{t["av_titol"]}</h2><p>{t["av_text"]}</p>{adreca(t)}<a class="mes" href="{url(ll, "avancades")}">{t["av_link"]}</a></div></section>
<section class="banda marge gracies" id="ingetrazo"><div class="dins"><h2>{t["gr_titol"]}</h2><p>{t["gr_text"]}</p><a class="boto" href="{t["gr_url"]}">{t["gr_link"]}</a><a class="mes" href="https://github.com/ingelibre/ingetrazo">{t["gr_codi"]}</a></div></section>'''
    nom, entrada, h, seccions = cos(ll, slug)
    e = next((e for e in EXT if e["slug"] == slug), None)
    if e:
        if videos := tutorials(ll, slug):
            h += videos
            seccions.insert(0, ("s0", t["tut_titol"]))
        h += (f'<section class="fitxa"><h2>{t["retirada" if e["ids"][0] in RET else "installa"]}</h2>{taula(ll, e["ids"])}<p><a href="{url(ll, "avancades", "avancades-s2") if e["ids"][0] in RET else url(ll, "avancades")}">{t["av_link"]}</a> · '
              f'<a href="{GH}{e["repo"]}">{t["codi"]}</a></p></section>')
    idx = "".join(f'<li><a href="{url(ll, slug, slug + "-" + i)}">{s}</a></li>' for i, s in seccions)
    altres = "".join(f'<li><a href="{url(ll, s)}">{cos(ll, s)[0]}</a></li>' for s in SLUGS if s != slug) if e else ""
    altres = f'<div class="altres"><h2>{t["altres"]}</h2><ul>{altres}</ul></div>' if altres else ""
    return (f'<div class="marge"><article class="doc dins"><header><h1>{nom}</h1><p>{entrada}</p></header><div class="cos">{h}</div>'
            f'<aside class="lateral"><h2>{t["index"]}</h2><ul>{idx}</ul>{altres}</aside></article></div>')


def embolcall(ll, slug, url):
    """Capçalera, contingut i peu d'una pàgina."""
    t = T[ll]
    actual = lambda s: ' aria-current="page"' if s == slug else ""
    menu = (f'<a href="{url(ll, "index", "extensions")}">{t["menu"]["extensions"]}</a>'
            + "".join(f'<a href="{url(ll, s)}"{actual(s)}>{t["menu"][s]}</a>' for s in ("estils", "novetats", "avancades")))
    lls = "".join(f'<a href="{url(l, slug)}" lang="{l}" hreflang="{l}"{" aria-current=page" if l == ll else ""}>{T[l]["nom_llengua"]}</a>'
                  for l in LLENGUES)
    franja = f'<div class="esborrany">{t["esborrany"]}</div>' if ESBORRANY else ""
    return f'''{franja}<header class="capcalera marge{" gran" if slug == "index" else ""}"><div class="dins cap"><a class="marca" href="{url(ll, "index")}"><img src="img/logo.svg" alt="" width="690" height="790"><span><b>Recursos CAD</b><small>{t["lema"] if slug == "index" else t["web"]}</small></span></a><nav>{menu}</nav><div class="llengues" role="group" aria-label="{t["llengua"]}">{lls}</div></div></header>
<main>{principal(ll, slug, url)}</main>
<footer class="peu marge"><div class="dins"><p>{t["peu_gracies"]}</p><p>{t["peu"]}</p><p>{t["llicencia"]} <a href="{GH}ingetrazo-cataleg">GitHub</a></p></div></footer>'''


FONT = ('<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;600;700&display=swap"><link rel="stylesheet" '
        'href="https://fonts.googleapis.com/css2?family=Inter:wght@700&text=Recursos%20CAD&display=swap">')


def cap(titol, desc, base, extra=""):
    robots = '<meta name="robots" content="noindex">' if ESBORRANY else ""
    return (f'<meta charset="utf-8"><title>{esc(titol)}</title>{extra}<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<meta name="description" content="{esc(desc)}">{robots}<link rel="icon" href="{base}img/icona.svg" type="image/svg+xml">{FONT}<link rel="stylesheet" href="{base}estil.css">')


def web():
    """docs/: una pàgina per llengua i tema, amb adreces relatives."""
    d = ARREL / "docs"
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(ARREL / "estatic", d)
    (d / ".nojekyll").touch()

    def url(ll, slug, ancora=""):
        return f'../{ll}/{slug}.html' + (f"#{ancora}" if ancora else "")
    for ll in LLENGUES:
        (d / ll).mkdir()
        for s in PAGINES:
            titol = f'{T[ll]["web"]} · Recursos CAD' if s == "index" else f'{cos(ll, s)[0]} · {T[ll]["web"]}'
            desc = T[ll]["desc"] if s == "index" else cos(ll, s)[1]
            alt = "".join(f'<link rel="alternate" hreflang="{l}" href="../{l}/{s}.html">' for l in LLENGUES)
            p = embolcall(ll, s, url).replace('="img/', '="../img/')
            (d / ll / f"{s}.html").write_text(
                f'<!DOCTYPE html>\n<html lang="{ll}"><head>{cap(titol, desc, "../", alt)}</head><body>'
                f'<a class="salta" href="#main">{T[ll]["salta"]}</a>{p.replace("<main>", chr(60) + "main id=main>")}'
                '<script src="../web.js"></script></body></html>\n', encoding="utf8")
    enllacos = " · ".join(f'<a href="{l}/index.html">{T[l]["nom_llengua"]}</a>' for l in LLENGUES)
    (d / "index.html").write_text(
        f'<!DOCTYPE html>\n<html lang="ca"><head>{cap(T["ca"]["web"], T["ca"]["desc"], "")}'
        '<script>const l=(navigator.languages||[navigator.language]).map(x=>x.slice(0,2)).find(x=>["ca","es","en"].includes(x))||"en";'
        'location.replace(l+"/index.html")</script></head>'
        f'<body><main class="marge banda">{enllacos}</main></body></html>\n', encoding="utf8")


def previa():
    """previa/: tota la web en un sol HTML (canvia de pàgina amb #ca-slug), per ensenyar-la sense publicar-la."""
    d = ARREL / "previa"
    shutil.rmtree(d, ignore_errors=True)
    shutil.copytree(ARREL / "estatic", d)
    url = lambda ll, slug, ancora="": f"#{ll}-{slug}" + (f"-{ancora}" if ancora and slug == "index" else f"-{ancora.split('-')[-1]}" if ancora else "")
    parts = []
    for ll in LLENGUES:
        for s in PAGINES:
            p = embolcall(ll, s, url)
            p = re.sub(rf'id="{s}-(s\d+)"', rf'id="{ll}-{s}-\1"', p)
            p = re.sub(r' id="x-', f' class="x" data-id="', p)
            parts.append(f'<div class="pagina" id="{ll}-{s}" lang="{ll}" hidden>{p}</div>')
    cerca = ('<meta name="claude:search" content="Draft website in Catalan, Spanish and English that presents a family of extensions for the '
             'IngeTrazo 3D modeller: a picture of each, manuals, news and how to install early versions. Product site and documentation.">')
    mostra = '''<script>{
const mostra=()=>{const h=location.hash.slice(1)||'ca-index';const p=[...document.querySelectorAll('.pagina')];
const a=p.filter(x=>h===x.id||h.startsWith(x.id+'-')).sort((x,y)=>y.id.length-x.id.length)[0]||p[0];
p.forEach(x=>{x.hidden=x!==a;x.querySelectorAll('video').forEach(v=>x===a&&v.autoplay?v.play().catch(()=>{}):v.pause())});
document.documentElement.lang=a.lang;const d=document.getElementById(h);if(d&&d!==a)d.scrollIntoView();else scrollTo(0,0)};
addEventListener('hashchange',mostra);mostra()}</script>'''
    (d / "index.html").write_text(
        f'<!DOCTYPE html>\n<html lang="ca"><head>{cap("Extensions per a IngeTrazo", T["ca"]["desc"], "", cerca)}</head><body>'
        + "\n".join(parts) + '<script src="web.js"></script>' + mostra + "</body></html>\n", encoding="utf8")


web()
previa()
print("Fet:", len(LLENGUES) * len(PAGINES), "pàgines a docs/ i la prèvia a previa/")
