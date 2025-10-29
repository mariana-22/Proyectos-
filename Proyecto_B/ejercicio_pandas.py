"""
Ejercicio de pandas - `ejercicio_pandas.py`

Instrucciones (enunciado):
Usando el archivo `pandas_ejercicio.csv`, realiza las siguientes tareas y muestra los resultados por pantalla:

1) Cargar el CSV en un DataFrame y mostrar las primeras filas.
2) Añadir una columna `venta_total` = `unidades` * `precio_unitario`.
3) Calcular y mostrar el total de ventas por `producto` (suma de `venta_total`).
4) Indicar qué `producto` tuvo la mayor venta total.
5) Calcular ventas totales por `vendedor`.
6) Mostrar las ventas mensuales (por año-mes) agregadas.
7) Filtrar y mostrar las filas donde `unidades` >= 5.

Este script imprime los resultados de manera legible.
"""

import pandas as pd

CSV_PATH = "pandas_ejercicio.csv"


def main():
    try:
        df = pd.read_csv(CSV_PATH, parse_dates=["fecha"])
    except FileNotFoundError:
        print(f"Archivo no encontrado: {CSV_PATH}")
        return
    except Exception as e:
        print("Error al leer el CSV:", e)
        return

    print("\n=== Primeras filas ===")
    print(df.head().to_string(index=False))

    # 2) Añadir venta_total
    df["venta_total"] = df["unidades"] * df["precio_unitario"]

    print("\n=== Data con columna venta_total ===")
    print(df.head().to_string(index=False))

    # 3) Total de ventas por producto
    ventas_producto = df.groupby("producto", as_index=False)["venta_total"].sum().sort_values(by="venta_total", ascending=False)
    print("\n=== Total de ventas por producto ===")
    print(ventas_producto.to_string(index=False))

    # 4) Producto con mayor venta total
    top_producto = ventas_producto.iloc[0]
    print(f"\nProducto con mayor venta total: {top_producto['producto']} (Total: {top_producto['venta_total']:.2f})")

    # 5) Ventas por vendedor
    ventas_vendedor = df.groupby("vendedor", as_index=False)["venta_total"].sum().sort_values(by="venta_total", ascending=False)
    print("\n=== Ventas por vendedor ===")
    print(ventas_vendedor.to_string(index=False))

    # 6) Ventas mensuales
    df["anio_mes"] = df["fecha"].dt.to_period("M").astype(str)
    ventas_mensuales = df.groupby("anio_mes", as_index=False)["venta_total"].sum().sort_values(by="anio_mes")
    print("\n=== Ventas por mes (YYYY-MM) ===")
    print(ventas_mensuales.to_string(index=False))

    # 7) Filtrar filas con unidades >= 5
    grandes_pedidos = df[df["unidades"] >= 5]
    print("\n=== Filas con unidades >= 5 ===")
    if grandes_pedidos.empty:
        print("No hay pedidos con unidades >= 5")
    else:
        print(grandes_pedidos.to_string(index=False))


if __name__ == "__main__":
    main()
