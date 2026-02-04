import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="flight_game"
)

cursor = db.cursor()

country = input()
cursor.execute(
    """
    SELECT type, COUNT(*)
    FROM airport
    WHERE iso_country = %s
    GROUP BY type
    """,
    (country,)
)

for r in cursor.fetchall():
    print(r[1], r[0])
