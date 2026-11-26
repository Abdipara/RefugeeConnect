
import sqlite3

connection = sqlite3.connect("refugeeconnect.db")

cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    AND name NOT LIKE 'sqlite_%'
    ORDER BY name
""")

tables = cursor.fetchall()

print("\nREFUGEECONNECT DATABASE TABLES")
print("--------------------------------")

for table in tables:
    print(table[0])

print("--------------------------------")
print("Total tables:", len(tables))

connection.close()
