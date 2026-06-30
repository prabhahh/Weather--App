weather_data = {
    "Mysore": {
        "Temperature": "28°C",
        "Condition": "Sunny",
        "Humidity": "60%",
        "Wind Speed": "10 km/h"
    },
    "Bangalore": {
        "Temperature": "24°C",
        "Condition": "Cloudy",
        "Humidity": "72%",
        "Wind Speed": "8 km/h"
    },
    "Delhi": {
        "Temperature": "35°C",
        "Condition": "Hot",
        "Humidity": "40%",
        "Wind Speed": "15 km/h"
    },
    "Mumbai": {
        "Temperature": "30°C",
        "Condition": "Rainy",
        "Humidity": "85%",
        "Wind Speed": "20 km/h"
    }
}

city = input("Enter city name: ").title()

if city in weather_data:
    print("\n========== WEATHER REPORT ==========")
    print("City:", city)
    print("Temperature:", weather_data[city]["Temperature"])
    print("Condition:", weather_data[city]["Condition"])
    print("Humidity:", weather_data[city]["Humidity"])
    print("Wind Speed:", weather_data[city]["Wind Speed"])
    print("====================================")
else:
    print("Sorry! Weather data for this city is not available.")