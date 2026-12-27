import json
from decimal import Decimal


def calculate_profit(filename: str) -> None:
    with open(filename) as f:
        trades = json.load(f)
    earned_money = Decimal("0")
    matecoin_account = Decimal("0")
    for trade in trades:
        bought = trade["bought"]
        sold = trade["sold"]
        matecoin_price = Decimal(trade["matecoin_price"])
        if bought is not None:
            bought = Decimal(bought)
            earned_money = earned_money - bought * matecoin_price
            matecoin_account += bought
        if sold is not None:
            sold = Decimal(sold)
            earned_money = earned_money + sold * matecoin_price
            matecoin_account -= sold
    profit = {
        "earned_money": str(earned_money),
        "matecoin_account": str(matecoin_account),
    }
    with open("profit.json", "w") as f:
        json.dump(profit, f)


calculate_profit("app/trades.json")
