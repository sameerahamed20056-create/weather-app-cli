import requests

api_key = "99c91d4baf2d8fd3620cf05b9038a7b2"

while True:
    city = input("\nEnter city (or type exit): ")

    if city.lower() == "exit":
        print("Exiting Weather App...")
        break

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data.get("cod") == 200:

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        condition = data["weather"][0]["main"]
        wind = data["wind"]["speed"]

        print("\n======================")
        print("  WEATHER REPORT")
        print("======================")
        print("City:", city)
        print("Temperature:", temp, "°C")
        print("Humidity:", humidity, "%")
        print("Condition:", condition)
        print("Wind Speed:", wind, "m/s")
        print("======================")

    else:
        print("Error:", data.get("message"))