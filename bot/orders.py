def place_order(client, symbol, side, order_type, quantity, price=None):

    params = {
        "symbol": symbol.upper(),
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT order")
        params["price"] = price
        params["timeInForce"] = "GTC"

    response = client.create_order(**params)

    return {
        "orderId": response.get("orderId"),
        "status": response.get("status"),
        "executedQty": response.get("executedQty"),
        "avgPrice": response.get("avgPrice", "N/A")
    }
