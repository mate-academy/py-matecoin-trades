import json
from decimal import Decimal
from pathlib import Path


def calculate_profit(filename: str) -> None:
    with open(filename, encoding="utf-8") as trades_file:
        trades = json.load(trades_file)

    earned_money = Decimal("0")
    matecoin_account = Decimal("0")

    for trade in trades:
        bought = Decimal(trade["bought"] or "0")
        sold = Decimal(trade["sold"] or "0")
        price = Decimal(trade["matecoin_price"])

        earned_money += (sold - bought) * price
        matecoin_account += bought - sold

    profit = {
        "earned_money": str(earned_money),
        "matecoin_account": str(matecoin_account),
    }
    with open("profit.json", "w", encoding="utf-8") as profit_file:
        json.dump(profit, profit_file, indent=2)


if __name__ == "__main__":
    calculate_profit(str(Path(__file__).with_name("trades.json")))
