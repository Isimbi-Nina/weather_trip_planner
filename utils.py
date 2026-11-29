
def filter_rain(days, rainy):
    result = []
    for day in days:
        if (day["rain_chance"] >= 50) == rainy:
            result.append(day)
    return result 



def filter_temp(days, min_temp, max_temp):
    result = []
    for day in days:
        if min_temp <=day["temp_max"] <= max_temp:
            result.append(day)
    return result

def sort_by(items, key, reverse):
    return sorted(items, key=lambda item: item[key], reverse=reverse)

               