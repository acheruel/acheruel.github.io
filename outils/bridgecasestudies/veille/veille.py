"""Ajoute à BridgeCaseStudies les nouveaux numéros des sources suivies : e-mosty, BRIDGE, ASPIRE, Bulletin Ouvrages d'art.

Usage : python veille.py            (cherche, puis écrit ../nouveautes.json, ../nouveautes.js et ../historique.md)
        python veille.py --essai    (cherche et affiche, n'écrit rien)

Règles par source : aucun texte d'article ni image n'est gardé. e-mosty : titres, auteurs, pages, index de mots et lien vers
le PDF anglais. Les autres : titres, étiquettes et lien. Rien n'est inventé : portée, longueur et résumé restent vides.
Seuls les articles en anglais ou en français sont gardés. Un numéro illisible n'est pas ajouté.
Chaque passage, échecs compris, est noté en tête de ../historique.md.
"""
import datetime
import html
import json
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

from etiquettes import tag

ICI = Path(__file__).parent
MOIS = "january february march april may june july august september october november december".split()
MOIS_FR = "janvier fevrier mars avril mai juin juillet aout septembre octobre novembre decembre".split()


def lire(url):
    """Une requête toutes les 2 secondes au plus, avec un nom d'agent clair."""
    time.sleep(2)
    requete = urllib.request.Request(urllib.parse.quote(url, safe=":/?=&%#"), headers={"User-Agent": "Mozilla/5.0 (BridgeCaseStudies, index de liens ; acheruel.github.io)"})
    with urllib.request.urlopen(requete, timeout=180) as r:
        return r.read()


def page(url):
    return lire(url).decode("utf-8", "replace")


def simple(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.lower()) if not unicodedata.combining(c))


def lignes(source):
    """Lignes de texte visibles d'une page web."""
    t = re.sub(r"(?is)<(script|style|nav|header|footer)\b.*?</\1>", "", source)
    t = re.sub(r"(?i)<(br|/?(p|div|li|ul|tr|td|h\d))\b[^>]*>", "\n", t)
    return [x for x in (re.sub(r"\s+", " ", l).strip() for l in html.unescape(re.sub(r"<[^>]+>", "", t)).split("\n")) if x]


def fiche(titre, **champs):
    """Fiche vide, étiquetée d'après le titre."""
    # Étude de cas seulement si le titre nomme un pont ; dans le doute, article technique.
    etude = re.search(r"\b[A-ZÀ-Þ][\w’'-]+ (Suspension |Cable-Stayed |Arch |Rail |Railway )?(Bridge|Viaduct|Footbridge|Crossing|Overpass)\b|\b([Pp]ont|[Vv]iaduc|[Pp]asserelle) (de|du|des|d’|d'|sur|[A-ZÀ-Þ])", titre)
    return {"p": None, "titre": titre, "auteurs": "", "nature": "Case study" if etude else "Article technique", "pont": "", **tag(titre),
            "portee": None, "longueur": None, "resume": "", **champs}


# ---------- e-mosty ----------
TCHEQUE = re.compile(r"[ěščřžýůťďň]|\b(je|na|se|ve|pro|byl|byla|jsou|od|do)\b", re.I)
ANGLAIS = re.compile(r"\b(the|and|of|with|was|were|is|for|in|by)\b", re.I)


def part_anglaise(textes):
    a, t = (sum(len(r.findall(x)) for x in textes) for r in (ANGLAIS, TCHEQUE))
    return a / (a + t + 1)


def casse(titre, texte):
    """Titre en capitales remis en casse normale, d'après la forme la plus fréquente de chaque mot dans le numéro."""
    def mot(m):
        w = m[0]
        formes = [f for f in re.findall(r"\b" + re.escape(w) + r"\b", texte, re.I) if f != w]
        if not formes:
            return w if len(w) < 5 or re.search(r"\d", w) else w.capitalize()
        f = max(set(formes), key=formes.count)
        return f if len(f) < 4 and f.islower() else f[0].upper() + f[1:]
    t = re.sub(r"[^\W_]+", mot, titre)
    return t[0].upper() + t[1:]


ANNEXES = re.compile(r"^(drawings|videos?|construction (gallery|photos|videos?)|photo gallery|gallery)$", re.I)


