import argparse
import sys

from bot.client import BinanceClientError
from bot.logging_config import setup_logging
from bot.orders import OrderService
from bot.validators import validate_order_input


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Place Binance Futures Testnet orders.")
    parser.add_argument("--symbol", required=True, help="USDT-M symbol, for example BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")
    return parser


def print_request_summary(order: dict) -> None:
    print("\nOrder Request")
    print("-------------")
    print(f"Symbol   : {order['symbol']}")
    print(f"Side     : {order['side']}")
    print(f"Type     : {order['order_type']}")
    print(f"Quantity : {order['quantity']}")
    if order["price"] is not None:
        print(f"Price    : {order['price']}")


def print_response(response: dict) -> None:
    print("\nOrder Response")
    print("--------------")
    print(f"Order ID     : {response.get('orderId', 'N/A')}")
    print(f"Status       : {response.get('status', 'N/A')}")
    print(f"Executed Qty : {response.get('executedQty', 'N/A')}")
    print(f"Avg Price    : {response.get('avgPrice', 'N/A')}")
    print("\nSuccess: order placed on Binance Futures Testnet.")


def main() -> int:
    setup_logging()
    parser = build_parser()
    args = parser.parse_args()

    try:
        order = validate_order_input(
            symbol=args.symbol,
            side=args.side,
            order_type=args.order_type,
            quantity=args.quantity,
            price=args.price,
        )
        print_request_summary(order)

        service = OrderService()
        response = service.place_order(
            symbol=order["symbol"],
            side=order["side"],
            order_type=order["order_type"],
            quantity=order["quantity"],
            price=order["price"],
        )
        print_response(response)
        return 0
    except (ValueError, BinanceClientError) as exc:
        print(f"\nFailure: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
