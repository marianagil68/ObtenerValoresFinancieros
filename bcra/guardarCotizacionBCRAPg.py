#!/usr/bin/env python3

from bcra.obtenerCotizacionBCRA import obtenerCotizacionBCRA
from configPg import obtenerConexionPg


def guardarCotizacionBCRA(cotizacion):
    with obtenerConexionPg() as conexion:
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
                VALUES (%s, %s, %s, %s, current_timestamp)
                ON CONFLICT (fecha, codigomoneda)
                DO UPDATE SET
                    descripcion = EXCLUDED.descripcion,
                    tipocotizacion = EXCLUDED.tipocotizacion,
                    fechaconsulta = current_timestamp;
                """,
                (
                    cotizacion["fecha"],
                    cotizacion["codigoMoneda"],
                    cotizacion["descripcion"],
                    cotizacion["valor"]
                )
            )


def main():
    cotizacion = obtenerCotizacionBCRA()
    guardarCotizacionBCRA(cotizacion)

    print("Cotización del BCRA guardada correctamente")
    print(f"Fecha: {cotizacion['fecha']}")
    print(f"Moneda: {cotizacion['descripcion']}")
    print(f"Valor: ${cotizacion['valor']:,.2f}")


if __name__ == "__main__":
    main()