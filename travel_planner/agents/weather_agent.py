from mcp_servers.weather_mcp import get_weather


def get_best_weather_day(city):
    weather_data = get_weather(city)

    for weather in weather_data:
        if weather["condition"] == "Sunny":
            return weather

    return weather_data[0] if weather_data else None


def get_rainy_days(city):
 weather_data=get_weather(city)
 rainy_days=[]


 for weather in weather_data:
   if weather["condition"].lower()== "rainy":
     rainy_days.append(weather)
 return rainy_days

def get_partly_cloudy_days(city):
    weather_data = get_weather(city)

    partly_cloudy_days = []

    for weather in weather_data:
        if weather["condition"].lower() == "partly cloudy":
            partly_cloudy_days.append(weather)

    return partly_cloudy_days
def get_weather_by_condition(city, condition):
    weather_data = get_weather(city)

    matching_days = []

    for weather in weather_data:
        if weather["condition"].lower() == condition.lower():
            matching_days.append(weather)

    return matching_days





def get_weather_summary(city):
    return {
        "best_day": get_best_weather_day(city),
        "rainy_days": get_weather_by_condition(city, "Rainy"),
        "sunny_days": get_weather_by_condition(city, "Sunny"),
        "cloudy_days": get_weather_by_condition(city, "Cloudy"),
        "partly_cloudy_days": get_weather_by_condition(
            city,
            "Partly Cloudy"
        )
    }
