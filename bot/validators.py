VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT"}


def normalize_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not symbol:
        raise ValueError("symbol is required")
    if not symbol.endswith("USDT"):
        raise ValueError("symbol should be a USDT-M futures pair, for example BTCUSDT")
    return symbol


def normalize_side(side: str) -> str:
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValueError("side must be BUY or SELL")
    return side


def normalize_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError("order type must be MARKET or LIMIT")
    return order_type


def validate_positive_number(value: float, field_name: str) -> float:
    if value <= 0:
        raise ValueError(f"{field_name} must be greater than 0")
    return value


def validate_order_input(
    symbol: str,
    side: str,
    order_type: str,
    quantity: float,
    price: float | None,
) -> dict:
    normalized_type = normalize_order_type(order_type)
    validated = {
        "symbol": normalize_symbol(symbol),
        "side": normalize_side(side),
        "order_type": normalized_type,
        "quantity": validate_positive_number(quantity, "quantity"),
        "price": None,
    }

    if normalized_type == "LIMIT":
        if price is None:
            raise ValueError("price is required for LIMIT orders")
        validated["price"] = validate_positive_number(price, "price")
    elif price is not None:
        raise ValueError("price should only be provided for LIMIT orders")

    return validated
