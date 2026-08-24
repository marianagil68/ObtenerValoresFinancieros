#!/usr/bin/env python3

import os

import psycopg
from dotenv import load_dotenv


load_dotenv()


def obtenerConexionPg():
    variables = [
        "PGHOST",
        "PGPORT",
        "PGDATABASE",
        "PGUSER",
        "PGPASSWORD"
    ]

    faltantes = [
        variable
        for variable in variables
        if not os.getenv(variable)
    ]

    if faltantes:
        raise ValueError(
            f"Faltan variables PostgreSQL: {', '.join(faltantes)}"
        )

    return psycopg.connect(
        host=os.getenv("PGHOST"),
        port=os.getenv("PGPORT"),
        dbname=os.getenv("PGDATABASE"),
        user=os.getenv("PGUSER"),
        password=os.getenv("PGPASSWORD")
    )


def probarConexionPg():
    with obtenerConexionPg() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    current_database(),
                    current_user,
                    current_setting('TimeZone');
                """
            )

            base, usuario, zonahoraria = cursor.fetchone()

    print("Conexión PostgreSQL realizada correctamente")
    print(f"Base: {base}")
    print(f"Usuario: {usuario}")
    print(f"Zona horaria: {zonahoraria}")


if __name__ == "__main__":
    probarConexionPg()