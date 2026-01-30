from bot.client import BinanceClient
from bot.validators import validate_inputs

class OrderService:
    def __init__(self):
        self.client = BinanceClient()

    def place_order(self, symbol, side, order_type, quantity, price=None):
        validate_inputs(symbol, side, order_type, quantity, price)

        order = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            order["price"] = price
            order["timeInForce"] = "GTC"

        return self.client.place_order(**order)
