import requests

url = "https://api.open-meteo.com/v1/forecast"

parametri = {
    "latitude": 40.4644,
    "longitude": 17.470,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m",
    "timezone": "Europe/Rome"
}

risposta = requests.get(url, params=parametri, timeout=30)
print(risposta.text)

dati = risposta.json()
print(type(dati))

corrente = dati["current"] 
print(corrente)

temperatura = dati["current"]["temperature_2m"]  
print(temperatura)