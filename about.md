# Prétraitement avant dédoublonnage

Lire trois sources, nettoyer les données, puis tout insérer dans la table `pretraitement`, dans une autre base. Les doublons sont gardés : les fusionner est l'étape suivante.

## Tables

Sources :

- `M` : MySQL, base `pipeline_dedup`, `fournisseur` (`id_frns`, `libelle_frns`, `address_frns`, `category_frns`, `date_naissance`, `genre`)
- `P` : PostgreSQL, base `pipeline_dedup`, `personne` (`id`, `nom`, `prenom`, `cin`, `societe`, `date_naissance`, `lieu_naissance`, `address`)
- `E` : Excel, `contribuables` (`nif`, `stat`, `cin`, `libelle`, `date_naissance`, `telephone`)

Dans `fournisseur`, `date_naissance` et `genre` sont ceux du gérant.

Résultat :

- PostgreSQL, base `pretraitement_dedup`, `pretraitement` (`id`, `id_original`, `source`, `nom_complet`, `type_fournisseur`, `societe`, `categorie`, `date_naissance`, `lieu_naissance`, `genre`, `cin`, `nif`, `stat`, `telephone`)

`source` vaut `M`, `P` ou `E`. `id_original` est l'identifiant dans la source (numéro de ligne pour Excel). Les adresses ne sont pas reprises.

## Règles

- Texte : majuscules, sans accents, lettres et chiffres seulement
- `cin`, `nif`, `stat` : chiffres seulement
- Téléphone : 10 chiffres, commence par `0`
- Genre : `M` ou `F`
- Date : type `DATE` ; une date illisible arrête tout, rien n'est inséré
- `type_fournisseur` : `0` société, `1` personne
  - MySQL : toujours `0`
  - PostgreSQL : toujours `1`
  - Excel : `0` si `nif` et `stat` sont remplis, sinon `1`
- `id` : clé primaire technique, générée par PostgreSQL, sans lien avec `cin`, `nif` ou `stat`

Limites connues de la règle Excel (103 erreurs sur 260 lignes, d'après `donnees/verite_terrain.csv`) :

- un particulier qui a un `nif` et un `stat` est classé en société (91 lignes)
- une société à qui il manque le `nif` ou le `stat` est classée en personne (12 lignes)

## Lancer

La première fois :

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
```

Remplir les mots de passe dans `.env`, puis :

```bash
./init.sh
.venv/bin/python main.py
```

`init.sh` démarre les bases et recharge les données : il remet les tables à zéro.
