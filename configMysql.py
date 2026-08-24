#!/usr/bin/env python3

import os

import pymysql
from dotenv import load_dotenv


load_dotenv()


def obtenerConexionMysql():
    variables = [
        "MYSQLHOST",
        "MYSQLPORT",
        "MYSQLDATABASE",
        "MYSQLUSER",
        "MYSQLPASSWORD"
    ]

    faltantes = [
        variable
        for variable in variables
        if not os.getenv(variable)
    ]

    if faltantes:
        raise ValueError(
            f"Faltan variables MySQL: {', '.join(faltantes)}"
        )

    return pymysql.connect(
        host=os.getenv("MYSQLHOST"),
        port=int(os.getenv("MYSQLPORT")),
        database=os.getenv("MYSQLDATABASE"),
        user=os.getenv("MYSQLUSER"),
        password=os.getenv("MYSQLPASSWORD"),
        charset="utf8mb4",
        autocommit=False,
        init_command="SET time_zone = '+00:00'"
    )


def probarConexionMysql():
    with obtenerConexionMysql() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                """
                SELECT
                    DATABASE(),
                    CURRENT_USER(),
                    @@session.time_zone;
                """
            )

            base, usuario, zonahoraria = cursor.fetchone()

    print("Conexión MySQL realizada correctamente")
    print(f"Base: {base}")
    print(f"Usuario: {usuario}")
    print(f"Zona horaria: {zonahoraria}")


if __name__ == "__main__":
    probarConexionMysql()