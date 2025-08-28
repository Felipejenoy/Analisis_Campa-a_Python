import pyodbc
import pandas as pd
import matplotlib.pyplot as plt
import os

# Crear carpeta de reportes
os.makedirs("reportes", exist_ok=True)

# Conexión
conn = pyodbc.connect(
    r"Driver={SQL Server};"
    r"Server=DESKTOP-AIJGLDO;"
    r"Database=MarketingDB;"
    r"Trusted_Connection=yes;"
)

# 1. Número de clientes alcanzados por campaña
df_clientes_campaña = pd.read_sql("""
SELECT c.Nombre AS Campaña, COUNT(i.ClienteId) AS ClientesAlcanzados
FROM Campañas c
LEFT JOIN Interacciones i ON c.Id = i.CampañaId
GROUP BY c.Nombre
""", conn)
df_clientes_campaña.to_csv("reportes/clientes_por_campaña.csv", index=False)
print(df_clientes_campaña)

# 2. Tasa de respuesta por campaña
df_respuesta = pd.read_sql("""
SELECT c.Nombre AS Campaña,
       SUM(CAST(i.Respuesta AS INT))*100.0 / COUNT(i.ClienteId) AS TasaRespuesta
FROM Campañas c
LEFT JOIN Interacciones i ON c.Id = i.CampañaId
GROUP BY c.Nombre
""", conn)
df_respuesta.to_csv("reportes/tasa_respuesta.csv", index=False)
print(df_respuesta)

# 3. Segmentación por ciudad
df_ciudad = pd.read_sql("""
SELECT cl.Ciudad, COUNT(*) AS TotalClientes
FROM Clientes cl
GROUP BY cl.Ciudad
""", conn)
df_ciudad.to_csv("reportes/segmentacion_ciudad.csv", index=False)
print(df_ciudad)

# 4. Top 5 clientes más activos
df_top5 = pd.read_sql("""
SELECT cl.Nombre, COUNT(i.CampañaId) AS Interacciones
FROM Clientes cl
LEFT JOIN Interacciones i ON cl.Id = i.ClienteId
GROUP BY cl.Nombre
ORDER BY Interacciones DESC
""", conn)
df_top5.to_csv("reportes/top5_clientes.csv", index=False)
print(df_top5.head(5))

# 5. Gráficos
df_clientes_campaña.plot(kind="bar", x="Campaña", y="ClientesAlcanzados", title="Clientes por Campaña")
plt.savefig("reportes/clientes_por_campaña.png")
df_respuesta.plot(kind="bar", x="Campaña", y="TasaRespuesta", title="Tasa de Respuesta por Campaña")
plt.savefig("reportes/tasa_respuesta.png")

conn.close()
print("Análisis completado, CSV y gráficos generados en la carpeta 'reportes'.")
