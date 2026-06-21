"""
TRABAJO AUTÓNOMO - Analítica de Negocios (Nivel 7A)
Tema 7: Distribuciones de Cola Larga y Ley de Pareto (Regla 80/20)
Caso real: Ventas por producto de una tienda de tecnología.

Objetivo: demostrar que una pequeña parte de los productos (≈20%)
genera la mayor parte de los ingresos (≈80%), y visualizar la
"cola larga" de productos de baja rotación.
"""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

# La consola de Windows usa cp1252 por defecto; forzamos UTF-8 para poder
# imprimir acentos y símbolos (➜) sin errores de codificación.
sys.stdout.reconfigure(encoding="utf-8")

# ----------------------------------------------------------------------
# 1. DATOS: ventas anuales de una tienda de tecnología (caso real simulado)
#    Se cargan desde un archivo CSV (ventas.csv) con las columnas
#    Producto, Unidades y Precio. Así los datos quedan separados del código
#    y se pueden editar sin tocar el script.
# ----------------------------------------------------------------------
DATOS_CSV = Path(__file__).parent / "ventas.csv"

if not DATOS_CSV.exists():
    sys.exit(f"[ERROR] No se encontró el archivo de datos: {DATOS_CSV}")

df = pd.read_csv(DATOS_CSV, encoding="utf-8")

# Validamos que el CSV tenga las columnas esperadas antes de seguir.
columnas_requeridas = {"Producto", "Unidades", "Precio"}
faltantes = columnas_requeridas - set(df.columns)
if faltantes:
    sys.exit(f"[ERROR] Faltan columnas en {DATOS_CSV.name}: {', '.join(sorted(faltantes))}")

# Forzamos tipos numéricos (por si el CSV trae valores como texto) y
# descartamos filas incompletas.
df["Unidades"] = pd.to_numeric(df["Unidades"], errors="coerce")
df["Precio"] = pd.to_numeric(df["Precio"], errors="coerce")
df = df.dropna(subset=["Unidades", "Precio"]).reset_index(drop=True)

df["Ingreso"] = df["Unidades"] * df["Precio"]

# ----------------------------------------------------------------------
# 2. ANÁLISIS DE PARETO: ordenar por ingreso y calcular el % acumulado
# ----------------------------------------------------------------------
df = df.sort_values("Ingreso", ascending=False).reset_index(drop=True)

ingreso_total = df["Ingreso"].sum()
df["% Ingreso"] = df["Ingreso"] / ingreso_total * 100
df["% Acumulado"] = df["% Ingreso"].cumsum()
df["% Productos Acum"] = (df.index + 1) / len(df) * 100

# ¿Cuántos productos hacen el 80% de los ingresos?
productos_80 = (df["% Acumulado"] <= 80).sum() + 1  # +1: el que cruza el 80%
pct_productos_80 = productos_80 / len(df) * 100
pct_ingreso_de_ese_grupo = df["% Acumulado"].iloc[productos_80 - 1]

# ----------------------------------------------------------------------
# 3. RESULTADOS EN CONSOLA
# ----------------------------------------------------------------------
pd.set_option("display.float_format", lambda x: f"{x:,.1f}")
print("=" * 70)
print("  LEY DE PARETO (80/20) - VENTAS POR PRODUCTO")
print("=" * 70)
print(f"\nIngreso total anual: ${ingreso_total:,.0f}")
print(f"Total de productos:  {len(df)}\n")
print(df[["Producto", "Ingreso", "% Ingreso", "% Acumulado"]].to_string(index=False))

print("\n" + "-" * 70)
print("  HALLAZGO PRINCIPAL")
print("-" * 70)
print(f"> {productos_80} productos ({pct_productos_80:.0f}% del catálogo) "
      f"generan el {pct_ingreso_de_ese_grupo:.1f}% de los ingresos.")
print(f"> Los {len(df) - productos_80} productos restantes "
      f"({100 - pct_productos_80:.0f}% del catálogo) son la 'cola larga': "
      f"solo aportan el {100 - pct_ingreso_de_ese_grupo:.1f}%.")

productos_vitales = df["Producto"].head(productos_80).tolist()
print(f"\nProductos VITALES (foco del negocio): {', '.join(productos_vitales)}")

# ----------------------------------------------------------------------
# 4. GRÁFICO DE PARETO (barras = ingreso, línea = % acumulado)
# ----------------------------------------------------------------------
fig, ax1 = plt.subplots(figsize=(12, 6))

ax1.bar(df["Producto"], df["Ingreso"], color="#2E86C1", label="Ingreso por producto")
ax1.set_ylabel("Ingreso ($)", color="#2E86C1", fontsize=11)
ax1.tick_params(axis="y", labelcolor="#2E86C1")
ax1.set_xticklabels(df["Producto"], rotation=75, ha="right", fontsize=8)

ax2 = ax1.twinx()
ax2.plot(df["Producto"], df["% Acumulado"], color="#E74C3C",
         marker="o", linewidth=2, label="% Acumulado")
ax2.yaxis.set_major_formatter(PercentFormatter())
ax2.set_ylabel("% Acumulado de ingresos", color="#E74C3C", fontsize=11)
ax2.tick_params(axis="y", labelcolor="#E74C3C")
ax2.set_ylim(0, 105)

# Línea de referencia del 80%
ax2.axhline(80, color="gray", linestyle="--", linewidth=1)
ax2.text(len(df) - 1, 82, "80%", color="gray", ha="right", fontsize=10)
# Línea vertical que marca los productos "vitales"
ax1.axvline(productos_80 - 0.5, color="green", linestyle=":", linewidth=2)
ax1.text(productos_80 - 0.4, ingreso_total * 0.18,
         f"{productos_80} productos\n= {pct_ingreso_de_ese_grupo:.0f}% ingresos",
         color="green", fontsize=9, fontweight="bold")

plt.title("Diagrama de Pareto: Ingresos por producto (Regla 80/20)",
          fontsize=13, fontweight="bold")
fig.tight_layout()
plt.savefig("pareto_ventas.png", dpi=130, bbox_inches="tight")
print("\n[OK] Gráfico guardado: pareto_ventas.png")

# ----------------------------------------------------------------------
# 5. GRÁFICO DE COLA LARGA (distribución de la demanda)
# ----------------------------------------------------------------------
fig2, ax = plt.subplots(figsize=(12, 5))
colores = ["#27AE60" if i < productos_80 else "#BDC3C7" for i in range(len(df))]
ax.bar(df["Producto"], df["Ingreso"], color=colores)
ax.set_ylabel("Ingreso ($)", fontsize=11)
ax.set_xticklabels(df["Producto"], rotation=75, ha="right", fontsize=8)
ax.set_title("Distribución de Cola Larga: pocos productos 'cabeza' (verde) "
             "vs. muchos de 'cola' (gris)", fontsize=12, fontweight="bold")
fig2.tight_layout()
plt.savefig("cola_larga.png", dpi=130, bbox_inches="tight")
print("[OK] Gráfico guardado: cola_larga.png")
