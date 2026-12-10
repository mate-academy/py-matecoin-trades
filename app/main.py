import json
from decimal import Decimal


def calculate_profit(filename: str) -> None:
    with open(filename, "r") as file:
        my_data = json.load(file)
    total_profit = Decimal("0")
    total_matecoin = Decimal("0")
    for single_trade in my_data:
        if single_trade["bought"] is not None:
            total_profit -= (Decimal(single_trade["bought"])
                             * Decimal(single_trade["matecoin_price"]))
            total_matecoin += Decimal(single_trade["bought"])
        if single_trade["sold"] is not None:
            total_profit += (Decimal(single_trade["sold"])
                             * Decimal(single_trade["matecoin_price"]))
            total_matecoin -= Decimal(single_trade["sold"])

    profit_string = {
        "earned_money": str(total_profit),
        "matecoin_account": str(total_matecoin)}

    with open("profit.json", "w") as file:
        json.dump(profit_string, file, indent=2)
