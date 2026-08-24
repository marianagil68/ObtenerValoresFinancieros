#!/usr/bin/env python3

from datetime import datetime

from configPg import obtenerConexionPg
from dolarApi.obtenerCotizacionesDolar import obtenerCotizacionesDolar


def convertirFecha(fecha):
    return datetime.fromisoformat(
        fecha.replace("Z", "+00:00")
    )


def guardarCotizacionesDolar(cotizaciones):
    with obtenerConexionPg() as conexion:
        with conexion.cursor() as cursor:
            for cotizacion in cotizaciones:
                fechaActualizacion = convertirFecha(
                    cotizacion["fechaActualizacion"]
                )

                cursor.execute(
                    """
                    INSERT INTO dolarcotizaciones
                    (
                        moneda,
                        casa,
                        nombre,
                        compra,
                        venta,
                        fechaactualizacion,
                        fechaconsulta
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, current_timestamp)
                    ON CONFLICT (casa, fechaactualizacion)
                    DO UPDATE SET
                        moneda = EXCLUDED.moneda,
                        nombre = EXCLUDED.nombre,
                        compra = EXCLUDED.compra,
                        venta = EXCLUDED.venta,
                        fechaconsulta = current_timestamp;
                    """,
                    (
                        cotizacion["moneda"],
                        cotizacion["casa"],
                        cotizacion["nombre"],
                        cotizacion["compra"],
                        cotizacion["venta"],
                        fechaActualizacion
                    )
                )


def main():
    cotizaciones = obtenerCotizacionesDolar()
    guardarCotizacionesDolar(cotizaciones)

    print(
        f"Se procesaron correctamente "
        f"{len(cotizaciones)} cotizaciones."
    )


if __name__ == "__main__":
    main()