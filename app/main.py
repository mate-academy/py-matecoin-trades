import json

from decimal import Decimal


def calculate_profit(file_name: str) -> None:
    matecoin_account = Decimal("0")
    earned_money = Decimal("0")

    with open(file_name) as json_file:
        data = json.load(json_file)

        for deal in data:
            price = Decimal(deal["matecoin_price"])

            if deal["bought"] is not None:
                bought = Decimal(deal["bought"])
                matecoin_account += bought
                earned_money -= bought * price

            if deal["sold"] is not None:
                sold = Decimal(deal["sold"])
                matecoin_account -= sold
                earned_money += sold * price

        result = {
            "earned_money": str(earned_money),
            "matecoin_account": str(matecoin_account),
        }

    with open("profit.json", "w", encoding="utf-8") as profit_file:
        json.dump(result, profit_file, indent=2)