def sommaire_emosty(sommaire):
    """(page de début, titre, auteurs) de chaque article : chaque titre en capitales est à la hauteur de son « page N »."""
    L = []
    for bloc in sommaire.get_text("dict")["blocks"]:
        for l in bloc.get("lines", []):
            x = re.sub(r"\s+", " ", "".join(s["text"] for s in l["spans"])).strip()
            if x:
                L.append((l["bbox"][1], l["bbox"][3], x))
    L.sort()
    haut = next(y for y, _, x in L if "LIST OF CONTENTS" in x)
    bas = min([y for y, _, x in L if y > haut and re.match(r"Front Cover|Chief Editor|INTERNATIONAL|International, interactive", x)], default=1e9)
    reperes, groupes = [], []
    for y0, y1, x in L:
        if not haut - 2 <= y0 < bas or "LIST OF CONTENTS" in x:
            continue
        for m in re.finditer(r"\bpage (\d+)\b", x):
            reperes.append((y0, int(m[1])))
        x = re.sub(r"\s*\bpage \d+\b\s*", " ", x).strip()
        lettres = [c for c in x if c.isalpha()]
        if not lettres:
            continue
        titre = sum(c.isupper() for c in lettres) > 0.85 * len(lettres)
        if titre and (not groupes or groupes[-1]["auteurs"] or ANNEXES.match(groupes[-1]["titre"]) or y0 - groupes[-1]["y1"] > 8):
            groupes.append({"y0": y0, "y1": y1, "titre": x, "auteurs": ""})
        elif groupes:
            g = groupes[-1]
            g["titre" if titre else "auteurs"] = (g["titre" if titre else "auteurs"] + " " + x).strip()
            g["y1"] = y1 if titre else g["y1"]
    if not groupes or len(groupes) != len(reperes):
        raise ValueError(f"sommaire d'e-mosty mal lu : {len(groupes)} titres pour {len(reperes)} pages")
    plan = [(n, g["titre"], g["auteurs"]) for g, (_, n) in zip(groupes, sorted(reperes))]
    if [x[0] for x in plan] != sorted({x[0] for x in plan}):
        raise ValueError("sommaire d'e-mosty mal lu : pages dans le désordre")
    return plan


def emosty_numero(pdfs, index_mots):
    """Fiche d'un numéro à partir de ses PDF (adresse, contenu) : garde le PDF le plus anglais."""
    import fitz  # PyMuPDF
    lus = []
    for url, contenu in pdfs:
        with fitz.open(stream=contenu, filetype="pdf") as d:
            textes = [x.get_text() for x in d]
            k = next((i for i, t in enumerate(textes[:8]) if "LIST OF CONTENTS" in t), None)
            if k is not None:
                lus.append((url, textes, sommaire_emosty(d[k])))
    if not lus:
        raise ValueError("aucun PDF avec un sommaire en anglais : " + ", ".join(u for u, _ in pdfs))
    url, textes, plan = max(lus, key=lambda x: part_anglaise(x[1]))
    if part_anglaise(textes) < 0.9:
        raise ValueError(f"PDF sans version anglaise reconnue : {url}")
    numero, mois, annee = re.search(r"Number:\s*0?(\d)/(20\d\d),?\s*(\w+)", "\n".join(textes[:8])).group(1, 3, 2)
    tout, articles = "\n".join(textes), []
    mots = lambda t: set(re.findall(r"[a-z0-9]{3,}", simple(t)))
    # Le sommaire se trompe parfois de quelques pages : on garde la page où le titre apparaît le mieux.
    plan = [(max(range(p, min(p + 6, len(textes) + 1)), key=lambda q: (len(mots(t) & mots(textes[q - 1][:600])), -q)), t, a) for p, t, a in plan]
    if any(x[0] >= y[0] for x, y in zip(plan, plan[1:])):
        raise ValueError(f"pages d'articles d'e-mosty mal reconnues : {url}")
    for (p, titre, auteurs), suivant in zip(plan, [x[0] for x in plan[1:]] + [len(textes) + 1]):
        if ANNEXES.match(titre):
            continue
        # L'article s'arrête avant les pages presque sans texte qui le séparent du suivant (publicités, photos).
        while suivant - 1 > p and len(textes[suivant - 2].split()) < 60:
            suivant -= 1
        if part_anglaise(textes[p - 1:suivant - 1]) < 0.5 and sum(len(TCHEQUE.findall(t)) for t in textes[p - 1:suivant - 1]) > 50:
            continue  # article en tchèque
        articles.append({**fiche(casse(titre, tout), auteurs=auteurs, p=[p, suivant - 1]), "pages": [{"n": n, "t": index_mots(textes[n - 1])} for n in range(p, suivant) if textes[n - 1].strip()]})
    return {"revue": "e-mosty", "num": f"{numero}/{annee}", "date": f"{annee}-{MOIS.index(mois.lower()) + 1:02d}", "url": url, "ancre": "#page=", "articles": articles}


