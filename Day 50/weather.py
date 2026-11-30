import matplotlib.pyplot as plt
import requests
url ="https://api.open-meteo.com/v1/forecast?latitude=30.32&longitude=78.03&current=temperature_2m,relative_humidity_2m,wind_speed_10m&daily=temperature_2m_max,temperature_2m_min&timezone=auto"
try:
    response = requests.get(url, timeout=10)
except requests.exceptions.ConnectionError:
    print("No internet connection.Check your wi-fi.")
except requests.exceptions.Timeout:
    print("The server is too slow. Try again later.")
else:
    if response.status_code == 200:
        data = response.json()
        current = data["current"]
        daily = data["daily"]
        days = daily["time"]
        highs = daily["temperature_2m_max"]
        lows = daily["temperature_2m_min"]
        print("====DEHRADUN WEATHER====")
        print("Temperature:", current["temperature_2m"],"°C")
        print("Humidity:", current["relative_humidity_2m"],"%")
        print("Wind speed:", current["wind_speed_10m"],"km/hr")
        print(" Date    High    Low")
        # Prediction: the table will have 7 rows
        for i in range(len(days)):
            print(days[i], highs[i], lows[i])
        # Wi-Fi off: friendly message, no crash. Broken URL: Status 404.
        plt.plot(days, highs)
        plt.title("Dehradun 7-day high temperatures")
        plt.ylabel("Temperature(℃)")
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()
    else:
        print("Something went wrong. Status:", response.status_code)