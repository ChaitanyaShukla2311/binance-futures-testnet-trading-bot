import logging
from typing import Optional, Dict, Any
from .client import BinanceClientWrapper  # Fix this line!
from .validators import validate_order_params, ValidationError

logger = logging.getLogger(__name__)

def execute_trade(
    api_key: str,
    api_secret: str,
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: Optional[str] = None,
    stop_price: Optional[str] = None
) -> Dict[str, Any]:
    """Main function to execute a trade order."""
    logger.info("=" * 50)
    logger.info("Starting Trade Execution")
    logger.info("=" * 50)
    
    # Step 1: Validate input parameters
    logger.info("Validating input parameters...")
    try:
        validated = validate_order_params(
            symbol, side, order_type, quantity, price, stop_price
        )
        print("Validated =", validated)
        print("Type =", type(validated))
        logger.info("Input validation successful")
        logger.debug(f"Validated params: {validated}")
    except ValidationError as e:
        logger.error(f"Validation failed: {e}")
        raise
    
    # Step 2: Initialize client
    logger.info("Initializing Binance client...")
    client = BinanceClientWrapper(api_key, api_secret)  # Fix this line too!
    
    # Step 3: Place order
    logger.info("Placing order with Binance...")
    result = client.place_order(
        symbol=validated['symbol'],
        side=validated['side'],
        order_type=validated['order_type'],
        quantity=validated['quantity'],
        price=validated['price'],
        stop_price=validated['stop_price']
    )
    
    logger.info("Trade execution completed successfully")
    return result