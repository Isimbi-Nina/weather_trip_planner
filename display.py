from rich.console import Console
from rich.table import Table

console = Console()

def show_error(message):
    console.print("[red]" + str(message) + "[/red]")



# Show the current weather of a city
def show_current_weather(name, weather):
    table = Table(title="Current weather in " + name)
    table.add_column("Info", style="bold")
    table.add_column("Value", style="cyan")
    table.add_row("Temperature", str(weather["temp"]) + " °C")
    table.add_row("Feels_like", str(weather["feels_like"]) + " °C")
    table.add_row("Condition", weather["condition"])
    table.add_row("Humidity", str(weather["humidity"]) + " %")
    table.add_row("Wind", str(weather["wind"]) + " m/s")
    console.print(table)

def show_forecast(name, days, title="5-day forecast"):
    table = Table(title=title + " - " + name)
    table.add_column("Date", style="bold")
    table.add_column("Min", style="blue")
    table.add_column("Max", style="red")
    table.add_column("Condition")
    table.add_column("Rain chance", style="cyan")
    for day in days:
        table.add_row(
            day["date"],
            str(round(day["temp_min"], 1)) + "°C",
            str(round(day["temp_max"], 1)) + "°C",
            day["condition"],
            str(day["rain_chance"]) + " %",

        )
    console.print(table)   

def describe_day(day):
    return (day["date"] + ": high " + str(round(day["temp_max"], 1)) + " °C, "
            + str(day["rain_chance"]) + " % rain_chance, " + day["condition"])     

def show_trip_advice(name, best, worst, items):
    table = Table(title="Trip advice for " + name)
    table.add_column("Advice", style="bold")
    table.add_column("Details", style="cyan")
    table.add_row("Best day to go out", describe_day(best))
    if worst["rain_chance"] >= 50:
        table.add_row("Day to avoid", describe_day(worst))
    else:
        table.add_row("Day to avoid", "None - no very rainy days")
    table.add_row("What to pack", ", ".join(items))
    console.print(table)        


def show_comparison(cities):
    table = Table(title="City comparison")
    table.add_column("#")
    table.add_column("City", style="bold")
    table.add_column("Average high", style="red")
    table.add_column("Average rain chance", style="cyan")
    number = 1
    for city in cities:
        table.add_row(
            str(number),
            city["name"],
            str(round(city["temp"], 1)) + " °C",
            str(city["rain_chance"]) + " %",
        )
        number = number + 1
    console.print(table)   


