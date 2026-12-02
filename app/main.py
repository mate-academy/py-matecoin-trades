from decimal import Decimal
import json


def calculate_profit(trades_file: str) -> None:
    with open(trades_file, "r", encoding="utf-8") as source_file:
        trades = json.load(source_file)

    earned_money = Decimal("0")
    matecoin_account = Decimal("0")

    for trade in trades:
        price = Decimal(str(trade["matecoin_price"]))
        if trade["bought"] is not None:
            bought = Decimal(str(trade["bought"]))
            matecoin_account += bought
            earned_money -= bought * price
        if trade["sold"] is not None:
            sold = Decimal(str(trade["sold"]))
            matecoin_account -= sold
            earned_money += sold * price

    result = {
        "earned_money": str(earned_money),
        "matecoin_account": str(matecoin_account),
    }

    with open("profit.json", "w", encoding="utf-8") as target_file:
        json.dump(result, target_file, indent=2)
