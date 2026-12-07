#!/usr/bin/env python3
"""Génère le site statique de la rubrique « Veille IA » à partir de veille/<date>/*.md.

Usage : python3 scripts/build.py
Sortie : site/veille/ia/ (à publier sur Heimdall avec scripts/publier.sh)
Dépendance : pip install markdown
"""
import hashlib
import html
import re
import shutil
import sys
from datetime import date
from email.utils import format_datetime
from datetime import datetime, timezone
from pathlib import Path

import markdown

RACINE = Path(__file__).resolve().parent.parent
SOURCES = RACINE / "veille"
STATIQUE = RACINE / "static"
SORTIE = RACINE / "site" / "veille" / "ia"
BASE_URL = "https://phracktale.com/veille/ia/"
HOTE = "Thierry Cazalet"

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]
CONFIANCE = {
    "primaire": ("Source primaire", "ok"),
    "secondaire": ("Source secondaire", "mid"),
    "à vérifier": ("À vérifier", "warn"),
}
TYPES = {"théorique": "Théorique", "pratique": "Pratique", "mixte": "Théorique et pratique"}


# ---------- lecture des fichiers Markdown ----------

def separer_entete(texte):
    """Sépare l'en-tête « clé: valeur » (entre deux lignes ---) du corps."""
    if not texte.startswith("---\n"):
        return {}, texte
    entete, _, corps = texte[4:].partition("\n---\n")
    meta = {}
    for ligne in entete.splitlines():
        cle, _, valeur = ligne.partition(":")
        meta[cle.strip()] = valeur.strip()
    return meta, corps.lstrip("\n")


def md(texte):
    return markdown.markdown(texte, extensions=["sane_lists"])


def lire_theme(chemin):
    meta, corps = separer_entete(chemin.read_text(encoding="utf-8"))
    intro, *blocs = re.split(r"^### ", corps, flags=re.M)
    items = []
    for bloc in blocs:
        titre, _, reste = bloc.partition("\n")
        champs, lignes = {}, []
        for ligne in reste.splitlines():
            m = re.match(r"- \*\*(\w+)\*\* : (.*)$", ligne)
            if m:
                champs[m.group(1).lower()] = m.group(2)
            else:
                lignes.append(ligne)
        sources = re.findall(r"\[(.+?)\]\((https?://[^)]+)\)", champs.get("source", ""))
        items.append({
            "titre": titre.strip(),
            "type": champs.get("type", "mixte"),
            "confiance": champs.get("confiance", "secondaire"),
            "sources": sources,
            "resume": md("\n".join(lignes).strip()),
        })
    slug = re.sub(r"^\d+-", "", chemin.stem)
    return {"slug": slug, "titre": meta.get("titre", slug), "intro": md(intro.strip()), "items": items}


def lire_script(chemin):
    """Retourne une liste de ('host'|'guest'|'note', texte)."""
    lignes = []
    for ligne in chemin.read_text(encoding="utf-8").splitlines():
        ligne = ligne.strip()
        if ligne.startswith("HOST:"):
            lignes.append(("host", ligne[5:].strip()))
        elif ligne.startswith("GUEST:"):
            lignes.append(("guest", ligne[6:].strip()))
        elif ligne.startswith("[") and ligne.endswith("]"):
            lignes.append(("note", ligne[1:-1]))
    return lignes


def lire_episode(dossier):
    meta, _ = separer_entete((dossier / "episode.md").read_text(encoding="utf-8"))
    d = date.fromisoformat(meta["date"])
    themes = [lire_theme(f) for f in sorted(dossier.glob("0*-*.md"))]
    script = dossier / "script.md"
    return {
        **meta,
        "numero": int(meta["numero"]),
        "d": d,
        "dossier": dossier,
        "themes": themes,
        "script": lire_script(script) if script.exists() else [],
    }


def date_longue(d):
    return f"{d.day} {MOIS[d.month - 1]} {d.year}"


# ---------- illustrations générées (SVG) ----------

def graine(texte):
    return int(hashlib.sha256(texte.encode()).hexdigest(), 16)


