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
