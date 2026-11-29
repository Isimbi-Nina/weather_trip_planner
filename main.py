import api
import display
import utils


#Print a title between two lines
def show_title(text):
    print()
    print("=" * 40)
    print(text.center(40))
    print("=" * 40)


def main():
    show_title("WELCOME TO WEATHER TRIP PLANNER!")

    try:
        while True:
            show_title("MAIN MENU")
            print("  1. Display the current weather for a city")
            print("  2. Show the 5-day forecast for a city")
            print("  3. Filter forecast days")
            print("  4. Compare the weather in multiple cities")
            print("  5. Trip advice (best day and what to pack)")
            print("  6. Exit")
            print("-" * 40)
            choice = input("Choose an option(1 to 6): ").strip()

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

                    while True:
                        show_title("FILTER FORECAST DAYS")
                        print("  1. Rainy days")
                        print("  2. Dry days")
                        print("  3. Temperature range")
                        print("  4. Back to main menu")
                        print("-" * 40)
                        filter_choice = input("Filter by (1 to 4): ").strip()  

                        if filter_choice == "4":
                            break


                        elif filter_choice == "1":
                            result = utils.filter_rain(days,True)
                        elif filter_choice == "2":
                            result = utils.filter_rain(days, False)
                        elif filter_choice == "3":
                            try:
                               low = float(input("Minimum temeprature: "))
                               high = float(input("Maximum temperature: "))
                            except ValueError:
                               display.show_error("Please type numbers")
                               continue
                            result = utils.filter_temp(days, low, high)
                        else:
                            display.show_error("Invalid choice. Please type between 1 to 4.")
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

                    while True:
                        show_title("COMPARE WEATHER IN CITIES")
                        print("  1. Warmest first")
                        print("  2. Coldest first")
                        print("  3. Most rain first")
                        print("  4. Least rain first")
                        print("  5. Back to main menu")
                        print("-" * 40)
                        sort_choice = input("Sort by (1 to 5): ").strip()

                        if sort_choice == "5":
                            break
                        elif sort_choice == "1":
                           cities = utils.sort_by(cities, "temp", True)
                        elif sort_choice == "2":
                           cities = utils.sort_by(cities, "temp", False)
                        elif sort_choice == "3":
                           cities = utils.sort_by(cities, "rain_chance", True)   
                        elif sort_choice == "4":
                           cities = utils.sort_by(cities, "rain_chance", False)

                        else:
                            display.show_error("Invalid choice. Please try between 1 to 5.")
                            continue   
                        display.show_comparison(cities)

                elif choice == "5":
                    city = input("City name: ")
                    name, days = api.get_forecast(city)
                    ranked = utils.rank_days(days)
                    display.show_trip_advice(name, ranked[0], ranked[-1], utils.packing_list(days))         

                elif choice == "6":
                    break    

                else:
                    display.show_error("Invalid choice. Please type a number from 1 to 6.")    

            except api.WeatherError as error:
                display.show_error(error)

    except (KeyboardInterrupt, EOFError):
        print()

    show_title("GOODBYE! HAVE A SAFE TRIP")


main()                      