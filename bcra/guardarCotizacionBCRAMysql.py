#!/usr/bin/env python3

from bcra.obtenerCotizacionBCRA import obtenerCotizacionBCRA
from configMysql import obtenerConexionMysql


def guardarCotizacionBCRAMysql(cotizacion):
    with obtenerConexionMysql() as conexion:
        with conexion.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO bcracotizaciones
                (
                    fecha,
                    codigomoneda,
                    descripcion,
                    tipocotizacion,
                    fechaconsulta
                )
                VALUES (%s, %s, %s, %s, current_timestamp(3))
                ON DUPLICATE KEY UPDATE
                    descripcion = VALUES(descripcion),
                    tipocotizacion = VALUES(tipocotizacion),
                    fechaconsulta = current_timestamp(3);
                """,
                (
                    cotizacion["fecha"],
                    cotizacion["codigoMoneda"],
                    cotizacion["descripcion"],
                    cotizacion["valor"]
                )
            )

        conexion.commit()


def main():
    cotizacion = obtenerCotizacionBCRA()
    guardarCotizacionBCRAMysql(cotizacion)

    print("Cotización del BCRA guardada en MySQL")
    print(f"Fecha: {cotizacion['fecha']}")
    print(f"Moneda: {cotizacion['descripcion']}")
    print(f"Valor: ${cotizacion['valor']:,.2f}")


if __name__ == "__main__":
    main()