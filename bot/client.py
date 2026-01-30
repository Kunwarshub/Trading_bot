from binance.client import Client
from dotenv import load_dotenv
import os
import time
from bot.logging_config import get_logger

load_dotenv()
logger = get_logger()

class BinanceClient:
    def __init__(self):
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API keys not found")

        self.client = Client(
            api_key=api_key,
            api_secret=api_secret,
            testnet=True
        )

        self._sync_time()

        # Testnet futures endpoint
        self.client.FUTURES_URL = "https://testnet.binancefuture.com"

    def _sync_time(self):
        server_time = self.client.futures_time()["serverTime"]
        local_time = int(time.time() * 1000)

        self.client.timestamp_offset = server_time - local_time

        logger.info(
            f"Time synced. Offset = {self.client.timestamp_offset} ms"
        )

    def place_order(self, **kwargs):
        try:
            logger.info(f"Placing order: {kwargs}")
            return self.client.futures_create_order(**kwargs)
        except Exception as e:
            logger.error(str(e))
            raise
