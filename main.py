from collections import Counter

from pipeline.destination import remplacer
from pipeline.nettoyage import nettoyer
from pipeline.sources import extraire


def main():
    lignes = [nettoyer(ligne) for ligne in extraire()]
    remplacer(lignes)
    for source, nombre in Counter(ligne["source"] for ligne in lignes).items():
        print(f"{source} : {nombre} lignes")
    print(f"Total : {len(lignes)} lignes dans pretraitement")


if __name__ == "__main__":
    main()
