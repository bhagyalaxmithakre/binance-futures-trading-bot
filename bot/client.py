import logging
import os
from binance.client import Client
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self):
        load_dotenv()

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")

        if not api_key or not api_secret:
            raise ValueError("API Key or Secret not found in .env file")

        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

        logger.info("Binance Futures Testnet client initialized")

    def create_order(self, **kwargs):
        try:
            logger.info(f"Order Request: {kwargs}")
            response = self.client.futures_create_order(**kwargs)
            logger.info(f"Order Response: {response}")
            return response
        except Exception as e:
            logger.error(f"API Error: {str(e)}")
            raise