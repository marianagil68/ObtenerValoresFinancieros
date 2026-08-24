#!/usr/bin/env python3

from datetime import datetime, timezone

from configMysql import obtenerConexionMysql
from dolarApi.obtenerCotizacionesDolar import obtenerCotizacionesDolar


def convertirFechaUtc(fecha):
    fechaConZona = datetime.fromisoformat(
        fecha.replace("Z", "+00:00")
    )

    return fechaConZona.astimezone(
        timezone.utc
    ).replace(tzinfo=None)


def guardarCotizacionesDolarMysql(cotizaciones):
    with obtenerConexionMysql() as conexion:
        with conexion.cursor() as cursor:
            for cotizacion in cotizaciones:
                fechaActualizacion = convertirFechaUtc(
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
                    VALUES
                    (
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        %s,
                        current_timestamp(3)
                    )
                    ON DUPLICATE KEY UPDATE
                        moneda = VALUES(moneda),
                        nombre = VALUES(nombre),
                        compra = VALUES(compra),
                        venta = VALUES(venta),
                        fechaconsulta = current_timestamp(3);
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

        conexion.commit()


def main():
    cotizaciones = obtenerCotizacionesDolar()
    guardarCotizacionesDolarMysql(cotizaciones)

    print(
        f"Se guardaron correctamente "
        f"{len(cotizaciones)} cotizaciones en MySQL."
    )


if __name__ == "__main__":
    main()