"""Descarga los microdatos de la ENIGH 2024 (nueva serie) que usa el proyecto.

Uso, desde la raíz del repositorio:

    python codigo/descargar_datos.py            # baja sólo las tablas que falten
    python codigo/descargar_datos.py --forzar   # vuelve a bajar todo

Deja en datos/crudos/ los archivos hogares.csv, concentradohogar.csv y
poblacion.csv. Esa carpeta no se versiona (está en .gitignore) porque
poblacion.csv pesa unos 90 MB y GitHub rechaza archivos de más de 100 MB.

Fuente: INEGI, Encuesta Nacional de Ingresos y Gastos de los Hogares 2024,
nueva serie, microdatos en formato CSV.
"""

import argparse
import io
import sys
import urllib.request
import zipfile
from pathlib import Path

URL_BASE = "https://www.inegi.org.mx/contenidos/programas/enigh/nc/2024/microdatos/"
TABLAS = {
    "hogares": URL_BASE + "enigh2024_ns_hogares_csv.zip",
    "concentradohogar": URL_BASE + "enigh2024_ns_concentradohogar_csv.zip",
    "poblacion": URL_BASE + "enigh2024_ns_poblacion_csv.zip",
}

# Rutas relativas a la ubicación de este archivo: funciona desde cualquier carpeta.
RAIZ = Path(__file__).resolve().parents[1]
DESTINO = RAIZ / "datos" / "crudos"


def bajar_zip(url: str) -> bytes:
    """Descarga un archivo y devuelve su contenido en memoria."""
    peticion = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(peticion, timeout=300) as respuesta:
        return respuesta.read()


def extraer_csv(contenido_zip: bytes, tabla: str, destino: Path) -> None:
    """Extrae el CSV de datos del ZIP y lo guarda como <tabla>.csv.

    No se supone la estructura interna del ZIP: se elige el CSV más grande
    (los diccionarios y catálogos que a veces acompañan a los datos son
    pequeños) y se comprueba que su encabezado tenga la llave folioviv.
    """
    with zipfile.ZipFile(io.BytesIO(contenido_zip)) as z:
        csvs = [i for i in z.infolist() if i.filename.lower().endswith(".csv")]
        if not csvs:
            raise RuntimeError(f"El ZIP de {tabla} no contiene ningún CSV.")
        datos = max(csvs, key=lambda i: i.file_size)
        with z.open(datos) as f:
            contenido = f.read()

    encabezado = contenido.split(b"\n", 1)[0].decode("utf-8-sig", errors="replace")
    if "folioviv" not in encabezado:
        raise RuntimeError(
            f"El CSV '{datos.filename}' de {tabla} no tiene la columna folioviv; "
            "revisar el ZIP a mano."
        )
    destino.write_bytes(contenido)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--forzar", action="store_true",
                        help="volver a descargar aunque el archivo ya exista")
    args = parser.parse_args()

    DESTINO.mkdir(parents=True, exist_ok=True)
    for tabla, url in TABLAS.items():
        archivo = DESTINO / f"{tabla}.csv"
        if archivo.exists() and not args.forzar:
            print(f"[ya existe] {archivo.relative_to(RAIZ)}")
            continue
        print(f"[bajando]   {tabla} desde {url}")
        extraer_csv(bajar_zip(url), tabla, archivo)
        megas = archivo.stat().st_size / 1e6
        print(f"[listo]     {archivo.relative_to(RAIZ)} ({megas:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
