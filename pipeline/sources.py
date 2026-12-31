from openpyxl import load_workbook

from pipeline.config import EXCEL, connexion_mysql, connexion_personne
from pipeline.nettoyage import chiffres

SOCIETE, PERSONNE = 0, 1


def lire_table(connecter, table):
    with connecter() as connexion, connexion.cursor() as curseur:
        curseur.execute(f"SELECT * FROM {table}")
        return curseur.fetchall()


def lire_excel():
    entetes, *lignes = load_workbook(EXCEL).active.iter_rows(values_only=True)
    return [{"id": numero, **dict(zip(entetes, ligne))}
            for numero, ligne in enumerate(lignes, start=2) if any(ligne)]


def depuis_mysql(ligne):
    return {
        "id_original": ligne["id_frns"],
        "nom_complet": ligne["libelle_frns"],
        "type_fournisseur": SOCIETE,
        "categorie": ligne["category_frns"],
        "date_naissance": ligne["date_naissance"],
        "genre": ligne["genre"],
    }


def depuis_postgres(ligne):
    return {
        "id_original": ligne["id"],
        "nom_complet": " ".join(filter(None, (ligne["nom"], ligne["prenom"]))),
        "type_fournisseur": PERSONNE,
        "societe": ligne["societe"],
        "date_naissance": ligne["date_naissance"],
        "lieu_naissance": ligne["lieu_naissance"],
        "cin": ligne["cin"],
    }


def depuis_excel(ligne):
    return {
        "id_original": ligne["id"],
        "nom_complet": ligne["libelle"],
        "type_fournisseur": SOCIETE if chiffres(ligne["nif"]) and chiffres(ligne["stat"]) else PERSONNE,
        "date_naissance": ligne["date_naissance"],
        "cin": ligne["cin"],
        "nif": ligne["nif"],
        "stat": ligne["stat"],
        "telephone": ligne["telephone"],
    }


SOURCES = {
    "M": (lambda: lire_table(connexion_mysql, "fournisseur"), depuis_mysql),
    "P": (lambda: lire_table(connexion_personne, "personne"), depuis_postgres),
    "E": (lire_excel, depuis_excel),
}


def extraire():
    return [{"source": code, **convertir(ligne)}
            for code, (lire, convertir) in SOURCES.items() for ligne in lire()]
