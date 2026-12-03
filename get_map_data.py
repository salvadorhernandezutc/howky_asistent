import sqlite3
import json

# Ruta de la base de datos
db_path = r"C:\xampp\htdocs\howky_asistent\db.sqlite3"

# Ruta donde se guardará el JSON
json_path = r"C:\xampp\htdocs\howky_asistent\cross_asistent_mapa.json"

try:
    # Conectar a SQLite
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    # Obtener todos los registros
    cursor.execute("SELECT * FROM cross_asistent_mapa")

    # Convertir resultados a diccionarios
    rows = [dict(row) for row in cursor.fetchall()]

    # Exportar a JSON
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=4)

    print(f"Exportación exitosa: {len(rows)} registros")
    print(f"Archivo generado: {json_path}")

except sqlite3.Error as e:
    print(f"Error SQLite: {e}")

except Exception as e:
    print(f"Error: {e}")

finally:
    if "conn" in locals():
        conn.close()
