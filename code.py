import requests

# Paste your WeatherAPI.com API key here
API_KEY = "40e687a7f03e4ffd986153023262506"

BASE_URL = "http://api.weatherapi.com/v1/current.json"


def get_weather(city):

    params = {
        "key": API_KEY,
        "q": city,
        "aqi": "no"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)
        response.raise_for_status()

        data = response.json()

        weather = {
            "City": data["location"]["name"],
            "Region": data["location"]["region"],
            "Country": data["location"]["country"],
            "Temperature": f"{data['current']['temp_c']} °C",
            "Feels Like": f"{data['current']['feelslike_c']} °C",
            "Humidity": f"{data['current']['humidity']} %",
            "Condition": data["current"]["condition"]["text"],
            "Wind Speed": f"{data['current']['wind_kph']} km/h",
            "Pressure": f"{data['current']['pressure_mb']} mb"
        }

        return weather

    except requests.exceptions.HTTPError:

        if response.status_code == 400:
            print("\n❌ Invalid city name.")
            print(response.json()["error"]["message"])
        else:
            print("\n❌ HTTP Error:", response.status_code)

    except requests.exceptions.ConnectionError:
        print("\n❌ No Internet Connection.")

    except requests.exceptions.Timeout:
        print("\n❌ Request Timed Out.")

    except requests.exceptions.RequestException as e:
        print("\n❌ Error:", e)

    return None


def display_weather(weather):

    print("\n" + "=" * 45)
    print("         WEATHER REPORT")
    print("=" * 45)

    for key, value in weather.items():
        print(f"{key:<15}: {value}")

    print("=" * 45)


def main():

    print("=" * 45)
    print("🌤️  WEATHER CLI APPLICATION")
    print("=" * 45)

    while True:

        city = input("\nEnter City Name (or 'exit'): ").strip()

        if city.lower() == "exit":
            print("\nThank you for using Weather CLI App!")
            break

        weather = get_weather(city)

        if weather:
            display_weather(weather)


if __name__ == "__main__":
    main()