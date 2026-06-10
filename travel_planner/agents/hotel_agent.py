from mcp_servers.travel_mcp import get_hotels


def get_cheapest_hotel(city):
    hotels = get_hotels(city)

    if hotels:
        return min(
            hotels,
            key=lambda hotel: hotel["price_per_night"]
        )

    return None


def get_best_rated_hotel(city):
    hotels = get_hotels(city)

    if hotels:
        return max(
            hotels,
            key=lambda hotel: hotel["rating"]
        )

    return None


def get_budget_hotels(city, budget):
    hotels = get_hotels(city)

    budget_hotels = []

    for hotel in hotels:
        if hotel["price_per_night"] <= budget:
            budget_hotels.append(hotel)

    return budget_hotels


def get_best_value_hotel(city):
    hotels = get_hotels(city)

    if not hotels:
        return None

    return min(
        hotels,
        key=lambda hotel:
        hotel["price_per_night"] / hotel["rating"]
    )


if __name__ == "__main__":
    print(get_cheapest_hotel("Delhi"))
    print(get_best_rated_hotel("Delhi"))
