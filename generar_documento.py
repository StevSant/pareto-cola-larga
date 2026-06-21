"""
Arma el documento entregable (.docx) del Tema 7: Ley de Pareto y Cola Larga.
Incrusta las capturas del código, del resultado y los gráficos generados.
"""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor

AQUI = Path(__file__).parent
ANCHO = Inches(6.3)


def p(doc, texto, size=11, bold=False, italic=False, align=None, color=None,
      space_after=8):
    par = doc.add_paragraph()
    run = par.add_run(texto)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)
    if align:
        par.alignment = align
    par.paragraph_format.space_after = Pt(space_after)
    return par


def imagen(doc, nombre, ancho=ANCHO):
    ruta = AQUI / nombre
    if ruta.exists():
        par = doc.add_paragraph()
        par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.add_run().add_picture(str(ruta), width=ancho)


def caption(doc, texto):
    p(doc, texto, size=9, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER,
      color=(110, 110, 110), space_after=14)


doc = Document()
estilo = doc.styles["Normal"]
estilo.font.name = "Calibri"
estilo.font.size = Pt(11)

# ----------------------------------------------------------------------
# Portada
# ----------------------------------------------------------------------
p(doc, "UNIVERSIDAD LAICA ELOY ALFARO DE MANABÍ", size=13, bold=True,
  align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
p(doc, "Facultad de Ciencias Informáticas", size=11,
  align=WD_ALIGN_PARAGRAPH.CENTER, space_after=18)

p(doc, "TRABAJO AUTÓNOMO", size=16, bold=True,
  align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
p(doc, "Tema 7: Distribuciones de Cola Larga y Ley de Pareto (Regla 80/20)",
  size=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)

p(doc, "Asignatura:  Analítica de Negocios", space_after=4)
p(doc, "Nivel:  7.º A", space_after=4)
p(doc, "Docente:  Ing. Carlos Manosalva", space_after=4)
p(doc, "Fecha:  18 de junio de 2026", space_after=12)

p(doc, "Integrantes del grupo:", bold=True, space_after=4)
p(doc, "Bryan Menoscal", space_after=2)
p(doc, "Luis Figueroa", space_after=2)
p(doc, "Carlos Chile", space_after=2)

doc.add_page_break()

# ----------------------------------------------------------------------
# 1. Introducción
# ----------------------------------------------------------------------
p(doc, "1. De qué trata la medida", size=14, bold=True, space_after=6)
p(doc,
  "La Ley de Pareto, más conocida como la regla 80/20, parte de una "
  "observación bastante repetida en la práctica: la mayor parte de los "
  "resultados suele venir de una porción pequeña de las causas. El nombre "
  "viene de Vilfredo Pareto, que a inicios del siglo XX notó que cerca del "
  "80 % de la tierra en Italia pertenecía a un 20 % de la población. Con el "
  "tiempo se vio que el patrón aparece en muchísimos contextos, y las ventas "
  "de una empresa son uno de los más claros.")
p(doc,
  "Muy ligada a esta idea está la distribución de cola larga. Si ordenamos "
  "los productos de mayor a menor según lo que venden, aparecen unos pocos "
  "que concentran casi todo (la cabeza) y una larga lista de productos que "
  "venden poco cada uno (la cola). Esa cola es larga porque tiene muchos "
  "elementos, aunque individualmente pesen poco. Negocios como Amazon o "
  "Netflix viven justamente de saber aprovechar esa cola.")

# ----------------------------------------------------------------------
# 2. El caso
# ----------------------------------------------------------------------
p(doc, "2. El caso que elegimos", size=14, bold=True, space_after=6)
p(doc,
  "Para que el ejercicio se entendiera mejor decidimos trabajar con las "
  "ventas anuales de una tienda de tecnología que maneja 20 productos, desde "
  "smartphones y laptops hasta accesorios baratos como cables o mousepads. "
  "De cada producto tenemos las unidades vendidas y el precio unitario, y con "
  "esos dos datos calculamos el ingreso (unidades por precio), que es lo que "
  "realmente nos interesa analizar.")
p(doc,
  "Un detalle que nos pareció interesante es que los accesorios baratos se "
  "venden por montones, pero dejan muy poco dinero. En cambio los equipos "
  "caros se venden en pocas unidades y aun así sostienen casi toda la "
  "facturación. Esa es exactamente la situación donde Pareto se nota.")

# ----------------------------------------------------------------------
# 3. Herramienta
# ----------------------------------------------------------------------
p(doc, "3. Cómo lo resolvimos", size=14, bold=True, space_after=6)
p(doc,
  "Usamos Python con las librerías pandas (para manejar la tabla de datos), "
  "numpy y matplotlib (para los gráficos). La idea del código es sencilla: "
  "ordenar los productos por ingreso de mayor a menor, calcular qué "
  "porcentaje aporta cada uno y luego ir sumando ese porcentaje de forma "
  "acumulada. Cuando esa suma llega al 80 %, ya sabemos cuántos productos "
  "hicieron falta para llegar ahí.")
p(doc,
  "Los datos de las ventas los guardamos en un archivo aparte llamado "
  "ventas.csv, con las columnas Producto, Unidades y Precio. Lo hicimos así "
  "para no mezclar los datos con el código: si mañana cambian las ventas, "
  "basta con editar ese archivo y volver a ejecutar, sin tocar el programa.")

# ----------------------------------------------------------------------
# 4. Código
# ----------------------------------------------------------------------
p(doc, "4. Código", size=14, bold=True, space_after=6)
p(doc, "A continuación están las capturas del programa completo:")
for i in range(1, 5):
    imagen(doc, f"captura_codigo_{i}.png")
caption(doc, "Código fuente del archivo pareto_ventas.py")

# ----------------------------------------------------------------------
# 5. Resultado en consola
# ----------------------------------------------------------------------
p(doc, "5. Resultado en consola", size=14, bold=True, space_after=6)
p(doc, "Al ejecutar el programa, esto es lo que devuelve:")
imagen(doc, "captura_resultado.png")
caption(doc, "Salida del programa: tabla de ingresos y hallazgo principal")

# ----------------------------------------------------------------------
# 6. Gráficos
# ----------------------------------------------------------------------
p(doc, "6. Gráficos generados", size=14, bold=True, space_after=6)
p(doc,
  "El primer gráfico es un diagrama de Pareto. Las barras azules muestran el "
  "ingreso de cada producto ordenado de mayor a menor, y la línea roja es el "
  "porcentaje acumulado. La línea punteada marca el 80 %, que es donde "
  "queremos ver cuántos productos caben por debajo.")
imagen(doc, "pareto_ventas.png")
caption(doc, "Diagrama de Pareto de los ingresos por producto")
p(doc,
  "El segundo gráfico muestra lo mismo pero pintando de verde los productos "
  "que forman la cabeza (los vitales) y de gris la cola larga. Así se ve a "
  "simple vista lo desbalanceada que está la distribución.")
imagen(doc, "cola_larga.png")
caption(doc, "Cabeza (verde) frente a la cola larga (gris)")

# ----------------------------------------------------------------------
# 7. Análisis
# ----------------------------------------------------------------------
p(doc, "7. Qué encontramos", size=14, bold=True, space_after=6)
p(doc,
  "El ingreso total anual fue de 816.010 dólares repartidos entre los 20 "
  "productos. Al revisar el porcentaje acumulado vimos que 7 productos, que "
  "son apenas el 35 % del catálogo, generan el 81,2 % de los ingresos. Los "
  "13 productos restantes, que son la mayoría, apenas aportan el 18,8 %.")
p(doc,
  "Vale aclarar que no salió un 20/80 exacto sino más bien un 35/81, y eso "
  "está bien. La regla 80/20 es una aproximación, no una fórmula exacta; lo "
  "importante es el patrón de fondo, que sí se cumple con claridad: una "
  "minoría de productos concentra casi todo el dinero.")

# ----------------------------------------------------------------------
# 8. Resumen / utilidad para el negocio
# ----------------------------------------------------------------------
p(doc, "8. En qué ayuda para la toma de decisiones", size=14, bold=True,
  space_after=6)
p(doc,
  "Lo más útil de esta medida es que ayuda a priorizar. Una tienda no puede "
  "ponerle la misma atención a 20 productos al mismo tiempo, y Pareto le dice "
  "con datos cuáles son los que de verdad mueven el negocio. En nuestro caso "
  "esos serían el smartphone premium, la laptop gamer y el smartphone de gama "
  "media, entre otros pocos.")
p(doc,
  "A partir de ahí salen varias decisiones concretas. En inventario conviene "
  "no quedarse nunca sin stock de esos productos clave, porque son los que "
  "sostienen la caja. En marketing tiene más sentido concentrar la publicidad "
  "en ese grupo que repartirla por igual en todo el catálogo. Y al negociar "
  "con proveedores, un buen descuento en los productos vitales pesa mucho más "
  "en la utilidad final.")
p(doc,
  "Con la cola larga la decisión es distinta. No siempre hay que eliminar los "
  "productos que venden poco, porque juntos llenan el catálogo y atraen "
  "clientes que después compran otras cosas. Lo razonable es vigilarlos: si "
  "alguno empieza a crecer rápido, puede convertirse en el próximo producto "
  "estrella. En resumen, esta medida convierte una lista larga de productos "
  "en una decisión clara sobre dónde poner el esfuerzo y el dinero.")

salida = AQUI / "Tema7_Pareto_ColaLarga.docx"
doc.save(str(salida))
print(f"Documento generado: {salida.name}")
