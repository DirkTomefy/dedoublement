from pipeline.config import connexion_resultat
from pipeline.nettoyage import NETTOYEURS

INSERTION = "INSERT INTO pretraitement ({}) VALUES ({})".format(
    ", ".join(NETTOYEURS), ", ".join(f"%({colonne})s" for colonne in NETTOYEURS))


def remplacer(lignes):
    with connexion_resultat() as connexion, connexion.cursor() as curseur:
        curseur.execute("TRUNCATE pretraitement RESTART IDENTITY")
        curseur.executemany(INSERTION, lignes)
