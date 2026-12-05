
import tkinter as tk
from tkinter import messagebox
import requests

# Add your OpenWeatherMap API key
API_KEY = "YOUR_API_KEY"

def get_weather():
    city = city_entry.get().strip()

    if not city:
        messagebox.showwarning("Warning", "Please enter a city name!")
        return

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url, timeout=10)
        data = response.json()

        if response.status_code != 200:
            messagebox.showerror(
                "Error",
                data.get("message", "Unable to get weather")
            )
            return

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        wind_speed = data["wind"]["speed"]
        condition = data["weather"][0]["description"].title()

        result_label.config(
            text=f"Weather in {data['name']}, {data['sys']['country']}\n\n"
                 f"🌡 Temperature: {temperature} °C\n"
                 f"🤗 Feels Like: {feels_like} °C\n"
                 f"☁ Condition: {condition}\n"
                 f"💧 Humidity: {humidity}%\n"
                 f"💨 Wind Speed: {wind_speed} m/s"
        )

    except requests.exceptions.RequestException:
        messagebox.showerror(
            "Connection Error",
            "Please check your internet connection."
        )


# Main window
root = tk.Tk()
root.title("Weather App")
root.geometry("450x500")
root.configure(bg="#172554")
root.resizable(False, False)

# Heading
title = tk.Label(
    root,
    text="🌤 Weather App",
    font=("Arial", 25, "bold"),
    bg="#172554",
    fg="white"
)
title.pack(pady=30)

# Subtitle
subtitle = tk.Label(
    root,
    text="Check live weather of any city",
    font=("Arial", 12),
    bg="#172554",
    fg="#bfdbfe"
)
subtitle.pack(pady=5)

# City input
city_entry = tk.Entry(
    root,
    font=("Arial", 15),
    justify="center",
    width=25,
    relief="flat"
)
city_entry.pack(pady=20, ipady=10)
city_entry.insert(0, "Delhi")

# Search button
search_button = tk.Button(
    root,
    text="Search Weather",
    font=("Arial", 13, "bold"),
    bg="#38bdf8",
    fg="#082f49",
    relief="flat",
    cursor="hand2",
    command=get_weather
)
search_button.pack(pady=10, ipadx=15, ipady=8)

# Weather result
result_label = tk.Label(
    root,
    text="Enter a city to see its weather",
    font=("Arial", 13),
    bg="#172554",
    fg="white",
    justify="center",
    wraplength=380
)
result_label.pack(pady=30)

# Enter key support
city_entry.bind("<Return>", lambda event: get_weather())

root.mainloop()
