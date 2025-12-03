import logging
from binance import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException

logging.basicConfig(
    filename="bot.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret, testnet=testnet)

        # Force futures testnet URL
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

    #MARKET ORDER
    def place_market_order(self, symbol, side, quantity):
        try:
            logging.info(f"Sending MARKET {side} order: {symbol} qty={quantity}")

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="MARKET",
                quantity=quantity
            )
            logging.info(f"Response: {order}")
            return order

        except BinanceAPIException as e:
            logging.error(f"API Error: {e}")
            raise
        except BinanceOrderException as e:
            logging.error(f"Order Error: {e}")
            raise

    # ---- LIMIT ORDER ----
    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logging.info(
                f"Sending LIMIT {side} order: {symbol} qty={quantity}, price={price}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side.upper(),
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )
            logging.info(f"Response: {order}")
            return order

        except BinanceAPIException as e:
            logging.error(f"API Error: {e}")
            raise
        except BinanceOrderException as e:
            logging.error(f"Order Error: {e}")
            raise
