def generate_day_wise_plan(
    attractions,
    days
):

    itinerary = {}

    attractions_per_day = (
        len(attractions)
        // days
    )

    extra = (
        len(attractions)
        % days
    )

    start = 0

    for day in range(1, days + 1):

        count = attractions_per_day

        if extra > 0:
            count += 1
            extra -= 1

        itinerary[
            f"Day {day}"
        ] = attractions[
            start:start + count
        ]

        start += count

    return itinerary
if __name__ == "__main__":

    attractions = [
        "Fort Aguada",
        "Dudhsagar Falls",
        "Candolim Beach",
        "Chapora Fort",
        "Basilica of Bom Jesus"
    ]

    print(
        generate_day_wise_plan(
            attractions,
            4
        )
    )
