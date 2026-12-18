
from pathlib import Path
import os
import pandas as pd
import mysql.connector

# ==========================================
# 1. CONFIGURACION DEL PROYECTO
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
RUTA_PROCESADOS = BASE_DIR / "data" / "processed"

ARCHIVOS = [
    "ventas_procesadas.csv",
    "devoluciones.csv",
    "cancelaciones.csv",
    "incidencias.csv"
]

TAMANO_LOTE = 10000

# Columnas que se insertaran en MySQL
COLUMNAS = [
    "InvoiceNo",
    "StockCode",
    "Description",
    "Quantity",
    "InvoiceDate",
    "UnitPrice",
    "CustomerID",
    "Country",
    "TotalAmount",
    "TipoOperacion"
]

# ==========================================
# 2. CONEXION A MYSQL
# ==========================================

def conectar_mysql():

    conexion = mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        port=int(os.getenv("MYSQL_PORT", "3306")),
        user=os.environ["MYSQL_USER"],
        password=os.environ["MYSQL_PASSWORD"],
        database="dataops_retail"
    )

    print("Conexion a MySQL establecida correctamente.")

    return conexion


# ==========================================
# 3. CONVERSION DE VALORES
# ==========================================

def convertir_valor(valor):

    if pd.isna(valor):
        return None

    if isinstance(valor, pd.Timestamp):
        return valor.to_pydatetime()

    if hasattr(valor, "item"):
        return valor.item()

    return valor


# ==========================================
# 4. CARGA DE ARCHIVOS CSV
# ==========================================

def cargar_archivo(cursor, conexion, nombre_archivo):

    ruta = RUTA_PROCESADOS / nombre_archivo

    print(f"\nCargando archivo: {nombre_archivo}")

    registros_cargados = 0

    consulta = """
        INSERT INTO retail_transactions (
            InvoiceNo,
            StockCode,
            Description,
            Quantity,
            InvoiceDate,
            UnitPrice,
            CustomerID,
            Country,
            TotalAmount,
            TipoOperacion
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    # Leer el CSV por bloques de 10,000 registros
    for bloque in pd.read_csv(
        ruta,
        chunksize=TAMANO_LOTE,
        dtype={"InvoiceNo": str, "StockCode": str},
        low_memory=False,
        parse_dates=["InvoiceDate"]
    ):

        # Verificar que existan las columnas esperadas
        if list(bloque.columns) != COLUMNAS:
            raise ValueError(
                f"Las columnas de {nombre_archivo} no coinciden."
            )

        # Convertir valores nulos y tipos de datos
        bloque = bloque.astype(object).where(
            pd.notna(bloque), None
        )

        registros = [
            tuple(convertir_valor(valor) for valor in fila)
            for fila in bloque.itertuples(index=False, name=None)
        ]

        # Insertar el bloque en MySQL
        cursor.executemany(consulta, registros)

        conexion.commit()

        registros_cargados += len(registros)

        print(
            f"Registros cargados: {registros_cargados}"
        )

    print(
        f"Archivo finalizado: {nombre_archivo} "
        f"({registros_cargados} registros)"
    )

    return registros_cargados


# ==========================================
# 5. EJECUCION DEL PROCESO DE CARGA
# ==========================================

def cargar_datos():

    print("\n===== INICIO DE CARGA A MYSQL =====")

    # Verificar que todos los archivos existan
    for archivo in ARCHIVOS:

        ruta = RUTA_PROCESADOS / archivo

        if not ruta.exists():
            raise FileNotFoundError(
                f"No se encontro el archivo: {ruta}"
            )

    conexion = None

    try:

        conexion = conectar_mysql()
        cursor = conexion.cursor()

        # Evitar duplicados cuando se vuelva a ejecutar el ETL
        print("\nLimpiando registros anteriores...")
        cursor.execute("TRUNCATE TABLE retail_transactions")

        total_general = 0

        # Cargar los cuatro archivos
        for archivo in ARCHIVOS:

            cantidad = cargar_archivo(
                cursor,
                conexion,
                archivo
            )

            total_general += cantidad

        print("\n===== CARGA FINALIZADA =====")
        print(f"Total de registros cargados: {total_general}")

        cursor.close()

    except Exception as error:

        if conexion is not None:
            conexion.rollback()

        print(f"\nERROR DURANTE LA CARGA: {error}")

        raise

    finally:

        if conexion is not None and conexion.is_connected():
            conexion.close()
            print("Conexion a MySQL cerrada.")


# ==========================================
# 6. PUNTO DE ENTRADA
# ==========================================

if __name__ == "__main__":
    cargar_datos()
