import json
from decimal import Decimal


def calculate_profit(file_name: str) -> None:
    with open(file_name, encoding="utf-8") as source:
        trades = json.load(source)

    balance = Decimal(0)
    earnings = Decimal(0)
    for trade in trades:
        bought = Decimal(trade["bought"] or 0)
        sold = Decimal(trade["sold"] or 0)
        change = bought - sold
        balance += change
        earnings -= change * Decimal(trade["matecoin_price"])

    profit = {
        "earned_money": str(earnings),
        "matecoin_account": str(balance),
    }
    with open("profit.json", "w", encoding="utf-8") as output:
        json.dump(profit, output, indent=2)
