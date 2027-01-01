import json
from decimal import Decimal


def calculate_profit(file_name: str) -> None:
    with open(file_name, "r") as f:
        py_file = json.load(f)
        coins = Decimal("0")
        money = Decimal("0")

    for trade in py_file:
        if trade["bought"] is not None:
            coins_amount = Decimal(trade["bought"])
            price_of_coins = Decimal(trade["matecoin_price"])
            result_1 = coins_amount * price_of_coins
            coins += coins_amount
            money -= result_1
        if trade["sold"] is not None:
            coins_amount = Decimal(trade["sold"])
            price_of_coins = Decimal(trade["matecoin_price"])
            result_2 = coins_amount * price_of_coins
            coins -= coins_amount
            money += result_2
    trade_results = {
        "earned_money": str(money),
        "matecoin_account": str(coins)
    }

    with open("profit.json", "w") as f:
        json.dump(trade_results, f, indent=2)


if __name__ == "__main__":
    calculate_profit("trades.json")
