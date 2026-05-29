import requests
import tkinter as tk
from tkinter import messagebox

API_KEY = "74decccaaa3c8f65b7deb9a5584dbc7a"

def get_weather():
    city = entry_city.get()
    if city == "":
        messagebox.showerror("Error", "Please enter a city name")
        return

    url = "https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=" + API_KEY + "&units=metric"
    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        messagebox.showerror("Error", data["message"])
        return

    weather = data["weather"][0]["description"]
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]

    result_label.config(text=f"Weather: {weather}\nTemperature: {temp}°C\nHumidity: {humidity}%")

root = tk.Tk()
root.title("Weather App")

label_city = tk.Label(root, text="Enter City:")
label_city.pack()

entry_city = tk.Entry(root)
entry_city.pack()

btn_search = tk.Button(root, text="Search", command=get_weather)
btn_search.pack()

result_label = tk.Label(root, text="")
result_label.pack()

