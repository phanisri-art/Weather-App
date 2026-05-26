import requests
from tkinter import *

API_KEY = "dfb0bc695cb9fec2fa84f82d8239f02b"

def get_weather():

    city = city_entry.get()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    data = response.json()

    if response.status_code == 200:

        temp = data["main"]["temp"]

        weather = data["weather"][0]["description"]

        result_label.config(
            text=f"Temperature: {temp}°C\nWeather: {weather}"
        )

    else:

        result_label.config(
            text="City not found"
        )

root = Tk()

root.title("Weather App")
root.geometry("400x300")

Label(
    root,
    text="Enter City"
).pack(pady=10)

city_entry = Entry(root)
city_entry.pack()

Button(
    root,
    text="Get Weather",
    command=get_weather
).pack(pady=20)

result_label = Label(
    root,
    text="",
    font=("Arial", 14)
)

result_label.pack()

root.mainloop()