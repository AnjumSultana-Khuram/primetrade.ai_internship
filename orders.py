import logging

def place_market_order(client, symbol, side, quantity):
    try:
        logging.info(f"MARKET ORDER → {symbol} {side} {quantity}")

        res = client.place_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"RESPONSE → {res}")
        return res

    except Exception as e:
        logging.error(f"MARKET ERROR → {str(e)}")
        raise


def place_limit_order(client, symbol, side, quantity, price):
    try:
        logging.info(f"LIMIT ORDER → {symbol} {side} {quantity} @ {price}")

        res = client.place_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logging.info(f"RESPONSE → {res}")
        return res

    except Exception as e:
        logging.error(f"LIMIT ERROR → {str(e)}")
        raise