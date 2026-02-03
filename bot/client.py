import os
import logging
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from dotenv import load_dotenv

from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()


class BinanceFuturesClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise RuntimeError("Missing Binance API credentials")

        self.client = Client(api_key, api_secret)

        # IMPORTANT: Futures Testnet URL
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

        logger.info("Binance Futures Testnet client initialized")

    def place_market_order(self, symbol, side, quantity):
        try:
            logger.info(
                f"Placing MARKET order | Symbol={symbol} Side={side} Qty={quantity}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity
            )

            logger.info(f"Market order response: {order}")
            return order

        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"Binance API error: {e}")
            raise

        except Exception as e:
            logger.exception("Unexpected error while placing market order")
            raise

    def place_limit_order(self, symbol, side, quantity, price):
        try:
            logger.info(
                f"Placing LIMIT order | Symbol={symbol} Side={side} Qty={quantity} Price={price}"
            )

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                quantity=quantity,
                price=price,
                timeInForce="GTC"
            )

            logger.info(f"Limit order response: {order}")
            return order

        except (BinanceAPIException, BinanceRequestException) as e:
            logger.error(f"Binance API error: {e}")
            raise

        except Exception as e:
            logger.exception("Unexpected error while placing limit order")
            raise
