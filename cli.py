import argparse
from bot.orders import place_order
from bot.validators import validate_order

# ⚠️ Replace with your Binance Testnet API credentials
API_KEY = "91bo8IJMzrOxfNFtUl7NFbVzmtoqqukbdIsntD4NVI3j1NzF0Cvb0FUYKacmMYpa"
API_SECRET = "jp94Nbiq3f1dpmBPC6LDCWhgArRn0gqX7vBd2WCAUhJpulWu22zDpTfKmoVMjVry"


def main():

    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading pair (example: BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:

        validate_order(
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\nOrder Request Summary")
        print("----------------------")
        print("Symbol:", args.symbol)
        print("Side:", args.side)
        print("Type:", args.type)
        print("Quantity:", args.quantity)
        print("Price:", args.price)

        response = place_order(
            API_KEY,
            API_SECRET,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\nOrder Response")
        print("----------------------")
        print(response)

        if isinstance(response, dict) and "orderId" in response:
            print("Order ID:", response["orderId"])
            print("Status:", response["status"])
            print("Executed Qty:", response["executedQty"])
        else:
            print("Unexpected response from Binance")

    except Exception as e:
        print("\nOrder Failed:", str(e))


if __name__ == "__main__":
    main()