from decimal import Decimal
import json


def calculate_profit(file_name: str) -> None:
    # Read the trades from the json file using json.load
    with open(file_name, "r", encoding="utf-8") as f:
        trades = json.load(f)

    earned_money = Decimal("0")
    matecoin_account = Decimal("0")

    for trade in trades:
        bought = trade.get("bought")
        sold = trade.get("sold")
        price = Decimal(trade["matecoin_price"])

        if bought is not None:
            bought_vol = Decimal(bought)
            matecoin_account += bought_vol
            earned_money -= bought_vol * price

        if sold is not None:
            sold_vol = Decimal(sold)
            matecoin_account -= sold_vol
            # Receiving money from selling coins increases earned_money
            earned_money += sold_vol * price

    # Prepare the result dictionary with numbers converted to string format
    result = {
        "earned_money": str(earned_money),
        "matecoin_account": str(matecoin_account),
    }

    # Save the result into profit.json using json.dump
    with open("profit.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)


if __name__ == "__main__":
    # Example usage (assuming your input is saved as 'trades.json'):
    # calculate_profit("trades.json")
    pass
