import json
from decimal import Decimal


def calculate_profit(filename: str) -> None:
    total_gained = 0
    total_spent = 0
    matecoin_amount = 0

    with open(filename) as f:
        trades = json.load(f)

    for trade in trades:
        if bought := trade.get("bought"):
            matecoin_purchased = Decimal(bought)
            buy_price = Decimal(trade["matecoin_price"])
            total_spent += matecoin_purchased * buy_price
            matecoin_amount += matecoin_purchased
        if sold := trade.get("sold"):
            matecoin_sold = Decimal(sold)
            sell_price = Decimal(trade["matecoin_price"])
            total_gained += matecoin_sold * sell_price
            matecoin_amount -= matecoin_sold

    profit = {
        "earned_money": f"{total_gained - total_spent}",
        "matecoin_account": f"{matecoin_amount}",
    }

    with open("profit.json", "w") as f:
        json.dump(profit, f, indent=2)