def emosty(connus, index_mots):
    accueil = page("https://e-mosty.cz/")
    # Les numéros sont au menu du plus récent au plus ancien : on s'arrête au premier déjà connu.
    for adresse in dict.fromkeys(re.findall(r'href="(https://e-mosty\.cz/[a-z0-9-]+/)"', accueil)):
        if adresse.split("/")[-2] in ("magazine", "editorial-board", "for-authors", "partners-offer", "subscribe", "contact", "feed", "wp-json"):
            continue
        pdfs = list(dict.fromkeys(re.findall(r'href="(https?://e-mosty\.cz/wp-content/uploads/[^"]+\.pdf)"', page(adresse), re.I)))
        if any(u in connus for u in pdfs):
            return
        if pdfs:
            yield emosty_numero([(u, lire(u)) for u in pdfs], index_mots)


# ---------- BRIDGE (Bd&e) : titres annoncés sur la page publique du numéro, et lien vers le lecteur ----------
def bridge_numero(source):
    L = lignes(source)
    edid = re.search(r"edid=([0-9a-f-]{36})", source)
    num = re.search(r"#\s*(\d{3})", " ".join(L))
    date = re.search(r"\b(%s) (20\d\d) Issue" % "|".join(MOIS), " ".join(L) + html.unescape(source), re.I)
    debut = next((i for i, l in enumerate(L) if "Among the articles" in l), None)
    if not (edid and num and date) or debut is None:
        raise ValueError("page de BRIDGE mal lue")
    titres = []
    for l in L[debut + 1:]:
        if re.match(r"Not yet a subscriber|Download the contents|Subscribe|Back to", l, re.I):
            break
        if len(l) > 25:
            titres.append(l)
    return {"revue": "BRIDGE", "num": num[1], "date": f"{date[2]}-{MOIS.index(date[1].lower()) + 1:02d}",
            "url": "https://ebook.bridgeweb.com/html5/reader/production/default.aspx?pubname=&edid=" + edid[1], "ancre": "&pnum=", "articles": [fiche(t) for t in titres]}


def bridge(connus, _):
    for n in dict.fromkeys(re.findall(r"/issue/details/(\d+)", page("https://www.bridgeweb.com/Issue"))):
        source = page("https://www.bridgeweb.com/issue/details/" + n)
        edid = re.search(r"edid=([0-9a-f-]{36})", source)
        if edid and any(edid[1] in u for u in connus):
            return
        yield bridge_numero(source)


# ---------- ASPIRE ----------
SAISONS = {"Winter": ("Hiver", "01"), "Spring": ("Printemps", "04"), "Summer": ("Été", "07"), "Fall": ("Automne", "10")}
GENERAL = re.compile(r"^(editorial|NCBC member|focus ?[-–—:_]|(a )?professor.?s perspective|concrete calend|perspective|reader response|letters?\b|(\d{4} )?buyer.?s guide|aesthetics? commentary|calendar|contents|advertis|from the|photo|aspire\b|concrete connections|web ?sites?|full issue|features?$|departments?$)", re.I)
RUBRIQUES = [(r"conc?re\w* bridge tec\w*|CBT", "Concrete Bridge Technology"), (r"creative concrete construction|CCC", "Creative Concrete Construction"), (r"concrete bridge stewardship|CBS", "Concrete Bridge Stewardship"),
             (r"safety and serviceability|SAS", "Safety and Serviceability"), (r"FHWA", "FHWA"), (r"CBEI( series)?", "CBEI"), (r"(AASHTO )?LRFD", "AASHTO LRFD")]


