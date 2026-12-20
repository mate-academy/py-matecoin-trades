import json

from decimal import Decimal


def calculate_profit(path: str) -> None:
    with open(path, "r") as file:
        trades = json.load(file)
        balance = Decimal("0")
        total_profit = Decimal("0")
        for trade in trades:
            if trade["bought"] is not None:
                total_profit -= (
                    Decimal(trade["matecoin_price"])
                    * Decimal(trade["bought"]))
                balance += Decimal(trade["bought"])
            if trade["sold"] is not None:
                total_profit += (
                    Decimal(trade["matecoin_price"])
                    * Decimal(trade["sold"]))
                balance -= Decimal(trade["sold"])
        results = {
            "earned_money": str(total_profit),
            "matecoin_account": str(balance)}
        with open("profit.json", "w") as file:
            json.dump(results, file, indent=2)
