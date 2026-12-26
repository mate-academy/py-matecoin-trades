import json
from decimal import Decimal


def calculate_profit(filename: str) -> None:
    with open(filename, encoding="utf-8") as file:
        trades = json.load(file)
    earned = Decimal("0")
    account = Decimal("0")
    for trade in trades:
        amount = Decimal(str(trade["amount"]))
        price = Decimal(str(trade["price"]))
        if trade["operation"] == "bought":
            earned -= amount * price
            account += amount
        elif trade["operation"] == "sold":
            earned += amount * price
            account -= amount
    result = {
        "earned": str(earned),
        "matecoins_on_account": str(account),
    }
    with open("app/profit.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=2)
