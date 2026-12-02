import json
from decimal import Decimal


def calculate_profit(file_name: str) -> None:
    with (open(file_name, "r") as file):
        transactions = json.load(file)

        money: Decimal = Decimal("0")
        matecoins: Decimal = Decimal("0")

        for transaction in transactions:
            if transaction["bought"]:
                matecoins += Decimal(transaction["bought"])
                amount = Decimal(transaction["bought"]) * Decimal(
                    transaction["matecoin_price"])
                money -= amount

            if transaction["sold"]:
                matecoins -= Decimal(transaction["sold"])
                amount = Decimal(transaction["sold"]) * Decimal(
                    transaction["matecoin_price"])
                money += amount

        profits_json = {
            "earned_money": str(money),
            "matecoin_account": str(matecoins)
        }

        with open("profit.json", "w") as file:
            json.dump(profits_json, file, indent=2)
