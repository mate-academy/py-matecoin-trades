import json
import os
from collections import Counter
from decimal import Decimal


def main() -> None:
    path = os.path.join(os.path.dirname(__file__), "trades.json")
    with open(path, encoding="utf-8") as file:
        trades = json.load(file)
    total = sum(
        Decimal(trade["price"]) * Decimal(trade["quantity"])
        for trade in trades
    )
    counts = Counter(trade["seller"] for trade in trades)
    print(f"Total volume: {total}")
    for seller in sorted(counts):
        print(f"{seller}: {counts[seller]}")


if __name__ == "__main__":
    main()
