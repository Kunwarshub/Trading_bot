import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from bot.orders import OrderService

def main():
    print("\n📈 Binance Futures Trading Bot")
    print("-" * 35)

    symbol = input("Enter Symbol (e.g. BTCUSDT): ").upper()
    side = input("Side (BUY / SELL): ").upper()
    order_type = input("Order Type (MARKET / LIMIT): ").upper()
    quantity = float(input("Quantity: "))

    price = None
    if order_type == "LIMIT":
        price = float(input("Price: "))

    print("\n🔄 Placing order...\n")

    service = OrderService()

    result = service.place_order(
        symbol=symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=price
    )

    print("\n✅ ORDER PLACED SUCCESSFULLY")
    print(f"Order ID: {result.get('orderId')}")
    print(f"Status: {result.get('status')}")
    print(f"Executed Qty: {result.get('executedQty')}")
    print(f"Avg Price: {result.get('avgPrice', 'N/A')}")

if __name__ == "__main__":
    main()
