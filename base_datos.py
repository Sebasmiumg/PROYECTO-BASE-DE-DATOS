# modulo de conexion a base de datos
# aqui se configura la conexion a SQL Server cuando este lista la BD del grupo

import os

# -----------------------------------------------------------------
# CONEXION A SQL SERVER (descomentar cuando tengan la BD lista)
# -----------------------------------------------------------------
# import pyodbc
#
# def obtener_conexion():
#     """
#     Retorna una conexion al servidor SQL Server del cluster.
#     La cadena apunta al nombre virtual del cluster (no a una IP fija)
#     para que el failover funcione automaticamente.
#     """
#     try:
#         servidor  = os.getenv('DB_SERVER')
#         base      = os.getenv('DB_NAME')
#         usuario   = os.getenv('DB_USER')
#         password  = os.getenv('DB_PASSWORD')
#         driver    = os.getenv('DB_DRIVER', 'ODBC Driver 17 for SQL Server')
#
#         cadena = (
#             f"DRIVER={{{driver}}};"
#             f"SERVER={servidor};"
#             f"DATABASE={base};"
#             f"UID={usuario};"
#             f"PWD={password};"
#             "Connection Timeout=5;"
#         )
#         return pyodbc.connect(cadena)
#     except Exception as e:
#         print(f"Error de conexion a BD: {e}")
#         raise
#
# def ejecutar_sp(nombre_sp, parametros=None):
#     """
#     Ejecuta un stored procedure y retorna los resultados como lista de dicts.
#     Siempre usa stored procedures, nunca SQL directo desde la app.
#     """
#     conexion = obtener_conexion()
#     cursor = conexion.cursor()
#     try:
#         if parametros:
#             placeholders = ', '.join(['?' for _ in parametros])
#             cursor.execute(f"EXEC {nombre_sp} {placeholders}", parametros)
#         else:
#             cursor.execute(f"EXEC {nombre_sp}")
#
#         columnas = [col[0] for col in cursor.description]
#         filas = cursor.fetchall()
#         return [dict(zip(columnas, fila)) for fila in filas]
#     finally:
#         cursor.close()
#         conexion.close()
# -----------------------------------------------------------------

# sin datos — se poblará desde la base de datos real
DATOS_PRUEBA = {
    'vuelos':     [],
    'pasajeros':  [],
    'puertas':    [],
    'tripulacion': [],
}
