import json
from decimal import Decimal


def calculate_profit(name: str) -> None:
    with open(name, "r") as file:
        data_of_trades = json.load(file)

    on_account = 0
    result_of_sell = 0
    for item in data_of_trades:
        currency = Decimal(item["matecoin_price"])
        if item["bought"] is not None:
            on_account += Decimal(item["bought"])
            result_of_sell -= Decimal(item["bought"]) * currency
        if item["sold"] is not None:
            on_account -= Decimal(item["sold"])
            result_of_sell += Decimal(item["sold"]) * currency

    result_dict = {
        "earned_money": str(result_of_sell),
        "matecoin_account": str(on_account)
    }

    with open('profit.json', 'w') as json_file:
        json.dump(result_dict, json_file, indent=2)
