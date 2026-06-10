from mcp_servers.maps_mcp import get_attractions


def get_free_attractions(city):
    attractions = get_attractions(city)

    free_attractions = []

    for attraction in attractions:
        if attraction["entry_fee"] == 0:
            free_attractions.append(attraction)

    return free_attractions


def get_attractions_by_type(city, attraction_type):
    attractions = get_attractions(city)

    matching_attractions = []

    for attraction in attractions:
        if attraction["type"].lower() == attraction_type.lower():
            matching_attractions.append(attraction)

    return matching_attractions


def get_top_attractions(city):
    attractions = get_attractions(city)

    return attractions[:5]


if __name__ == "__main__":

    print("\nFREE ATTRACTIONS\n")
    print(get_free_attractions("Goa"))

    print("\nBEACH ATTRACTIONS\n")
    print(
        get_attractions_by_type(
            "Goa",
            "Beach"
        )
    )

    print("\nTOP ATTRACTIONS\n")
    print(get_top_attractions("Goa"))
