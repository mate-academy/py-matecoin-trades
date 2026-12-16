import json

from decimal import Decimal


def calculate_profit(filename: str) -> None:
    with open(filename, "r") as trades_file:
        trades = json.load(trades_file)
        earned_money = Decimal("0")
        matecoin_account = Decimal("0")

        for trade in trades:
            if trade["bought"]:
                earned_money -= (
                    Decimal(trade["bought"])
                    * Decimal(trade["matecoin_price"])
                )
                matecoin_account += Decimal(trade["bought"])
            if trade["sold"]:
                earned_money += (
                    Decimal(trade["sold"])
                    * Decimal(trade["matecoin_price"])
                )
                matecoin_account -= Decimal(trade["sold"])
    with open("profit.json", "w") as profit_file:
        profit_dict = {
            "earned_money": str(earned_money),
            "matecoin_account": str(matecoin_account)
        }
        json.dump(profit_dict, profit_file, indent=2)
