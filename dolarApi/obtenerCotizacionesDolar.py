#!/usr/bin/env python3

import requests


URL = "https://dolarapi.com/v1/dolares"


def obtenerCotizacionesDolar():
    respuesta = requests.get(URL, timeout=30)
    respuesta.raise_for_status()

    cotizaciones = respuesta.json()

    if not isinstance(cotizaciones, list):
        raise ValueError(
            "DolarAPI no devolvió una lista de cotizaciones."
        )

    if not cotizaciones:
        raise ValueError(
            "DolarAPI devolvió una lista vacía."
        )

    return cotizaciones


def main():
    cotizaciones = obtenerCotizacionesDolar()

    print(f"Cotizaciones obtenidas: {len(cotizaciones)}")

    for cotizacion in cotizaciones:
        print()
        print(f"Tipo: {cotizacion['nombre']}")
        print(f"Casa: {cotizacion['casa']}")
        print(f"Compra: ${cotizacion['compra']}")
        print(f"Venta: ${cotizacion['venta']}")
        print(
            "Actualización: "
            f"{cotizacion['fechaActualizacion']}"
        )


if __name__ == "__main__":
    main()