import mysql.connector
from geopy.distance import geodesic

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="password",
    database="flight_game"
)

cursor = db.cursor()

icao1 = input()
icao2 = input()

cursor.execute(
    "SELECT latitude_deg, longitude_deg FROM airport WHERE ident = %s",
    (icao1,)
)
coord1 = cursor.fetchone()

cursor.execute(
    "SELECT latitude_deg, longitude_deg FROM airport WHERE ident = %s",
    (icao2,)
)
coord2 = cursor.fetchone()

print(geodesic(coord1, coord2).kilometers)
