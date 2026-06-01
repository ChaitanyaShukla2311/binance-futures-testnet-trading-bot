import logging
from typing import Optional, Dict, Any

logger = logging.getLogger(__name__)

class BinanceClientWrapper:
    """
    Wrapper for Binance Futures Testnet API.
    Handles authentication, connection, and error handling.
    """
    
    TESTNET_BASE_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str, api_secret: str):
        """
        Initialize the Binance client.
        """
        self.api_key = api_key
        self.api_secret = api_secret
        
        # Try multiple import methods for compatibility
        try:
            from binance.client import Client

            self.client = Client(api_key, api_secret)

            # Point futures requests to testnet
            self.client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
            
        except ModuleNotFoundError:
            try:
                from binance import Client
                import requests
                # Use direct REST API approach
                self.client = None
                self.session = requests.Session()
                self.session.headers.update({
                    'X-MBX-APIKEY': api_key,
                    'Content-Type': 'application/json'
                })
                raise ImportError("Switching to direct REST API method")
            except:
                raise ImportError("Install python-binance: pip install python-binance")
        
        logger.info(f"Binance Client initialized for Testnet")
    
    def new_order(self, **params) -> Dict[str, Any]:
        """Place order using direct REST API if library fails."""
        if self.client is not None:
            return self.client.new_order(**params)
        
        # Direct REST API fallback
        import time
        import hashlib
        import hmac
        from urllib.parse import urlencode
        
        timestamp = int(time.time() * 1000)
        params['timestamp'] = timestamp
        params['recvWindow'] = 5000
        
        # Sign the request
        query_string = urlencode(sorted(params.items()))
        signature = hmac.new(
            self.api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        url = f"{self.TESTNET_BASE_URL}/fapi/v1/order?{query_string}&signature={signature}"
        
        response = self.session.post(url)
        if response.status_code != 200:
            raise Exception(f"API Error: {response.text}")
        return response.json()
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: Optional[float] = None,
        stop_price: Optional[float] = None,
        time_in_force: str = "GTC"
    ) -> Dict[str, Any]:
        """Place an order."""
        params = {
            "symbol": symbol,
            "side": side.upper(),
            "quantity": quantity,
        }
        
        if order_type == "MARKET":
            params["type"] = "MARKET"
            
        elif order_type == "LIMIT":
            params["type"] = "LIMIT"
            params["price"] = price
            params["timeInForce"] = time_in_force
            
        elif order_type == "STOP":
            params["type"] = "STOP_LIMIT"
            params["price"] = price
            params["stopPrice"] = stop_price
            params["timeInForce"] = time_in_force
        
        logger.info(f"Placing Order: {params}")
        
        try:
            if self.client is not None:
             response = self.client.futures_create_order(**params)
            else:
                response = self.new_order(**params)
            
            logger.info(f"Order Success: {response}")
            return response
            
        except Exception as e:
            logger.error(f"Order Failed: {e}")
            raise