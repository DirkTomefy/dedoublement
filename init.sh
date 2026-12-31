#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"

SOURCE=pipeline_dedup
RESULTAT=pretraitement_dedup

postgres() {
    podman exec -i tomefy-SIG psql -q -U postgres -v ON_ERROR_STOP=1 "$@"
}

charger() {
    postgres -Atc "SELECT 1 FROM pg_database WHERE datname = '$1'" | grep -q 1 || postgres -c "CREATE DATABASE $1"
    postgres -d "$1" < "$2" >/dev/null
}

attendre() {
    for _ in {1..60}; do
        "$@" >/dev/null 2>&1 && return
        sleep 1
    done
    echo "Base injoignable : $*" >&2
    exit 1
}

tomefy-sql-start
tomefy-SIG-start
attendre tomefy-sql-root -e "SELECT 1"
attendre postgres -c "SELECT 1"

tomefy-sql-root < donnees/mysql_fournisseur.sql

charger "$SOURCE" donnees/postgres_personne.sql
charger "$RESULTAT" schema.sql

echo "Bases $SOURCE et $RESULTAT prêtes"
