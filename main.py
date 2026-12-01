import requests
from datetime import datetime

# Replace with your OpenWeatherMap API key
API_KEY = "dd70759a264ca77ffcda238d9873bf82"


def get_weather(city):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    try:
        response = requests.get(url)
        data = response.json()

        if data.get("cod") != 200:
            print("\n❌ City not found!\n")
            return

        print("\n" + "═" * 35)
        print("      WEATHER FORECAST APP")
        print("═" * 35)

        print(f"🌍 City        : {data['name']}")
        print(f"🏳 Country     : {data['sys']['country']}")
        print(f"🌡 Temperature : {data['main']['temp']}°C")
        print(f"🤔 Feels Like  : {data['main']['feels_like']}°C")
        print(f"💧 Humidity    : {data['main']['humidity']}%")
        print(f"🌬 Wind Speed  : {data['wind']['speed']} m/s")
        print(f"☁ Condition   : {data['weather'][0]['description'].title()}")
        print(
            f"🕒 Time        : "
            f"{datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
        )

        print("═" * 35 + "\n")

        with open("weather_history.txt", "a", encoding="utf-8") as file:
            file.write(
                f"{datetime.now()} - {city.title()}\n"
            )

    except Exception as e:
        print("❌ Error:", e)


def view_history():
    try:
        with open("weather_history.txt", "r", encoding="utf-8") as file:
            print("\n📜 SEARCH HISTORY")
            print("-" * 35)
            print(file.read())

    except FileNotFoundError:
        print("\n⚠ No history available.\n")


def main():
    while True:

        print("\n" + "=" * 35)
        print(" WEATHER FORECAST CLI APP ")
        print("=" * 35)
        print("1️⃣  Check Weather")
        print("2️⃣  View History")
        print("3️⃣  Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            city = input("\nEnter city name: ")
            get_weather(city)

        elif choice == "2":
            view_history()

        elif choice == "3":
            print("\n👋 Thank you for using the Weather App!")
            break

        else:
            print("\n❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()