"""
Genera imágenes tipo "captura de pantalla" del código y del resultado en
consola, para incrustarlas en el documento entregable. No forma parte del
análisis: es solo una herramienta de apoyo para armar el .docx.
"""

import re
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
FONT_DIR = Path("C:/Windows/Fonts")

# Paleta estilo editor oscuro (similar a VS Code)
BG = (30, 30, 30)
GUTTER_BG = (37, 37, 38)
NUM = (133, 133, 133)
TXT = (212, 212, 212)
COMMENT = (106, 153, 85)
STRING = (206, 145, 120)
KEYWORD = (86, 156, 214)
BAR = (60, 60, 60)

KEYWORDS = {
    "import", "from", "as", "def", "return", "for", "in", "if", "else",
    "elif", "lambda", "True", "False", "None", "and", "or", "not", "while",
}

mono = ImageFont.truetype(str(FONT_DIR / "consola.ttf"), 19)
mono_b = ImageFont.truetype(str(FONT_DIR / "consolab.ttf"), 19)


def _color_for(token: str):
    if token in KEYWORDS:
        return KEYWORD, mono_b
    return TXT, mono


def _draw_code_line(draw, x, y, line: str):
    """Dibuja una línea con un coloreado sencillo (comentarios y strings)."""
    # Comentario completo
    stripped = line.lstrip()
    if stripped.startswith("#"):
        draw.text((x, y), line, font=mono, fill=COMMENT)
        return

    # Separar comentario al final (heurística: '#' fuera de comillas)
    code_part, comment_part = line, ""
    in_str = None
    for i, ch in enumerate(line):
        if ch in "\"'":
            in_str = None if in_str == ch else (in_str or ch)
        elif ch == "#" and in_str is None:
            code_part, comment_part = line[:i], line[i:]
            break

    cx = x
    # Tokenizar la parte de código conservando strings
    for tok in re.split(r'(\".*?\"|\'.*?\'|\W)', code_part):
        if tok == "":
            continue
        if (tok.startswith('"') and tok.endswith('"')) or (
            tok.startswith("'") and tok.endswith("'")
        ):
            color, fnt = STRING, mono
        else:
            color, fnt = _color_for(tok)
        draw.text((cx, y), tok, font=fnt, fill=color)
        cx += draw.textlength(tok, font=fnt)

    if comment_part:
        draw.text((cx, y), comment_part, font=mono, fill=COMMENT)


def render_codigo(src_path: Path, salida_prefijo: str, por_pagina: int = 42):
    lineas = src_path.read_text(encoding="utf-8").splitlines()
    paginas = [lineas[i:i + por_pagina] for i in range(0, len(lineas), por_pagina)]

    ancho_char = mono.getlength("0")
    max_len = max((len(l) for l in lineas), default=80)
    gutter = int(ancho_char * 5)
    pad = 18
    lh = 26
    ancho = int(gutter + max_len * ancho_char + pad * 2)

    archivos = []
    for p, bloque in enumerate(paginas, start=1):
        alto = lh * (len(bloque) + 1) + 46
        img = Image.new("RGB", (ancho, alto), BG)
        d = ImageDraw.Draw(img)
        # Barra de título estilo editor
        d.rectangle([0, 0, ancho, 30], fill=BAR)
        for j, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse([12 + j * 22, 9, 26 + j * 22, 23], fill=c)
        d.text((ancho / 2 - 90, 6), "pareto_ventas.py", font=mono, fill=(220, 220, 220))
        # Canaleta de números
        d.rectangle([0, 30, gutter, alto], fill=GUTTER_BG)
        base = (p - 1) * por_pagina
        for k, linea in enumerate(bloque):
            y = 40 + k * lh
            num = str(base + k + 1)
            d.text((gutter - 10 - ancho_char * len(num), y), num, font=mono, fill=NUM)
            _draw_code_line(d, gutter + 12, y, linea)
        nombre = f"{salida_prefijo}_{p}.png"
        img.save(AQUI / nombre)
        archivos.append(nombre)
    return archivos


def render_consola(salida: str = "captura_resultado.png"):
    """Ejecuta el script y dibuja su salida como una terminal."""
    res = subprocess.run(
        ["uv", "run", "python", "pareto_ventas.py"],
        cwd=AQUI, capture_output=True, text=True, encoding="utf-8",
    )
    texto = res.stdout.rstrip().splitlines()

    ancho_char = mono.getlength("0")
    max_len = max((len(l) for l in texto), default=70)
    pad = 18
    lh = 24
    ancho = int(max_len * ancho_char + pad * 2)
    alto = lh * (len(texto) + 1) + 46

    img = Image.new("RGB", (ancho, alto), (12, 12, 12))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, ancho, 30], fill=BAR)
    for j, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([12 + j * 22, 9, 26 + j * 22, 23], fill=c)
    d.text((ancho / 2 - 80, 6), "Windows PowerShell", font=mono, fill=(220, 220, 220))
    for k, linea in enumerate(texto):
        y = 40 + k * lh
        color = (180, 220, 255) if linea.startswith(">") else (0, 230, 118) \
            if set(linea) <= set("=- ") and linea.strip() else (225, 225, 225)
        d.text((pad, y), linea, font=mono, fill=color)
    img.save(AQUI / salida)
    return salida


if __name__ == "__main__":
    codigo = render_codigo(AQUI / "pareto_ventas.py", "captura_codigo")
    consola = render_consola()
    print("Capturas generadas:", codigo, consola)
