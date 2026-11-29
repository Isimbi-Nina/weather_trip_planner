import api
import display
import utils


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

                elif choice == "3":
                    city = input("City name: ")
                    name, days = api.get_forecast(city)

                    print("1. Rainy days")
                    print("2. Dry days")
                    print("3. Temperature range")
                    filter_choice = input("Filter by (1 to 3): ").strip()  

                    if filter_choice == "1":
                        result = utils.filter_rain(days,True)
                    elif filter_choice == "2":
                        result = utils.filter_rain(days, False)
                    elif filter_choice == "3":
                        try:
                            low = float(input("Minimum temeprature: "))
                            high = float(input("Maximum temperature: "))
                        except ValueError:
                            display.show_error("Please type numbers, for example 12.5")
                            continue
                        result = utils.filter_temp(days, low, high)
                    else:
                        display.show_error("Invalid choice. Please type 1, 2 or 3.")
                        continue

                    if len(result) == 0:
                        print("No days match your filter.")
                    else:
                        display.show_forecast(name, result, "Filtered forecast")        

                elif choice == "4":
                    text = input("Type 2 to 5 cities separated by commas (e.g. Kigali, Musanze): ")
                    names= []
                    for part in text.split(","):
                        if part.split() != "":
                            names.append(part.strip())

                    if len(names) < 2 or len(names) > 5:
                        display.show_error("Please type between 2 and 5 cities. ")
                        continue

                    print("1. Warmest first")
                    print("2. Coldest first")
                    print("3. Most rain first")
                    print("4. Least rain first")
                    sort_choice = input("Sort by (1 to 4): ").strip()
                    if sort_choice not in ["1", "2", "3", "4"]:
                        display.show_error("Invalid choice. Please type between 1 to 4.")
                        continue

                    cities = []
                    for city in names:
                        try:
                            name, days = api.get_forecast(city)
                        except api.WeatherError as error:
                            display.show_error(error)
                            continue
                        total_temp = 0
                        total_rain = 0
                        for day in days:
                            total_temp = total_temp + day["temp_max"]
                            total_rain = total_rain + day["rain_chance"]
                        cities.append({
                            "name": name,
                            "temp": total_temp / len(days),
                            "rain_chance": round(total_rain / len(days)),
                        })

                    if len(cities) < 2:
                        print("You need at least 2 valid cities to compare.")
                        continue

                    if sort_choice == "1":
                        cities = utils.sort_by(cities, "temp", True)
                    elif sort_choice == "2":
                        cities = utils.sort_by(cities, "temp", False)
                    elif sort_choice == "3":
                        cities = utils.sort_by(cities, "rain_chance", True)
                    else:
                        cities = utils.sort_by(cities, "rain_chance", False)
                    display.show_comparison(cities)

                elif choice == "5":
                    break    

                else:
                    display.show_error("Invalid choice. Please type a number from 1 to 5.")    

            except api.WeatherError as error:
                display.show_error(error)

    except (KeyboardInterrupt, EOFError):
        print()

    print("Goodbye!")


main()                      