def aspire_numero(cle, source):
    t = re.sub(r"(?is)<(script|style)\b.*?</\1>", "", source[source.find("FULL ISSUE"):])
    t = re.sub(r'(?is)<a\s[^>]*?href="([^"]*)"[^>]*>(.*?)</a>', lambda m: f" ⟦{m[1]}⟧ ", t)
    t = re.sub(r"(?i)</?(p|tr|td|table|div|li|h\d)\b[^>]*>", "¶", t)
    base, articles, projets = f"https://www.aspirebridge.com/magazine/{cle}/", [], False
    for part in (re.sub(r"\s+", " ", x).strip() for x in html.unescape(re.sub(r"<[^>]+>", " ", t)).split("¶")):
        if re.match(r"FEATURES?\b", part):
            projets = True
        elif re.match(r"DEPARTMENTS?\b", part):
            projets = False
        pdf = [u for u in re.findall(r"⟦([^⟧]*)⟧", part) if u.lower().endswith(".pdf")]
        titre = part.split("⟦")[0].strip(" -–—")
        if not pdf or not titre or GENERAL.match(titre) or GENERAL.match(urllib.parse.unquote(pdf[0]).split("/")[-1]):
            continue
        resume = ""
        for motif, nom in RUBRIQUES:
            m = re.match(rf"(?:{motif})\s*[-–—:]+\s*", titre, re.I)
            if m:
                titre, resume = titre[m.end():], f"Rubrique « {nom} »."
                break
        f = fiche(titre, resume=resume, url=urllib.parse.urljoin(base, pdf[0].replace(" ", "%20")), nature="Case study" if projets else "Article technique")
        f["materiau"] = f["materiau"] or ["Béton"]
        articles.append(f)
    if not any(a["nature"] == "Case study" for a in articles):
        raise ValueError(f"page d'ASPIRE mal lue : {cle}")
    nom, mois = SAISONS[cle[4:]]
    return {"revue": "ASPIRE", "num": f"{nom} {cle[:4]}", "date": f"{cle[:4]}-{mois}", "url": base, "ancre": "#page=", "articles": articles}


def aspire(connus, _):
    vus = {m[1] for u in connus if (m := re.search(r"/magazine/(20\d\d(?:Winter|Spring|Summer|Fall))\b", u))}
    recent = max(c[:4] for c in vus)
    for cle in dict.fromkeys(re.findall(r'href="[^"]*?/magazine/(20\d\d(?:Winter|Spring|Summer|Fall))\b', page("https://www.aspirebridge.com/magazine/"))):
        if cle not in vus and cle[:4] >= recent:
            yield aspire_numero(cle, page(f"https://www.aspirebridge.com/magazine/{cle}/"))


# ---------- Bulletin Ouvrages d'art (Cerema) ----------
def bulletin_numero(num, date, pdf, source):
    """Titres du sommaire : lignes marquées d'un doigt pointé sur la page du numéro."""
    titres = [l.strip("👉 \xa0") for l in lignes(source) if l.startswith("👉")]
    titres = [t for t in titres if len(t) > 15]
    if not titres:
        raise ValueError(f"sommaire du Bulletin nº {num} introuvable")
    return {"revue": "Bulletin Ouvrages d'art", "num": num, "date": date, "url": pdf, "ancre": "#page=", "articles": [fiche(t) for t in titres]}


def bulletin(connus, _):
    racine = "https://www.cerema.fr"
    source = page(racine + "/fr/centre-ressources/newsletters/boa-bulletin-ouvrages-art")
    fichiers = [(m.start(), html.unescape(m[1])) for m in re.finditer(r'href="(/fr/system/files\?file=documents/newsletter/[^"]+\.pdf)"', source)]
    vus = set()
    for (debut, pdf), fin in zip(fichiers, [x[0] for x in fichiers[1:]] + [len(source)]):
        if racine + pdf in connus:
            return
        bloc = source[debut:fin]
        lien = re.search(r'href="(/fr/centre-ressources/newsletters/boa-bulletin-ouvrages-art/[^"#?]+)"', bloc)
        date = re.search(r"(\d{1,2}) (%s) (20\d\d)" % "|".join(MOIS_FR), simple(re.sub(r"<[^>]+>", " ", bloc)))
        if not (lien and date) or lien[1] in vus:
            continue
        vus.add(lien[1])
        detail = page(racine + lien[1])
        titre = simple(" ".join(lignes(detail)[:40]))
        hors, n = re.search(r"hors[ -]serie n°? ?(\d+)", titre), re.search(r"(?:numero|n°) ?(\d{2,3})\b", titre)
        if not (hors or n):
            raise ValueError(f"numéro du Bulletin illisible : {lien[1]}")
        yield bulletin_numero("HS" + hors[1] if hors else n[1], f"{date[3]}-{MOIS_FR.index(date[2]) + 1:02d}", racine + pdf, detail)


# ---------- assemblage ----------
def index_mots(texte, expressions):
    """Mots distincts d'une page, triés, et expressions techniques : cherchable, mais illisible comme texte."""
    t = re.sub(r"\s+", " ", simple(texte))
    mots = set(re.findall(r"[a-z][a-z0-9]{2,}", t))
    return " | ".join(sorted(mots | {x for x in expressions if re.search(r"(?<![a-z0-9])" + re.sub(r"[ -]", "[ -]", re.escape(x).replace("\\", "")), t)}))


