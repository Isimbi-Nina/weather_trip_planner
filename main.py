import api
import display


def main():
    print("Welcome to Weather Trip Planner!")

    try:
        while True:
            print()
            print("1. Current weather for a city")
            print("2. 5-day forecast for a city")
            print("3. Filter forecast days")
            print("4. Compare multiple cities")
            print("5. Exit")
            choice = input("Choose an option(1 to 5): ").strip()

            try:
                if choice == "1":
                    city = input("City name: ")
                    name, weather = api.get_current_weather(city)
                    display.show_current_weather(name, weather)

                elif choice == "2":
                    city = input("City name: ")
                    name, days = api.get_forecast(city)
                    display.show_forecast(name, days)    

                else:
                    display.show_error("Invalid choice. Please type a number from 1 to 5.")    

            except api.WeatherError as error:
                display.show_error(error)

    except (KeyboardInterrupt, EOFError):
        print()

    print("Goodbye!")


main()                      