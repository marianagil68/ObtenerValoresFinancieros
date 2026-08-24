#!/usr/bin/env python3

import requests


URL = "https://api.bcra.gob.ar/estadisticascambiarias/v1.0/Cotizaciones"


def obtenerCotizacionBCRA():
    respuesta = requests.get(URL, timeout=30)
    respuesta.raise_for_status()

    datos = respuesta.json()
    resultado = datos.get("results")

    if not resultado:
        raise ValueError("El BCRA no devolvió resultados.")

    fecha = resultado.get("fecha")
    monedas = resultado.get("detalle", [])

    for moneda in monedas:
        if moneda.get("codigoMoneda") == "USD":
            return {
                "fecha": fecha,
                "codigoMoneda": moneda["codigoMoneda"],
                "descripcion": moneda["descripcion"],
                "valor": moneda["tipoCotizacion"]
            }

    raise ValueError("No se encontró la cotización USD en la respuesta del BCRA.")


def main():
    cotizacion = obtenerCotizacionBCRA()

    print("Cotización obtenida correctamente")
    print(f"Fecha: {cotizacion['fecha']}")
    print(f"Moneda: {cotizacion['descripcion']}")
    print(f"Valor: ${cotizacion['valor']:,.2f}")


if __name__ == "__main__":
    main()