def pour_la_page(numeros, ponts):
    """Fiches au format de donnees.js."""
    motifs = {nom: re.compile(r"\b(?:" + "|".join(m) + ")") for nom, m in ponts.items()}
    plat = lambda t: re.sub(r"[^a-z0-9]+", " ", simple(t).replace("ø", "o").replace("æ", "ae").replace("ı", "i")).strip()
    return [{**a, "revue": n["revue"], "num": n["num"], "date": n["date"], "annee": n["date"][:4], "url": a.get("url", n["url"]), "direct": "url" in a, "ancre": n["ancre"],
             "ouvrages": [o for o, m in motifs.items() if m.search(plat(a["titre"]) + " | " + plat(a["pont"]))], "pdf": None, "vignette": None, "pages": a.get("pages", [])}
            for n in numeros for a in n["articles"]]


def noter(resultats, erreurs):
    """Ajoute le passage en tête de l'historique."""
    fichier = ICI.parent / "historique.md"
    titre = "# Historique de l'ajout automatique\n\nUn passage tous les 3 mois : janvier, avril, juillet et octobre. Le plus récent est en haut.\n"
    avant = fichier.read_text(encoding="utf-8").removeprefix(titre) if fichier.exists() else ""
    points = resultats + ["Échec ou refus : " + re.sub(r"\s+", " ", e) for e in erreurs]
    fichier.write_text(titre + f"\n## {datetime.date.today().isoformat()}\n\n" + "".join(f"- {x}\n" for x in points) + avant, encoding="utf-8", newline="\n")


def main():
    donnees = json.loads((ICI.parent / "donnees.js").read_text(encoding="utf-8").split("=", 1)[1].rstrip().rstrip(";"))
    fichier = ICI.parent / "nouveautes.json"
    ajouts = json.loads(fichier.read_text(encoding="utf-8"))["numeros"] if fichier.exists() else []
    connus = {a["url"] for a in donnees["articles"]} | {n["url"] for n in ajouts}
    expressions = [x for g in donnees["synonymes"] for x in {simple(m) for m in g} if re.search(r"[ -]", x)]
    nouveaux, erreurs = [], []
    for source in (emosty, bridge, aspire, bulletin):
        try:
            for n in source(connus, lambda t: index_mots(t, expressions)):
                nouveaux.append(n)
                print(f"NOUVEAU {n['revue']} {n['num']} ({n['date']}) {n['url']}", *(f"   {a['p'] or ''} {a['titre']} [{a['nature']}]" for a in n["articles"]), sep="\n")
        except Exception as e:  # une source en panne n'empêche pas les autres
            erreurs.append(f"{source.__name__} : {type(e).__name__} {e}")
    print("::notice::" + (", ".join(f"{n['revue']} {n['num']} : {len(n['articles'])} articles" for n in nouveaux) or "aucun nouveau numéro"))
    if "--essai" not in sys.argv:
        for n in nouveaux:
            n["ajoute"] = datetime.date.today().isoformat()
        ajouts = nouveaux + ajouts
        # Préparé avant d'écrire : en cas d'erreur, aucun des deux fichiers n'est modifié.
        script = "window.DONNEES.articles.unshift(..." + json.dumps(pour_la_page(ajouts, donnees["ponts"]), ensure_ascii=False, separators=(",", ":")) + ");\n"
        ajoute = max((n.get("ajoute", "") for n in ajouts), default="")  # date de mise à jour affichée en haut de la page
        if ajoute:
            script += f'if("{ajoute}">window.DONNEES.maj)window.DONNEES.maj="{ajoute}";\n'
        # La date est écrite à chaque passage : sans activité pendant 60 jours, GitHub suspend les tâches planifiées.
        fichier.write_text(json.dumps({"verifie": datetime.date.today().isoformat(), "numeros": ajouts}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
        (ICI.parent / "nouveautes.js").write_text(script, encoding="utf-8", newline="\n")
        noter([f"Ajouté : {n['revue']} {n['num']}, {len(n['articles'])} articles" for n in nouveaux] or ["Aucun nouveau numéro"], erreurs)
    print(*("::warning::" + e.replace("\n", " ") for e in erreurs), sep="\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:  # panne générale : notée elle aussi, sans courriel
        if "--essai" in sys.argv:
            raise
        noter(["Passage interrompu, rien n'a été ajouté"], [f"{type(e).__name__} {e}"])
