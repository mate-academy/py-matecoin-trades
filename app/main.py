import json
import decimal


def calculate_profit(file_name: str) -> None:
    with open(file_name, "r", encoding="utf-8") as file:
        trades = json.load(file)

    earned_money = decimal.Decimal(0)
    matecoin_account = decimal.Decimal(0)

    for trade in trades:
        price = decimal.Decimal(trade["matecoin_price"])
        if trade["bought"] is not None:
            bought_amount = decimal.Decimal(trade["bought"])
            matecoin_account += bought_amount
            earned_money -= bought_amount * price
        if trade["sold"] is not None:
            sold_amount = decimal.Decimal(trade["sold"])
            matecoin_account -= sold_amount
            earned_money += sold_amount * price

        result = {
            "earned_money": str(earned_money),
            "matecoin_account": str(matecoin_account),
        }
        with open("profit.json", "w", encoding="utf-8") as file:
            json.dump(result, file, indent=2)
