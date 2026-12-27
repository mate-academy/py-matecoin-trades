import json
from decimal import Decimal


def calculate_profit(file_name: str) -> None:
    trades = json.load(open(file_name))
    spend_total = 0
    sold_total = 0
    coin_total = 0
    for trade in trades:
        if trade["bought"]:
            spend_total += (Decimal(trade["bought"])
                            * Decimal(trade["matecoin_price"]))
            coin_total += Decimal(trade["bought"])
        if trade["sold"]:
            sold_total += (Decimal(trade["sold"])
                           * Decimal(trade["matecoin_price"]))
            coin_total -= Decimal(trade["sold"])
    with open("profit.json", "w") as file:
        json.dump({"earned_money": str(sold_total - spend_total),
                   "matecoin_account": str(coin_total)}, file, indent=2)
