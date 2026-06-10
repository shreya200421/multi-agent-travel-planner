def calculate_trip_cost(
    flight,
    hotel,
    attractions,
    nights
):

    flight_cost = flight["price"]

    hotel_cost = (
        hotel["price_per_night"]
        * nights
    )

    attraction_cost = sum(
        attraction["entry_fee"]
        for attraction in attractions
    )

    total_cost = (
        flight_cost
        + hotel_cost
        + attraction_cost
    )

    return {
        "flight_cost": flight_cost,
        "hotel_cost": hotel_cost,
        "attraction_cost": attraction_cost,
        "total_cost": total_cost
    }


if __name__ == "__main__":

    flight = {
        "price": 5400
    }

    hotel = {
        "price_per_night": 2500
    }

    attractions = [
        {
            "entry_fee": 50
        },
        {
            "entry_fee": 400
        }
    ]

    print(
        calculate_trip_cost(
            flight,
            hotel,
            attractions,
            3
        )
    )
