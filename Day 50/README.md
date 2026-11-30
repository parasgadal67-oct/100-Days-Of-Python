# Day 50: Dehradun Weather App with 7-Day Chart

## What it does
- Shows today's weather for Dehradun: temperature, humidity and wind speed.
- Prints a 7-day table of daily high and low temperatures.
- Draws a line chart of the 7 daily high temperatures.
- The data comes from the Open-Meteo API.

## How to run
1. Create a virtual environment.
2. Activate it: `venv\Scripts\activate`
3. Install the libraries: `pip install -r requirements.txt`
4. Run the program: `python weather.py`

## Sample output
```
====DEHRADUN WEATHER====
Temperature: 21.2 °C
Humidity: 52 %
Wind speed: 5.6 km/hr
 Date    High    Low
2026-11-30 21.2 10.4
2026-12-01 20.9 12.6
2026-12-02 19.7 11.5
2026-12-03 20.1 12.3
2026-12-04 20.7 12.5
2026-12-05 18.8 13.0
2026-12-06 19.6 10.8
```
A line chart also opens, showing the 7 daily high temperatures.

## What I learned
- How to use Matplotlib with real weather data from an API.
- `plt.xticks(rotation=45)` tilts the date labels so they don't overlap. It must come before `plt.tight_layout()`.
- Sad-path test 1: with the Wi-Fi off, the program prints "No internet connection. Check your wi-fi." and does not crash.
- Sad-path test 2: with a wrong URL, the program prints "Something went wrong. Status: 404".
- The chart code sits inside the `if` block, because `days` and `highs` only exist when the request worked. Outside it, no internet caused a `NameError`.

## Planned upgrades
- Build a weather dashboard with API data, charts and history.