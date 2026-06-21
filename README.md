# Tema 7 — Distribuciones de Cola Larga y Ley de Pareto (Regla 80/20)

**Materia:** Analítica de Negocios · **Nivel:** 7A
**Trabajo Autónomo — Medidas Estadísticas**

Esta guía explica **paso a paso** cómo demostrar la **Ley de Pareto (regla 80/20)** y
la **distribución de cola larga** usando un caso real de ventas. Cualquier persona del
grupo puede seguir estos pasos para reproducir el ejercicio y entender la exposición.

---

## 1. ¿Qué vamos a demostrar? (la idea en una frase)

> **La Ley de Pareto dice que "pocas causas producen la mayoría de los efectos".**
> En ventas: **una pequeña parte de los productos (≈20%) genera la mayor parte de los ingresos (≈80%)**.

Los demás productos —muchos, pero de bajo aporte— forman la **cola larga**:
individualmente venden poco, pero juntos llenan el catálogo.

| Concepto | Qué significa en el negocio |
|---|---|
| **Cabeza (Pareto)** | Los pocos productos "vitales" que sostienen el ingreso. |
| **Cola larga** | Los muchos productos de baja rotación. |
| **Regla 80/20** | Aproximadamente el 80% del resultado viene del 20% de las causas. |

---

## 2. Caso real elegido

Tienda de tecnología con **20 productos**. De cada producto conocemos:

- **Unidades vendidas** en el año.
- **Precio unitario** en dólares.
- **Ingreso = Unidades × Precio** (esto es lo que vamos a analizar).

> 💡 Los accesorios baratos (cable HDMI, mousepad) venden **muchísimas unidades**,
> pero su ingreso es pequeño. Los smartphones y laptops venden **pocas unidades**
> pero aportan la mayor parte del dinero. Justo lo que Pareto predice.

---

## 3. Requisitos previos

