

"""Actividad 5.2
"""

import json
import sys


def load_json(path: str):
    """Carga y regresa el contenido de un archivo JSON."""
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def build_price_map(catalogue):
    """Convierte la lista del catálogo a un diccionario: {titulo: precio}."""
    price_map = {}
    for item in catalogue:
        title = item.get("title")
        price = item.get("price")
        price_map[title] = float(price)
    return price_map


def compute_total(price_map, sales):
    """Suma el costo total de las ventas."""
    total = 0.0
    for sale in sales:
        product = sale.get("Product")
        quantity = float(sale.get("Quantity"))
        total += price_map[product] * quantity
    return total


def write_results(total: float):
    """Imprime en consola y escribe el resultado en SalesResults.txt."""
    output = f"TOTAL\n{total:.2f}\n"
    print(output, end="")

    with open("SalesResults.txt", "w", encoding="utf-8") as file:
        file.write(output)


def main(argv):
    """Punto de entrada del programa."""
    if len(argv) != 3:
        print(
            "Usage: python computeSales.py priceCatalogue.json salesRecord.json",
            file=sys.stderr,
        )
        return 1

    catalogue_path = argv[1]
    sales_path = argv[2]

    catalogue = load_json(catalogue_path)
    sales = load_json(sales_path)

    price_map = build_price_map(catalogue)
    total = compute_total(price_map, sales)

    write_results(total)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))