def svg_couverture(ep):
    g = graine(ep["date"])
    barres = []
    for i in range(48):
        h = 40 + (g >> (i % 40) ^ i * 37) % 220
        x = 60 + i * 23
        barres.append(f'<rect x="{x}" y="{330 - h // 2}" width="12" height="{h}" rx="4" fill="url(#v)" opacity="{0.35 + (i % 5) * 0.12:.2f}"/>')
    titre = html.escape(f"Veille IA n° {ep['numero']}")
    sous = html.escape(date_longue(ep["d"]))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 630" role="img" aria-labelledby="t">
<title id="t">Illustration de l'épisode {ep["numero"]} de la veille IA : ondes sonores sur fond sombre</title>
<defs><linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#00ff9c"/><stop offset="1" stop-color="#39c5bb"/></linearGradient>
<pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#1e2a3a" stroke-width="1"/></pattern></defs>
<rect width="1200" height="630" fill="#0a0e14"/><rect width="1200" height="630" fill="url(#g)"/>
{"".join(barres)}
<text x="60" y="110" font-family="JetBrains Mono, monospace" font-size="30" fill="#00ff9c">$ veille --ia</text>
<text x="60" y="530" font-family="Space Grotesk, sans-serif" font-size="84" font-weight="700" fill="#e6edf5">{titre}</text>
<text x="60" y="590" font-family="JetBrains Mono, monospace" font-size="34" fill="#39c5bb">{sous}</text>
</svg>'''


def svg_avatar(nom, role, couleur, robot):
    initiale = html.escape(nom[:1].upper())
    tete = ('<rect x="70" y="60" width="100" height="90" rx="20" fill="#111922" stroke="%s" stroke-width="4"/>'
            '<circle cx="102" cy="100" r="9" fill="%s"/><circle cx="138" cy="100" r="9" fill="%s"/>'
            '<path d="M105 128h30" stroke="%s" stroke-width="5" stroke-linecap="round"/>'
            '<path d="M120 60V40" stroke="%s" stroke-width="4"/><circle cx="120" cy="36" r="6" fill="%s"/>'
            % ((couleur,) * 6)) if robot else (
            '<circle cx="120" cy="100" r="44" fill="#111922" stroke="%s" stroke-width="4"/>'
            '<text x="120" y="118" text-anchor="middle" font-family="Space Grotesk, sans-serif" font-size="52" font-weight="700" fill="%s">%s</text>'
            % (couleur, couleur, initiale))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 240" role="img" aria-labelledby="t">
<title id="t">Portrait illustré de {html.escape(nom)}, {html.escape(role)}</title>
<rect width="240" height="240" rx="24" fill="#0a0e14"/><rect x="6" y="6" width="228" height="228" rx="20" fill="none" stroke="#1e2a3a" stroke-width="2"/>
{tete}
<path d="M40 232c0-46 36-64 80-64s80 18 80 64z" fill="#111922" stroke="{couleur}" stroke-width="4"/>
</svg>'''


def trouver_image(dossiers, noms):
    """Cherche une vraie photo (jpg, png, webp, svg) dans les dossiers donnés."""
    for dossier in dossiers:
        for nom in noms:
            for ext in ("jpg", "jpeg", "png", "webp", "svg"):
                f = dossier / f"{nom}.{ext}"
                if f.exists():
                    return f
    return None


def preparer_images(ep, sortie_ep):
    """Copie ou génère cover, portrait du host et portrait du guest. Retourne leurs noms de fichier."""
    d = ep["dossier"]
    noms = {}
    cover = trouver_image([d], ["cover"])
    if cover:
        shutil.copy(cover, sortie_ep / cover.name)
        noms["cover"] = cover.name
    else:
        (sortie_ep / "cover.svg").write_text(svg_couverture(ep), encoding="utf-8")
        noms["cover"] = "cover.svg"
    guest = trouver_image([d], ["guest"])
    if guest:
        shutil.copy(guest, sortie_ep / guest.name)
        noms["guest"] = guest.name
    else:
        (sortie_ep / "guest.svg").write_text(
            svg_avatar(ep["invite"], ep["invite_type"], "#b388ff", True), encoding="utf-8")
        noms["guest"] = "guest.svg"
    host = trouver_image([d, STATIQUE], ["host"])
    if host:
        shutil.copy(host, sortie_ep / host.name)
        noms["host"] = host.name
    else:
        (sortie_ep / "host.svg").write_text(
            svg_avatar(HOTE, "host du podcast", "#00ff9c", False), encoding="utf-8")
        noms["host"] = "host.svg"
    mp3 = d / "episode.mp3"
    if mp3.exists():
        shutil.copy(mp3, sortie_ep / "episode.mp3")
        noms["audio"] = "episode.mp3"
    return noms


