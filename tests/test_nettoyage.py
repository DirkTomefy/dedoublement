from datetime import date

import pytest

from pipeline.nettoyage import chiffres, date_iso, genre, nettoyer, telephone, texte


@pytest.mark.parametrize("brut, attendu", [
    ("  Société Itaosy_Services S.A.R.L. ", "SOCIETEITAOSYSERVICESSARL"),
    ("Ets Rakoto &amp; Fils", "ETSRAKOTOFILS"),
    ("Ets Rakoto & Fils", "ETSRAKOTOFILS"),
    ("Jean-Paul", "JEANPAUL"),
    (" - ", None),
    (None, None),
])
def test_texte(brut, attendu):
    assert texte(brut) == attendu


@pytest.mark.parametrize("brut, attendu", [
    ("CIN 160-810-620-034", "160810620034"),
    ("STAT 46101 11 2020 0 05342", "46101112020005342"),
    (4008426945, "4008426945"),
    ("", None),
    (None, None),
])
def test_chiffres(brut, attendu):
    assert chiffres(brut) == attendu


@pytest.mark.parametrize("brut", [
    "0378011280", "37 80 112 80", "+261 37 80 112 80", "+261378011280", "261378011280", "037.80.112.80",
])
def test_telephone(brut):
    assert telephone(brut) == "0378011280"


def test_telephone_vide():
    assert telephone(None) is None


@pytest.mark.parametrize("brut, attendu", [
    ("Masculin", "M"), ("homme", "M"), ("H", "M"), ("Male", "M"), ("M ", "M"),
    ("Féminin", "F"), (" F", "F"), ("Female", "F"),
    ("Monsieur", "M"), ("Mr", "M"), ("Madame", "F"), ("Mme", "F"), ("Mlle", "F"), ("Mademoiselle", "F"),
    ("?", None), (None, None),
])
def test_genre(brut, attendu):
    assert genre(brut) == attendu


@pytest.mark.parametrize("brut", [
    date(1965, 8, 5), "05/08/1965", "5/8/1965", "05-08-1965", "05.08.1965", "05/08/65",
    "1965-08-05", "5 août 1965", "05/08/1965 ",
])
def test_date(brut):
    assert date_iso(brut) == date(1965, 8, 5)


def test_date_annee_courte_apres_2000():
    assert date_iso("05/04/03") == date(2003, 4, 5)


def test_date_vide():
    assert date_iso(None) is None
    assert date_iso(" ") is None


@pytest.mark.parametrize("brut", ["31/02/1990", "bonjour", "12/1990"])
def test_date_illisible(brut):
    with pytest.raises(ValueError, match="Date illisible"):
        date_iso(brut)


def test_nettoyer_complete_les_colonnes_absentes():
    ligne = nettoyer({"source": "M", "id_original": 3, "nom_complet": "Soa Agro", "type_fournisseur": 0})
    assert ligne["nom_complet"] == "SOAAGRO"
    assert ligne["id_original"] == 3
    assert ligne["type_fournisseur"] == 0
    assert ligne["cin"] is None
