import argparse
import sys

from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
)
from bot.orders import place_order
from bot.logging_config import setup_logger

logger = setup_logger()


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("symbol", help="Trading symbol (e.g. BTCUSDT)")
    parser.add_argument("side", help="BUY or SELL")
    parser.add_argument("order_type", help="MARKET or LIMIT")
    parser.add_argument("quantity", type=float, help="Order quantity")
    parser.add_argument(
        "price",
        type=float,
        nargs="?",
        help="Price (required for LIMIT orders)",
    )

    args = parser.parse_args()

    try:
        # Validation
        validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        validate_quantity(args.quantity)

        if order_type == "LIMIT":
            validate_price(args.price)

        logger.info(
            f"Order request | Symbol={args.symbol} "
            f"Side={side} Type={order_type} "
            f"Qty={args.quantity} Price={args.price}"
        )

        result = place_order(
            symbol=args.symbol,
            side=side,
            order_type=order_type,
            quantity=args.quantity,
            price=args.price,
        )

        print("\n✅ Order placed successfully")
        print("Order Summary:")
        for k, v in result.items():
            print(f"  {k}: {v}")

    except Exception as e:
        logger.error(f"Order failed: {e}")
        print("\n❌ Order failed")
        print(f"Reason: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
