import json
from decimal import Decimal


def calculate_profit(json_file: str) -> None:
    with open(json_file, "r") as file:
        our_list_dict = json.load(file)

    earned_money = Decimal("0")
    matecoin_account = Decimal("0")
    for operation in our_list_dict:
        if operation["bought"] is not None:
            earned_money -= (
                Decimal(operation["bought"])
                * Decimal(operation["matecoin_price"]))
            matecoin_account += Decimal(operation["bought"])
        if operation["sold"] is not None:
            earned_money += (
                Decimal(operation["sold"])
                * Decimal(operation["matecoin_price"]))
            matecoin_account -= Decimal(operation["sold"])
    new_dict = {"earned_money": str(earned_money),
                "matecoin_account": str(matecoin_account)}
    with open("profit.json", "w") as file:
        json.dump(new_dict, file, indent=2)
