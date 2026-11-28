
"""
CHILE OFERTAS
Detector inicial de productos de Mercado Libre Chile.
"""

import requests
from datetime import datetime

API_URL = "https://api.mercadolibre.com/sites/MLC/search"

def buscar_ofertas(consulta="notebook", limite=10):
    parametros = {
        "q": consulta,
        "limit": limite,
        "sort": "price_asc"
    }

    respuesta = requests.get(
        API_URL,
        params=parametros,
        timeout=20
    )
    respuesta.raise_for_status()

    datos = respuesta.json()

    productos = []

    for item in datos.get("results", []):
        productos.append({
            "id": item.get("id"),
            "nombre": item.get("title"),
            "precio": item.get("price"),
            "moneda": item.get("currency_id"),
            "imagen": item.get("thumbnail"),
            "enlace": item.get("permalink"),
            "vendedor": item.get("seller", {}).get("id"),
            "fecha_busqueda": datetime.now().isoformat()
        })

    return productos


if __name__ == "__main__":
    try:
        resultados = buscar_ofertas()

        print(f"Productos encontrados: {len(resultados)}")

        for producto in resultados:
            print("---------------------------")
            print(producto["nombre"])
            print("Precio:", producto["precio"])
            print("Enlace:", producto["enlace"])

    except requests.RequestException as error:
        print("Error consultando Mercado Libre:", error)