# ---------- gabarits HTML ----------

def e(texte):
    return html.escape(texte, quote=True)


def page(titre, description, canonique, corps, image=None, extra_head="", racine=""):
    og_image = f'<meta property="og:image" content="{e(image)}">' if image else ""
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(titre)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{e(canonique)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{e(canonique)}">
{og_image}
<link rel="alternate" type="application/rss+xml" title="Veille IA — phracktale.com" href="{BASE_URL}feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;700&family=Space+Grotesk:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{racine}assets/veille.css">
{extra_head}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="site-header">
  <div class="container bar">
    <a class="brand" href="/"><span aria-hidden="true">$</span> phracktale.com</a>
    <nav aria-label="Navigation principale">
      <a href="/">Accueil</a>
      <a href="{racine or './'}" aria-current="page">Veille IA</a>
      <a href="/wiki/">Wiki</a>
    </nav>
  </div>
</header>
<main id="contenu">
{corps}
</main>
<footer class="site-footer">
  <div class="container">
    <p>Veille hebdomadaire réalisée avec l'aide d'une IA, relue et publiée chaque lundi. Les niveaux de confiance indiquent la qualité de la source, pas la véracité de l'information. Les invités IA sont des personnages : leurs répliques sont fictives et les voix de synthèse.</p>
    <p><a href="{racine}feed.xml">Flux RSS</a> · <a href="/">phracktale.com</a></p>
  </div>
</footer>
<script src="{racine}assets/lecteur.js" defer></script>
</body>
</html>
'''


def badge_item(item):
    libelle, classe = CONFIANCE.get(item["confiance"], CONFIANCE["secondaire"])
    type_ = TYPES.get(item["type"], item["type"])
    return (f'<ul class="badges"><li class="badge type">{e(type_)}</li>'
            f'<li class="badge {classe}">{e(libelle)}</li></ul>')


def html_item(item):
    liens = "".join(
        f'<li><a href="{e(url)}" rel="noopener noreferrer" target="_blank">{e(nom)}'
        f'<span class="sr-only"> (nouvelle fenêtre)</span></a></li>' for nom, url in item["sources"])
    return f'''<article class="item">
<h4>{e(item["titre"])}</h4>
{badge_item(item)}
{item["resume"]}
<p class="src-titre">{"Sources" if len(item["sources"]) > 1 else "Source"} :</p>
<ul class="sources">{liens}</ul>
</article>'''


def html_theme(num, theme):
    items = "\n".join(html_item(i) for i in theme["items"])
    return f'''<section class="theme" id="{e(theme["slug"])}" aria-labelledby="h-{e(theme["slug"])}">
<h3 id="h-{e(theme["slug"])}"><span class="tag">~/{num:02d}</span> {e(theme["titre"])}</h3>
<div class="intro">{theme["intro"]}</div>
{items}
</section>'''


def html_script(ep):
    lignes = []
    for genre, texte in ep["script"]:
        if genre == "note":
            lignes.append(f'<p class="note">[{e(texte)}]</p>')
        else:
            qui = HOTE.split()[0] if genre == "host" else ep["invite"]
            lignes.append(
                f'<p class="line {genre}" data-speaker="{genre}"><span class="who">{e(qui)}</span> '
                f'<span class="say">{e(texte)}</span></p>')
    return "\n".join(lignes)


def jsonld_episode(ep, url, noms):
    import json
    data = {
        "@context": "https://schema.org",
        "@type": "PodcastEpisode",
        "name": ep["titre"],
        "description": ep["resume"],
        "datePublished": ep["date"],
        "episodeNumber": ep["numero"],
        "inLanguage": "fr",
        "url": url,
        "image": url + noms["cover"],
        "partOfSeries": {"@type": "PodcastSeries", "name": "Veille IA", "url": BASE_URL},
        "actor": [{"@type": "Person", "name": HOTE}],
    }
    if "audio" in noms:
        data["associatedMedia"] = {"@type": "MediaObject", "contentUrl": url + noms["audio"]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def page_episode(ep, noms):
    url = f"{BASE_URL}{ep['date']}/"
    sommaire = "".join(f'<li><a href="#{e(t["slug"])}">{e(t["titre"])}</a></li>' for t in ep["themes"])
    themes = "\n".join(html_theme(i, t) for i, t in enumerate(ep["themes"], 1))
    nb_items = sum(len(t["items"]) for t in ep["themes"])
    if "audio" in noms:
        lecteur = (f'<audio controls preload="none" src="{noms["audio"]}">'
                   f'Votre navigateur ne lit pas l\'audio. <a href="{noms["audio"]}">Télécharger l\'épisode</a>.</audio>')
    else:
        lecteur = ('<p class="muted">L\'enregistrement audio n\'est pas encore publié. '
                   'En attendant, la transcription peut être lue à voix haute par votre navigateur.</p>')
    corps = f'''<article class="container episode">
<nav aria-label="Fil d'Ariane" class="crumbs"><a href="../">Veille IA</a> › Épisode {ep["numero"]}</nav>
<header class="ep-head">
  <img class="cover" src="{noms["cover"]}" width="1200" height="630" alt="Illustration de l'épisode : ondes sonores sur fond sombre, « Veille IA n° {ep["numero"]} », {e(date_longue(ep["d"]))}">
  <p class="eyebrow">Épisode {ep["numero"]} · <time datetime="{ep["date"]}">{e(date_longue(ep["d"]))}</time> · {nb_items} infos, 6 thèmes</p>
  <h1>{e(ep["titre"])}</h1>
  <p class="lead">{e(ep["resume"])}</p>
</header>

<section class="plateau" aria-labelledby="h-plateau">
  <h2 id="h-plateau"><span class="tag">~/podcast</span> Au micro</h2>
  <ul class="invites">
    <li><img src="{noms["host"]}" width="120" height="120" alt="Portrait de {e(HOTE)}"><div><strong>{e(HOTE)}</strong><br><span class="muted">Host</span></div></li>
    <li><img src="{noms["guest"]}" width="120" height="120" alt="Portrait illustré de {e(ep["invite"])}"><div><strong>{e(ep["invite"])}</strong><br><span class="muted">Invité · {e(ep["invite_type"])}</span><br><span class="muted small">{e(ep["invite_detail"])}</span></div></li>
  </ul>
  {lecteur}
  <div class="lecteur" data-lecteur hidden>
    <p class="muted small">Lecture synthétique par votre navigateur (voix de synthèse, deux voix distinctes si disponibles).</p>
    <div class="boutons">
      <button type="button" data-action="lire" aria-pressed="false">▶ Lire la conversation</button>
      <button type="button" data-action="stop">■ Arrêter</button>
    </div>
    <p class="muted small" role="status" aria-live="polite" data-statut></p>
  </div>
</section>

<nav class="sommaire" aria-labelledby="h-sommaire">
  <h2 id="h-sommaire">Sommaire</h2>
  <ol>{sommaire}<li><a href="#transcription">Transcription</a></li></ol>
</nav>

{themes}

<section class="theme" id="transcription" aria-labelledby="h-transcription">
  <h3 id="h-transcription"><span class="tag">~/script</span> Transcription</h3>
  <p class="muted small">Dialogue écrit à partir de la veille ci-dessus. Les répliques de l'invité sont fictives.</p>
  <div class="script">
{html_script(ep)}
  </div>
</section>
</article>'''
    titre = f"Veille IA n° {ep['numero']} — {ep['titre']} | phracktale.com"
    return page(titre, ep["resume"], url, corps, image=url + noms["cover"],
                extra_head=jsonld_episode(ep, url, noms), racine="../")


def page_accueil(episodes, noms_par_date):
    cartes = []
    for ep in episodes:
        noms = noms_par_date[ep["date"]]
        cartes.append(f'''<li class="carte">
<a href="{ep["date"]}/"><img src="{ep["date"]}/{noms["cover"]}" width="600" height="315" loading="lazy" alt=""></a>
<div>
<p class="eyebrow">Épisode {ep["numero"]} · <time datetime="{ep["date"]}">{e(date_longue(ep["d"]))}</time></p>
<h3><a href="{ep["date"]}/">{e(ep["titre"])}</a></h3>
<p>{e(ep["resume"])}</p>
<p class="muted small">Avec {e(ep["invite"])} ({e(ep["invite_type"])})</p>
</div></li>''')
    themes = ["Science (théorie et pratique)", "IA pour développeurs, cloud et local",
              "Automatisation en entreprise", "Robotique, électronique, DIY",
              "SEO et GEO", "Sujets de niche"]
    corps = f'''<div class="container">
<header class="hero-veille">
  <p class="eyebrow">~/veille/ia</p>
  <h1>Veille IA</h1>
  <p class="lead">Chaque lundi, un épisode : {e(HOTE)} reçoit un modèle d'IA ou un acteur de l'actualité pour passer en revue la semaine. Chaque information renvoie à sa source, avec un niveau de confiance.</p>
  <p><a class="cta" href="feed.xml">S'abonner au flux RSS</a></p>
</header>
<section aria-labelledby="h-eps">
  <h2 id="h-eps"><span class="tag">~/épisodes</span> Derniers épisodes</h2>
  <ul class="cartes">{"".join(cartes)}</ul>
</section>
<section aria-labelledby="h-th">
  <h2 id="h-th"><span class="tag">~/thèmes</span> Six thèmes, chaque semaine</h2>
  <ul class="themes-liste">{"".join(f"<li>{e(t)}</li>" for t in themes)}</ul>
</section>
</div>'''
    return page("Veille IA — chaque lundi, un épisode | phracktale.com",
                "Veille hebdomadaire sur l'IA en podcast : science, développement, automatisation, robotique, SEO et GEO. Chaque information est sourcée.",
                BASE_URL, corps, image=f"{BASE_URL}{episodes[0]['date']}/{noms_par_date[episodes[0]['date']]['cover']}")


def flux_rss(episodes, noms_par_date):
    items = []
    for ep in episodes:
        noms = noms_par_date[ep["date"]]
        url = f"{BASE_URL}{ep['date']}/"
        dt = datetime(ep["d"].year, ep["d"].month, ep["d"].day, 6, 0, tzinfo=timezone.utc)
        enclosure = ""
        if "audio" in noms:
            taille = (SORTIE / ep["date"] / noms["audio"]).stat().st_size
            enclosure = f'<enclosure url="{url}{noms["audio"]}" length="{taille}" type="audio/mpeg"/>'
        items.append(f'''<item><title>{e(f"#{ep['numero']} — {ep['titre']}")}</title><link>{url}</link>
<guid isPermaLink="true">{url}</guid><pubDate>{format_datetime(dt)}</pubDate>
<description>{e(ep["resume"])}</description>{enclosure}</item>''')
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel>
<title>Veille IA — phracktale.com</title><link>{BASE_URL}</link>
<description>Veille hebdomadaire sur l'intelligence artificielle, chaque lundi.</description>
<language>fr-fr</language>
{"".join(items)}
</channel></rss>
'''


def plan_du_site(episodes):
    urls = [BASE_URL] + [f"{BASE_URL}{ep['date']}/" for ep in episodes]
    lignes = "".join(f"<url><loc>{u}</loc></url>" for u in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{lignes}</urlset>\n')


def main():
    dossiers = sorted(d for d in SOURCES.iterdir() if d.is_dir() and (d / "episode.md").exists())
    if not dossiers:
        sys.exit("Aucun épisode dans veille/")
    episodes = sorted((lire_episode(d) for d in dossiers), key=lambda x: x["date"], reverse=True)

    if SORTIE.exists():
        shutil.rmtree(SORTIE)
    (SORTIE / "assets").mkdir(parents=True)
    for f in STATIQUE.glob("*.css"):
        shutil.copy(f, SORTIE / "assets" / f.name)
    for f in STATIQUE.glob("*.js"):
        shutil.copy(f, SORTIE / "assets" / f.name)

    noms_par_date = {}
    for ep in episodes:
        sortie_ep = SORTIE / ep["date"]
        sortie_ep.mkdir()
        noms_par_date[ep["date"]] = preparer_images(ep, sortie_ep)
        (sortie_ep / "index.html").write_text(page_episode(ep, noms_par_date[ep["date"]]), encoding="utf-8")

    (SORTIE / "index.html").write_text(page_accueil(episodes, noms_par_date), encoding="utf-8")
    (SORTIE / "feed.xml").write_text(flux_rss(episodes, noms_par_date), encoding="utf-8")
    (SORTIE / "sitemap.xml").write_text(plan_du_site(episodes), encoding="utf-8")
    print(f"{len(episodes)} épisode(s) générés dans {SORTIE.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
