from Tools.flight_tool import search_flights

from Tools.hotel_tool import (
    search_best_hotels
)

from Tools.places_tool import (
    search_best_places
)

from Tools.budget_tool import calculate_budget


def run_travel_agent(
    source,
    destination,
    days
):

    flights = search_flights(
        source,
        destination
    )

    hotels = search_best_hotels(
        destination
    )

    places = search_best_places(
        destination
    )

    budget = calculate_budget(
        flight_price=5000,
        hotel_price_per_night=3000,
        number_of_days=days,
        local_expense_per_day=1000
    )

    return {
        "flights": flights,
        "hotels": hotels,
        "places": places,
        "budget": budget
    }