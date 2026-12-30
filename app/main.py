import json
import decimal


def calculate_profit(file_name: str) -> None:
    with open(file_name, "r") as f:
        trades = json.load(f)
    bought = 0
    sold = 0
    earned_money = 0
    for dikt in trades:
        for key in dikt:
            if key == "bought" and dikt[key] is not None:
                bought += decimal.Decimal(dikt[key])
                earned_money -= (decimal.Decimal(dikt["bought"])
                                 * decimal.Decimal(dikt["matecoin_price"]))
            if key == "sold" and dikt[key] is not None:
                sold += decimal.Decimal(dikt[key])
                earned_money += (decimal.Decimal(dikt["sold"])
                                 * decimal.Decimal(dikt["matecoin_price"]))
    matecoin_account = bought - sold
    with open("profit.json", "w") as f:
        json.dump(
            {
                "earned_money": str(earned_money),
                "matecoin_account": str(matecoin_account),
            }, f, indent=2
        )
