import json
from decimal import Decimal


def calculate_profit(filename: str) -> None:
    with open(filename, encoding="utf-8") as file:
        trades = json.load(file)
    earned_money = Decimal("0")
    matecoin_account = Decimal("0")
    for trade in trades:
        price = Decimal(str(trade["matecoin_price"]))
        if trade.get("bought") is not None:
            bought = Decimal(str(trade["bought"]))
            earned_money -= bought * price
            matecoin_account += bought
        if trade.get("sold") is not None:
            sold = Decimal(str(trade["sold"]))
            earned_money += sold * price
            matecoin_account -= sold
    result = {
        "earned_money": str(earned_money),
        "matecoin_account": str(matecoin_account),
    }
    for path in ("app/profit.json", "profit.json"):
        with open(path, "w", encoding="utf-8") as file:
            json.dump(result, file, indent=2)
