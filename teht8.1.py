import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="flight_game"
)

cursor = db.cursor()

icao = input()
cursor.execute(
    "SELECT name, municipality FROM airport WHERE ident = %s",
    (icao,)
)
row = cursor.fetchone()
if row:
    print(row[0], row[1])
