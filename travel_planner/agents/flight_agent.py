from mcp_servers.travel_mcp import get_flights

def get_cheapest_flight(source, destination):
    flights = get_flights(source, destination)

    if flights:
        cheapest_flight = min(
            flights,
            key=lambda flight: flight["price"]
        )

        return cheapest_flight

    return None

def duration_to_minutes(duration):
  parts=duration.split()
  hours=int(parts[0].replace("h",""))
  minutes=int(parts[1].replace("m",""))
  
  return hours*60+minutes
print(duration_to_minutes("2h 30m"))


def get_fastest_flight(source, destination):
    flights = get_flights(source, destination)

    if flights:
        fastest_flight = min(
            flights,
            key=lambda flight: duration_to_minutes(
                flight["duration"]
            )
        )

        return fastest_flight

    return None
def get_budget_flights(source, destination, budget):
    flights = get_flights(source, destination)

    budget_flights = []

    for flight in flights:
        if flight["price"] <= budget:
            budget_flights.append(flight)

    return budget_flights
def get_morning_flights(source, destination):
    flights = get_flights(source, destination)

    morning_flights = []

    for flight in flights:
        hour = int(flight["departure"].split(":")[0])

        if hour < 12:
            morning_flights.append(flight)

    return morning_flights
def get_best_value_flight(source, destination):
    flights = get_flights(source, destination)

    if not flights:
        return None

    best_flight = min(
        flights,
        key=lambda flight:
        flight["price"] +
        duration_to_minutes(flight["duration"]) * 10
    )

    return best_flight
