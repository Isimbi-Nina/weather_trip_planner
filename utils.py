
#Rainy days are set to True otherwise False
def filter_rain(days, rainy):
    result = []
    for day in days:
        if (day["rain_chance"] >= 50) == rainy:
            result.append(day)
    return result 


#Keep days whose highest temp is between min_temp and max_temp
def filter_temp(days, min_temp, max_temp):
    result = []
    for day in days:
        if min_temp <=day["temp_max"] <= max_temp:
            result.append(day)
    return result

#Sort list of dictionaries by key
def sort_by(items, key, reverse):
    return sorted(items, key=lambda item: item[key], reverse=reverse)

#Rank days from best to worst for an outing
def rank_days(days):
    return sorted(days, key=lambda day: day["rain_chance"] + abs(day["temp_max"] - 22))

#Packing tips
def packing_list(days):
    items = []
    if  max(day["rain_chance"] for day in days) >=50:
        items.append("umbrella or raincoat")
    if min(day["temp_min"] for day in days) < 12:
        items.append("warm jacket")
    if max(day["temp_max"] for day in days) > 28:
        items.append("sunscreen and a water bottle")
    if len(items) == 0:
        items.append("light, comfortable clothes")
    return items
                


               