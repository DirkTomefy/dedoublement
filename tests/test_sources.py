from pipeline.sources import PERSONNE, SOCIETE, depuis_excel, depuis_mysql, depuis_postgres, lire_excel


def test_fournisseur_sans_categorie_reste_une_societe():
    ligne = depuis_mysql({"id_frns": 1, "libelle_frns": "Soa", "category_frns": None,
                          "date_naissance": None, "genre": "F"})
    assert ligne["type_fournisseur"] == SOCIETE
    assert ligne["nom_complet"] == "Soa"


def test_personne_sans_prenom():
    ligne = depuis_postgres({"id": 6, "nom": "Rakoto Tahina", "prenom": None, "cin": None, "societe": "Soa",
                             "date_naissance": None, "lieu_naissance": None})
    assert ligne["nom_complet"] == "Rakoto Tahina"
    assert ligne["type_fournisseur"] == PERSONNE
    assert ligne["societe"] == "Soa"


def test_excel_societe_si_nif_et_stat():
    base = {"id": 2, "cin": None, "libelle": "Soa", "date_naissance": None, "telephone": None}
    assert depuis_excel({**base, "nif": "1", "stat": "2"})["type_fournisseur"] == SOCIETE
    assert depuis_excel({**base, "nif": "1", "stat": None})["type_fournisseur"] == PERSONNE
    assert depuis_excel({**base, "nif": None, "stat": "2"})["type_fournisseur"] == PERSONNE
    assert depuis_excel({**base, "nif": "-", "stat": "-"})["type_fournisseur"] == PERSONNE
    assert depuis_excel({**base, "nif": "NIF", "stat": " "})["type_fournisseur"] == PERSONNE


def test_excel_numerote_comme_la_verite_terrain():
    lignes = lire_excel()
    assert len(lignes) == 260
    assert (lignes[0]["id"], lignes[-1]["id"]) == (2, 261)
    assert lignes[0]["libelle"] == "Mada Logistique"


def test_excel_garde_les_cellules_vides_en_fin_de_ligne():
    assert all("telephone" in ligne for ligne in lire_excel())
