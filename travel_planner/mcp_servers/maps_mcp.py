import json


def load_attractions():
    with open("data/attractions.json", "r") as file:
        attractions = json.load(file)

    return attractions


def get_attractions(city):
    attractions = load_attractions()

    attractions_of_city = []

    for attraction in attractions:
        if attraction["city"].lower() == city.lower():
            attractions_of_city.append(attraction)

    return attractions_of_city
if __name__ == "__main__":
    print(get_attractions("Goa"))
