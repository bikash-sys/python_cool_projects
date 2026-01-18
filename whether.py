import tkinter as tk
from tkinter import messagebox
import requests

weather_codes = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Light rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Light snow",
    73: "Moderate snow",
    75: "Heavy snow",
    95: "Thunderstorm"
}

def get_weather(city):
    try:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
        geo_resp = requests.get(geo_url, timeout=5)
        geo_data = geo_resp.json()
        if 'results' not in geo_data or not geo_data['results']:
            return "City not found."

        lat = geo_data['results'][0]['latitude']
        lon = geo_data['results'][0]['longitude']

        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        w_resp = requests.get(weather_url, timeout=5)
        w_data = w_resp.json()
        current = w_data.get('current_weather', {})
        if not current:
            return "Weather data not available."

        code = current.get('weathercode', -1)
        desc = weather_codes.get(code, "Unknown")
        temp = current.get('temperature', 'N/A')
        wind = current.get('windspeed', 'N/A')

        return f"Temperature: {temp}°C\nWeather: {desc}\nWind speed: {wind} km/h"

    except requests.exceptions.RequestException as e:
        return f"Error: {str(e)}"
    except Exception as e:
        return f"Error: {str(e)}"

def on_submit():
    city = entry.get().strip()
    if not city:
        messagebox.showwarning("Input", "Enter a city!")
        return
    label.config(text="Fetching weather...")
    root.update_idletasks()
    result = get_weather(city)
    label.config(text=result)

root = tk.Tk()
root.title("Weather App")
root.geometry("450x300")

tk.Label(root, text="Enter City:", font=("Arial", 12)).pack(pady=10)
entry = tk.Entry(root, font=("Arial", 12))
entry.pack(pady=5)

tk.Button(root, text="Get Weather", command=on_submit, font=("Arial", 12)).pack(pady=10)

label = tk.Label(root, text="", justify=tk.LEFT, font=("Arial", 12))
label.pack(pady=10)

root.mainloop()
