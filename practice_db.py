import sqlite3

connection = sqlite3.connect("test.db")

cursor = connection.cursor()

#CREATE
cursor.execute("""
    CREATE TABLE IF NOT EXISTS games (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    platform TEXT NOT NULL,
    minutes INTEGER DEFAULT 0
    )
""")

#INSERT
cursor.execute("INSERT INTO games (title, platform, minutes) VALUES (?, ?, ?)", ("Zelda: Tears of the Kingdom", "Switch", 4500))
cursor.execute("INSERT INTO games (title, platform, minutes) VALUES (?, ?, ?)", ("Pokemon Platinum", "3DS", 3200))
cursor.execute("INSERT INTO games (title, platform, minutes) VALUES (?, ?, ?)", ("Hollow Knight", "Steam", 2800))

#COMMIT
connection.commit()

#SELECT
cursor.execute("SELECT id, title, platform, minutes FROM games ORDER BY minutes DESC")
rows = cursor.fetchall()

print("--- My Games ---")
for row in rows:
    print(f"ID {row[0]}: {row[1]} ({row[2]}) - {row[3]} mins")

connection.close()
