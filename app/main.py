import json
from decimal import Decimal


def calculate_profit(filename: str) -> None:
    with open(filename, encoding="utf-8") as trades_file:
        trades = json.load(trades_file)

    earned_money = Decimal("0")
    matecoin_account = Decimal("0")

    for trade in trades:
        bought = Decimal(trade["bought"] or "0")
        sold = Decimal(trade["sold"] or "0")
        price = Decimal(trade["matecoin_price"])
        net_coins = bought - sold

        matecoin_account += net_coins
        earned_money -= net_coins * price

    profit = {
        "earned_money": format(earned_money, "f"),
        "matecoin_account": format(matecoin_account, "f"),
    }
    with open("profit.json", "w", encoding="utf-8") as profit_file:
        json.dump(profit, profit_file, indent=2)
