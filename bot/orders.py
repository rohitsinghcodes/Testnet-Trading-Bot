from bot.client import BinanceFuturesClient


def place_order(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float = None
):
    client = BinanceFuturesClient()

    if order_type == "MARKET":
        response = client.place_market_order(
            symbol=symbol,
            side=side,
            quantity=quantity
        )

    elif order_type == "LIMIT":
        response = client.place_limit_order(
            symbol=symbol,
            side=side,
            quantity=quantity,
            price=price
        )

    else:
        raise ValueError("Unsupported order type")

    # Extract important response fields
    result = {
        "orderId": response.get("orderId"),
        "status": response.get("status"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice"),
        "symbol": response.get("symbol"),
        "side": response.get("side"),
        "type": response.get("type"),
    }

    return result
