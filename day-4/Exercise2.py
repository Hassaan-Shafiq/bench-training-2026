import json
import requests

city_name = "Lahore"
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_name}&count=1&language=en&format=json"

r = requests.get(geo_url)

if r.status_code == 404:
    print("Error: Location not found")
elif r.status_code == 403:
    print("Error: Rate limit exceeded. Try again later or use a token.")
else:
    data= json.loads(r.text)
    if "results" in data and len(data["results"]) > 0:
        latitude = data["results"][0]["latitude"]
        longitude = data["results"][0]["longitude"]
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"

        weather_response = requests.get(weather_url)
        weather_data = weather_response.json()

        if "current_weather" not in weather_data:
            print("Weather data not found")
            exit()

        current = weather_data["current_weather"]
        temperature_c = current["temperature"]
        temperature_f = temperature_c * 9 / 5 + 32
        wind_speed = current["windspeed"]

        weather_code = current["weathercode"]
        weather_descriptions = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Fog",
            48: "Depositing rime fog",
            51: "Drizzle: Light",
            53: "Drizzle: Moderate",
            55: "Drizzle: Dense",
            56: "Freezing Drizzle: Light",
            57: "Freezing Drizzle: Dense",
            61: "Rain: Slight",
            63: "Rain: Moderate",
            65: "Rain: Heavy",
            66: "Freezing Rain: Light",
            67: "Freezing Rain: Heavy",
            71: "Snow fall: Slight",
            73: "Snow fall: Moderate",
            75: "Snow fall: Heavy",
            77: "Snow grains",
            80: "Rain showers: Slight",
            81: "Rain showers: Moderate",
            82: "Rain showers: Violent",
            85: "Snow showers slight",
            86: "Snow showers heavy",
            95: "Thunderstorm: Slight or moderate",
            96: "Thunderstorm with slight hail",
            99: "Thunderstorm with heavy hail"
        }
        weather_desc = weather_descriptions.get(weather_code, "Unknown")

        # Step 3: Print results
        print(f"City: {city_name}")
        print(f"Temperature: {temperature_c}°C / {temperature_f:.1f}°F")
        print(f"Wind Speed: {wind_speed} km/h")
        print(f"Weather: {weather_desc}")
    else:
        print("No results found")
