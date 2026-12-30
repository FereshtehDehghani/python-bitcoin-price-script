import requests

url = "https://api.open-meteo.com/v1/forecast"
params = {
    "latitude": 52.52,
    "longitude": 13.41,
    "current": ["temperature_2m", "wind_speed_10m"]
}

response = requests.get(url, params=params)

if response.status_code == 200:
    data = response.json()
    current = data["current"]
    units = data["current_units"]

    temp = current["temperature_2m"]
    temp_unit = units["temperature_2m"]
    wind = current["wind_speed_10m"]
    wind_unit = units["wind_speed_10m"]

    print(f"Current Temp: {temp}{temp_unit} | Wind Speed: {wind} {wind_unit}")
else:
    print(f"Request failed with status code: {response.status_code}")
