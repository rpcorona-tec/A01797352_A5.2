"""Actividad 5.2 - computeSales.

Este programa:
- Se invoca desde línea de comandos y recibe 2 archivos JSON:
  1) Un catálogo de productos con campos "title" y "price".
  2) Un registro de ventas con campos "SALE_ID", "Product" y "Quantity".
- Calcula el total por SALE_ID y un gran total.
- Reporta errores sin detener la ejecución.
- Muestra el tiempo de ejecución.

Salida:
- Imprime resultados en consola.
- Escribe resultados en el archivo SalesResults.txt.
"""

# pylint: disable=invalid-name

import json
import sys
import time

from typing import Any, Dict, List, Tuple


OUTPUT_FILE = "SalesResults.txt"


def load_json(path: str) -> Any:
    """Carga y regresa el contenido de un archivo JSON."""
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def build_price_map(catalogue: List[Dict[str, Any]]) -> Dict[str, float]:
    """Convierte la lista del catálogo a un diccionario: {title: price}."""
    price_map: Dict[str, float] = {}
    for item in catalogue:
        title = item.get("title")
        price = item.get("price")
        # Requerimiento mínimo: asumimos datos correctos.
        # Si viene algo raro, Python lanzará excepción (se valida en ventas).
        price_map[title] = float(price)
    return price_map


def compute_totals_by_sale_id(
    price_map: Dict[str, float],
    sales: List[Dict[str, Any]],
) -> Tuple[Dict[int, float], float, List[str]]:
    """Calcula el total por SALE_ID y el total general.

    Req3:
    - Si hay datos inválidos, mostramos el error en consola y continuamos.

    Returns:
        (totals_by_sale_id, grand_total, errors)
    """
    totals_by_sale_id: Dict[int, float] = {}
    grand_total = 0.0
    errors: List[str] = []

    for index, sale in enumerate(sales, start=1):
        try:
            sale_id = sale.get("SALE_ID")
            product = sale.get("Product")
            quantity = float(sale.get("Quantity"))

            if sale_id is None:
                raise ValueError("Missing SALE_ID")

            if not product:
                raise ValueError("Missing Product")

            if product not in price_map:
                raise KeyError(product)

            line_total = price_map[product] * quantity
            grand_total += line_total

            if sale_id not in totals_by_sale_id:
                totals_by_sale_id[sale_id] = 0.0
            totals_by_sale_id[sale_id] += line_total

        except (TypeError, ValueError) as exc:
            message = f"Venta inválida en índice {index}: {exc}"
            print(message, file=sys.stderr)
            errors.append(message)
            continue
        except KeyError as exc:
            message = (
                "Producto desconocido (no encontrado en catálogo) "
                f"en índice {index}: {exc}"
            )
            print(message, file=sys.stderr)
            errors.append(message)
            continue

    return totals_by_sale_id, grand_total, errors


def write_results(
    totals_by_sale_id: Dict[int, float],
    grand_total: float,
    errors: List[str],
    elapsed_seconds: float,
) -> None:
    """Imprime en consola y escribe el resultado en SalesResults.txt."""
    lines: List[str] = []

    if errors:
        lines.append("Errores:")
        lines.extend(errors)
        lines.append("")

    lines.append("Totales por SALE_ID")

    for sale_id in sorted(totals_by_sale_id):
        lines.append(
            f"Total de Venta [{sale_id}]: {totals_by_sale_id[sale_id]:.2f}"
        )

    lines.append("")
    lines.append("Gran total:")
    lines.append(f"{grand_total:.2f}")

    lines.append("")
    lines.append("Tiempo de ejecución (segundos):")
    lines.append(f"{elapsed_seconds:.6f}")

    output = "\n".join(lines) + "\n"

    print(output, end="")
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(output)


def main(argv: List[str]) -> int:
    """Punto de entrada del programa."""
    if len(argv) != 3:
        print(
            (
                "Usage: python computeSales.py "
                "priceCatalogue.json salesRecord.json"
            ),
            file=sys.stderr,
        )
        return 1

    catalogue_path = argv[1]
    sales_path = argv[2]

    start_time = time.perf_counter()

    catalogue = load_json(catalogue_path)
    sales = load_json(sales_path)

    price_map = build_price_map(catalogue)
    totals_by_sale_id, grand_total, errors = compute_totals_by_sale_id(
        price_map,
        sales,
    )

    elapsed_seconds = time.perf_counter() - start_time

    write_results(totals_by_sale_id, grand_total, errors, elapsed_seconds)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