- **Python 3.13+**
- **[uv](https://docs.astral.sh/uv/)** como gestor de paquetes (más rápido que pip).

Librerías usadas: `pandas` (datos), `numpy` (cálculo), `matplotlib` (gráficos).
Ya están declaradas en `pyproject.toml`, no hay que instalarlas a mano.

---

## 4. Paso a paso para ejecutarlo

### Paso 1 — Abrir la carpeta del proyecto

```bash
cd "Medidas estadisticas/Pareto_ColaLarga"
```

### Paso 2 — Instalar dependencias (una sola vez)

```bash
uv sync
```

`uv` lee `pyproject.toml`, crea el entorno virtual `.venv` y descarga
pandas, numpy y matplotlib automáticamente.

### Paso 3 — Ejecutar el análisis

```bash
uv run python pareto_ventas.py
```

Esto imprime la tabla en consola y **genera dos imágenes**:
`pareto_ventas.png` y `cola_larga.png`.

---

## 5. Explicación del código (bloque por bloque)

El archivo es `pareto_ventas.py`. Se divide en 5 partes:

### 5.1 — Los datos

Los datos viven en un archivo aparte, **`ventas.csv`**, con tres columnas:
`Producto`, `Unidades`, `Precio`. El script los carga y valida así:

```python
DATOS_CSV = Path(__file__).parent / "ventas.csv"
df = pd.read_csv(DATOS_CSV, encoding="utf-8")
df["Ingreso"] = df["Unidades"] * df["Precio"]
```

Separar los datos del código permite **editar las ventas sin tocar el script**:
basta con abrir `ventas.csv` (en Excel o cualquier editor), cambiar las filas y
volver a ejecutar. Luego calculamos el **ingreso** de cada producto.

### 5.2 — El cálculo de Pareto (el corazón del ejercicio)

```python
df = df.sort_values("Ingreso", ascending=False).reset_index(drop=True)  # de mayor a menor

ingreso_total   = df["Ingreso"].sum()
df["% Ingreso"]   = df["Ingreso"] / ingreso_total * 100   # cuánto aporta cada uno
df["% Acumulado"] = df["% Ingreso"].cumsum()              # suma acumulada
```

1. **Ordenamos** los productos del que más ingreso genera al que menos.
2. Calculamos **qué porcentaje** del ingreso total aporta cada producto.
3. El **porcentaje acumulado** (`.cumsum()`) nos dice: "con los primeros N productos
   ya llevo X% del ingreso". **Aquí se ve el 80/20.**

### 5.3 — ¿Cuántos productos hacen el 80%?

```python
productos_80 = (df["% Acumulado"] <= 80).sum() + 1
```

Contamos cuántos productos hacen falta para cruzar el 80% del ingreso acumulado.

### 5.4 — Gráfico de Pareto

Barras azules = ingreso de cada producto (de mayor a menor) +
línea roja = % acumulado. Una línea punteada marca el **80%**.

### 5.5 — Gráfico de cola larga

Las mismas barras, pero pintando de **verde la "cabeza"** (productos vitales)
y de **gris la "cola larga"** (muchos productos de bajo aporte).

---

## 6. Resultado obtenido

Salida real del programa:

```
Ingreso total anual: $816,010
Total de productos:  20

➜ 7 productos (35% del catálogo) generan el 81.2% de los ingresos.
➜ Los 13 productos restantes (65% del catálogo) son la 'cola larga':
  solo aportan el 18.8%.

Productos VITALES: Smartphone Premium, Laptop Gamer, Smartphone Gama Media,
Monitor 27", Audífonos Bluetooth, Tarjeta de Video, Disco SSD 1TB
```

> **Lectura del resultado:** No salió un 20/80 exacto (salió 35/81), y eso es
> **normal y honesto**: la regla 80/20 es una aproximación, no una ley matemática
> exacta. Lo importante es el **patrón**: una minoría de productos concentra la
> gran mayoría del ingreso.

### Imágenes generadas

| Archivo | Qué muestra |
|---|---|
| `pareto_ventas.png` | Diagrama de Pareto (barras de ingreso + curva acumulada + línea del 80%). |
| `cola_larga.png` | Cabeza (verde) vs. cola larga (gris). |

---

## 7. Equivalente en Power BI (DAX)

El mismo análisis se puede hacer en Power BI con una medida de **% acumulado**:

```DAX
Ingreso = SUM(Ventas[Unidades]) * SUM(Ventas[Precio])

% Acumulado Ingreso =
VAR IngresoTotal =
    CALCULATE( [Ingreso], ALL(Ventas[Producto]) )
VAR IngresoAcumulado =
    CALCULATE(
        [Ingreso],
        FILTER(
            ALL(Ventas[Producto]),
            [Ingreso] >= MIN(Ventas[Ingreso])   -- ordena por ingreso desc.
        )
    )
RETURN
    DIVIDE( IngresoAcumulado, IngresoTotal )
```

Luego se usa un **gráfico de Pareto** (combinado de columnas + línea) y se aplica
ordenamiento descendente por ingreso. El resultado visual es idéntico al de Python.

---

## 8. ¿En qué ayuda para la toma de decisiones?

La Ley de Pareto y la cola larga sirven para **enfocar recursos donde más rinden**:

1. **Inventario y compras:** asegurar stock de los productos "cabeza" (nunca quedarse
   sin el Smartphone Premium o la Laptop Gamer). Son los que sostienen la caja.
2. **Marketing:** concentrar publicidad y promociones en el 20% vital en vez de
   gastar parejo en todo el catálogo.
3. **Negociación con proveedores:** los descuentos en los productos cabeza tienen
   mucho más impacto en la utilidad.
4. **Decisión sobre la cola larga:** evaluar si conviene mantener productos de muy
   bajo aporte, o si la cola larga (sumada) justifica seguir ofreciéndola para
   atraer clientes (modelo Amazon/Netflix: muchos productos de nicho que juntos
   sí mueven el negocio).
5. **Detección de oportunidades:** un producto que está en la cola pero crece rápido
   puede ser la próxima estrella.

> **Conclusión:** Pareto convierte una lista de 20 productos en una decisión clara:
> *"cuida estos 7, son el 81% de tu dinero"*. Esa priorización es el valor real de
> la medida para la analítica de negocios.

---

## 9. Estructura del proyecto

```
Pareto_ColaLarga/
├── ventas.csv           ← dataset de entrada (Producto, Unidades, Precio)
├── pareto_ventas.py     ← script principal (análisis + gráficos)
├── pareto_ventas.png    ← gráfico de Pareto (generado)
├── cola_larga.png       ← gráfico de cola larga (generado)
├── pyproject.toml       ← dependencias del proyecto
└── README.md            ← esta guía
```
