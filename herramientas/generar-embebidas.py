"""Regenera web/assets/embebidas.js a partir de fuentes/casa.jpg y fuentes/casa-mascara.jpg.

Ese archivo solo se usa al abrir web/index.html con doble clic (file://): el navegador bloquea
las texturas WebGL de archivos locales, así que la imagen viaja embebida en base64.
Uso:  python3 herramientas/generar-embebidas.py
"""
import base64
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
datos = {
    "casa": raiz / "fuentes" / "casa.jpg",
    "mascara": raiz / "fuentes" / "casa-mascara.jpg",
}
partes = [
    f'"{clave}":"data:image/jpeg;base64,{base64.b64encode(ruta.read_bytes()).decode()}"'
    for clave, ruta in datos.items()
]
salida = raiz / "web" / "assets" / "embebidas.js"
salida.write_text("window.__OUTLET_ASSETS__={\n" + ",\n".join(partes) + "\n};\n", encoding="utf-8")
print(f"{salida} ({salida.stat().st_size // 1024} KB)")
