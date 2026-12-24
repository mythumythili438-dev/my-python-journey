# Day 27 - Weather App

weather_data = {
    "tirupati": {"temp": 32, "condition": "Sunny ☀️"},
    "hyderabad": {"temp": 28, "condition": "Cloudy ☁️"},
    "chennai": {"temp": 34, "condition": "Hot 🔥"},
    "bangalore": {"temp": 24, "condition": "Cool 🌧️"},
    "delhi": {"temp": 18, "condition": "Cold ❄️"}
}

print("--- Mythili Weather App ---")
print("Cities: Tirupati, Hyderabad, Chennai, Bangalore, Delhi")

city = input("City peru ivvu: ").lower()

if city in weather_data:
    data = weather_data[city]
    print("\nCity:", city.title())
    print("Temperature:", data["temp"], "°C")
    print("Weather:", data["condition"])
    
    if data["temp"] > 30:
        print("Chala endha undhi, water thagu!")
    elif data["temp"] < 20:
        print("Chali ga undhi, jacket vesuko!")
    else:
        print("Weather baga undhi, bayataki vellachu!")
else:
    print("Sorry, ee city data ledu ❌")