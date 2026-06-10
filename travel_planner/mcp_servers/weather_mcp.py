import json


def load_weather():
    with open("data/weather.json", "r") as file:
        weather_data = json.load(file)

    return weather_data


def get_weather(city):
    weather_data = load_weather()

    matching_weather = []

    for weather in weather_data:
        if weather["city"].lower() == city.lower():
            matching_weather.append(weather)

    return matching_weather


if __name__ == "__main__":
    print(get_weather("Goa"))
