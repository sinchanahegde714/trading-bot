from .client import BinanceClient
from .logging_config import setup_logger

logger = setup_logger()


def place_order(api_key, api_secret, symbol, side, order_type, quantity, price=None):

    try:
        client = BinanceClient(api_key, api_secret)

        order_data = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            order_data["price"] = price
            order_data["timeInForce"] = "GTC"

        logger.info(f"Placing order: {order_data}")

        response = client.create_order(**order_data)

        logger.info(f"Response: {response}")

        return response

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        raise