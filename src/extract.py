
from pathlib import Path
import pandas as pd

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

RUTA_ORIGEN = BASE_DIR / "data" / "raw" / "Online Retail.xlsx"
RUTA_DESTINO = BASE_DIR / "data" / "raw" / "online_retail_raw.csv"


def extraer_datos():

    print("\n===== INICIO DE EXTRACCION =====")

    # Verificar que exista el Excel
    if not RUTA_ORIGEN.exists():
        raise FileNotFoundError(
            f"No se encontro el archivo: {RUTA_ORIGEN}"
        )

    # Leer archivo Excel
    df = pd.read_excel(RUTA_ORIGEN)

    print(f"Registros extraidos: {len(df)}")
    print(f"Columnas encontradas: {len(df.columns)}")

    # Guardar los datos originales en CSV
    df.to_csv(
        RUTA_DESTINO,
        index=False,
        encoding="utf-8-sig"
    )

    print(f"Archivo generado: {RUTA_DESTINO}")
    print("\nEXTRACCION FINALIZADA CORRECTAMENTE")


if __name__ == "__main__":
    extraer_datos()
