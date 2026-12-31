import os
from pathlib import Path

import psycopg
import pymysql
from dotenv import load_dotenv

RACINE = Path(__file__).resolve().parent.parent
EXCEL = RACINE / "donnees" / "excel_contribuables.xlsx"

load_dotenv(RACINE / ".env")


def connexion_mysql():
    return pymysql.connect(
        host=os.environ["MYSQL_HOST"],
        port=int(os.environ["MYSQL_PORT"]),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database=os.environ["MYSQL_DATABASE"],
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )


def connexion_postgres(base):
    return psycopg.connect(
        host=os.environ["POSTGRES_HOST"],
        port=os.environ["POSTGRES_PORT"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        dbname=os.environ[base],
        row_factory=psycopg.rows.dict_row,
    )


def connexion_personne():
    return connexion_postgres("POSTGRES_DATABASE")


def connexion_resultat():
    return connexion_postgres("POSTGRES_DATABASE_RESULTAT")
