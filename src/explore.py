
import pandas as pd

# Ruta del dataset original
ruta = "data/raw/Online Retail.xlsx"

# Leer archivo Excel
df = pd.read_excel(ruta)

# Información general
print("\n===== INFORMACION GENERAL =====")
print(df.info())

# Dimensiones
print("\n===== DIMENSIONES =====")
print(f"Filas: {df.shape[0]}")
print(f"Columnas: {df.shape[1]}")

# Primeros registros
print("\n===== PRIMEROS 10 REGISTROS =====")
print(df.head(10))

# Valores nulos
print("\n===== VALORES NULOS =====")
print(df.isnull().sum())

# Registros duplicados
print("\n===== REGISTROS DUPLICADOS =====")
print(df.duplicated().sum())

# Estadísticas descriptivas
print("\n===== ESTADISTICAS =====")
print(df.describe())

# Tipos de datos
print("\n===== TIPOS DE DATOS =====")
print(df.dtypes)


# ===== ANALISIS DE ANOMALIAS =====

print("\n===== ANALISIS DE ANOMALIAS =====")

# Cantidades negativas: posibles devoluciones
devoluciones = df[df["Quantity"] < 0]

print("Registros con cantidad negativa:", len(devoluciones))

# Precios negativos
precios_negativos = df[df["UnitPrice"] < 0]

print("Registros con precio negativo:", len(precios_negativos))

# Precios iguales a cero
precios_cero = df[df["UnitPrice"] == 0]

print("Registros con precio cero:", len(precios_cero))

# Facturas canceladas: empiezan con C
facturas_canceladas = df[
    df["InvoiceNo"].astype(str).str.startswith("C")
]

print("Registros asociados a cancelaciones:", len(facturas_canceladas))

print(
    "Facturas canceladas diferentes:",
    facturas_canceladas["InvoiceNo"].nunique()
)

# Facturas diferentes
print("Facturas totales diferentes:", df["InvoiceNo"].nunique())

# Clientes diferentes
print("Clientes diferentes:", df["CustomerID"].nunique())

# Países
print("Paises diferentes:", df["Country"].nunique())
