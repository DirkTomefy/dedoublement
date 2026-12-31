import re
from datetime import date
from html import unescape
from unicodedata import normalize

MOIS = ["JANVIER", "FEVRIER", "MARS", "AVRIL", "MAI", "JUIN", "JUILLET",
        "AOUT", "SEPTEMBRE", "OCTOBRE", "NOVEMBRE", "DECEMBRE"]
GENRES = {
    **dict.fromkeys(["M", "H", "MASCULIN", "HOMME", "MALE", "MONSIEUR", "MR"], "M"),
    **dict.fromkeys(["F", "FEMININ", "FEMME", "FEMALE", "MADAME", "MME", "MADEMOISELLE", "MLLE"], "F"),
}


def texte(valeur):
    decompose = normalize("NFD", unescape(valeur or "")).upper()
    return "".join(c for c in decompose if c.isalnum()) or None


def chiffres(valeur):
    return re.sub(r"\D", "", str(valeur or "")) or None


def telephone(valeur):
    numero = chiffres(valeur)
    return numero and "0" + numero[-9:]


def genre(valeur):
    return GENRES.get(texte(valeur))


def annee_complete(annee):
    if annee >= 100:
        return annee
    return annee + (1900 if annee > date.today().year % 100 else 2000)


def date_iso(valeur):
    if isinstance(valeur, date):
        return valeur
    morceaux = re.findall(r"\w+", valeur or "")
    if not morceaux:
        return None
    if len(morceaux[0]) == 4:
        morceaux.reverse()
    try:
        jour, mois, annee = morceaux
        mois = int(mois) if mois.isdigit() else MOIS.index(texte(mois)) + 1
        return date(annee_complete(int(annee)), mois, int(jour))
    except ValueError:
        raise ValueError(f"Date illisible : {valeur!r}") from None


def inchange(valeur):
    return valeur


NETTOYEURS = {
    "source": inchange,
    "id_original": inchange,
    "nom_complet": texte,
    "type_fournisseur": inchange,
    "societe": texte,
    "categorie": texte,
    "date_naissance": date_iso,
    "lieu_naissance": texte,
    "genre": genre,
    "cin": chiffres,
    "nif": chiffres,
    "stat": chiffres,
    "telephone": telephone,
}


def nettoyer(ligne):
    return {colonne: nettoyeur(ligne.get(colonne)) for colonne, nettoyeur in NETTOYEURS.items()}
