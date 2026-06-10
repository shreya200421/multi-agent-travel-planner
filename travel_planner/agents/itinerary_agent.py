from agents.flight_agent import get_cheapest_flight
from agents.hotel_agent import get_best_value_hotel
from agents.weather_agent import get_weather_summary
from agents.attraction_agent import get_top_attractions

from utils.expense_planner import calculate_trip_cost
from utils.day_planner import generate_day_wise_plan


def create_itinerary(
    source,
    destination,
    nights=3,
    days=3
):

    flight = get_cheapest_flight(
        source,
        destination
    )

    hotel = get_best_value_hotel(
        destination
    )

    weather = get_weather_summary(
        destination
    )

    attractions = get_top_attractions(
        destination
    )

    expenses = calculate_trip_cost(
        flight,
        hotel,
        attractions,
        nights
    )

    attraction_names = [
        attraction["name"]
        for attraction in attractions
    ]

    day_plan = generate_day_wise_plan(
        attraction_names,
        days
    )

    return {
        "flight": flight,
        "hotel": hotel,
        "weather": weather,
        "attractions": attractions,
        "expenses": expenses,
        "day_plan": day_plan
    }


if __name__ == "__main__":

    print(
        create_itinerary(
            "Delhi",
            "Goa"
        )
    )
