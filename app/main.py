import decimal
import json


def calculate_profit(trades_information_file: str) -> None:
    with open(trades_information_file) as trades_information:
        trades_data = json.load(trades_information)

    profit = decimal.Decimal("0")
    account = decimal.Decimal("0")
    for trade in trades_data:
        price = decimal.Decimal(str(trade["matecoin_price"]))
        if trade["bought"]:
            quantity = decimal.Decimal(str(trade["bought"]))
            profit -= price * quantity
            account += quantity
        if trade["sold"]:
            quantity = decimal.Decimal(str(trade["sold"]))
            profit += price * quantity
            account -= quantity

    summary = {
        "earned_money": str(profit),
        "matecoin_account": str(account)
    }

    with open("profit.json", "w") as profit_file:
        json.dump(summary, profit_file, indent=2)
