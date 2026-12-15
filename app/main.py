import json


from decimal import Decimal


def calculate_profit(
        file_name: str
) -> None:
    with open(file_name) as json_input_file:
        input_data = json.load(json_input_file)

    output_dict = {
        "earned_money": Decimal("0.0"),
        "matecoin_account": Decimal("0.0")
    }

    for single_trade in input_data:
        output_dict["earned_money"] += (
            Decimal(single_trade["matecoin_price"])
            * (
                Decimal(
                    single_trade["sold"] if single_trade["sold"] else "0"
                )
                - Decimal(
                    single_trade["bought"] if single_trade["bought"] else "0"
                )
            )
        )
        output_dict["matecoin_account"] -= (
            Decimal(
                single_trade["sold"] if single_trade["sold"] else "0"
            )
            - Decimal(
                single_trade["bought"] if single_trade["bought"] else "0"
            )
        )

    output_dict["earned_money"] = str(output_dict["earned_money"])
    output_dict["matecoin_account"] = str(output_dict["matecoin_account"])

    with open("profit.json", "w") as json_output_file:
        json.dump(
            output_dict,
            json_output_file,
            indent=2
        )
