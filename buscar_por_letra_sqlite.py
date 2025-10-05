import sqlite3

conexion = sqlite3.connect("personas.db")
cursor = conexion.cursor()

with open("personas_desordenadas.sql", "r", encoding="utf-8") as f:
    sql_script = f.read()

sentencias = sql_script.split(";")

for sentencia in sentencias:
    sentencia = sentencia.strip()
    if sentencia:
        try:
            cursor.execute(sentencia)
        except sqlite3.IntegrityError:
            pass  # Ignora duplicados

conexion.commit()

letra = "F"
consulta = f"SELECT * FROM personas WHERE nombre LIKE '{letra}%';"
cursor.execute(consulta)

resultados = cursor.fetchall()
print(f"\nPersonas que su nombre empieza con '{letra}':")
for fila in resultados:
    print(fila)

print(f"\nSe encontraron {len(resultados)} personas que empiezan con la letra '{letra}'.")

conexion.close()

# Explicación:
# El algoritmo se busca por la primera letra del nombre
# Se recorren todos los registros y se compara uno por uno
# Al aplicar el método maestro con T(n) = 2T(n/2) + O(1)
# Tenemos a = 2, b = 2 y f(n) = O(1) entonces cae en el caso 1
# El resultado final es T(n) = Θ(n), o sea que el tiempo de ejecución crece
# de forma proporcional a la cantidad de registros que haya en la tabla

