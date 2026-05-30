# =========================
# Budget Calculator
# =========================

def calculate_budget(
    flight_price,
    hotel_price_per_night,
    number_of_days,
    local_expense_per_day
):

    hotel_cost = (
        hotel_price_per_night
        * number_of_days
    )

    local_expense = (
        local_expense_per_day
        * number_of_days
    )

    total_budget = (
        flight_price
        + hotel_cost
        + local_expense
    )

    return {
        "Flight Cost": flight_price,
        "Hotel Cost": hotel_cost,
        "Local Expense": local_expense,
        "Total Budget": total_budget
    }


# =========================
# Test
# =========================

if __name__ == "__main__":

    budget = calculate_budget(
        flight_price=5000,
        hotel_price_per_night=3000,
        number_of_days=3,
        local_expense_per_day=1000
    )

    print(budget)