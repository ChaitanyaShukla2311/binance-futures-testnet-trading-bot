import argparse
import sys
import os
from dotenv import load_dotenv
# Add parent directory to path to allow imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot.logging_config import setup_logging
from bot.validators import validate_order_params, ValidationError
from bot.orders import execute_trade

# Initialize Logs
logger = setup_logging()
load_dotenv()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot (Testnet)")
    
    # API Credentials (Optional env vars)
    parser.add_argument("--api-key", help="Binance API Key")
    parser.add_argument("--api-secret", help="Binance API Secret")
    
    # Order Params
    parser.add_argument("symbol", help="Trading pair (e.g., BTCUSDT)")
    parser.add_argument("side", help="BUY or SELL", choices=["BUY", "SELL"])
    parser.add_argument("order_type", help="MARKET, LIMIT, or STOP", choices=["MARKET", "LIMIT", "STOP"])
    parser.add_argument("quantity", help="Quantity to trade")
    parser.add_argument("price", nargs="?", help="Limit Price (required for LIMIT/STOP)")
    parser.add_argument("stop_price", nargs="?", help="Stop Price (required for STOP orders)")
    
    args = parser.parse_args()
    
    # 1. Load Keys
    api_key = args.api_key or os.getenv("BINANCE_API_KEY")
    api_secret = args.api_secret or os.getenv("BINANCE_API_SECRET")
    
    if not api_key or not api_secret:
        print("Error: API Key and Secret required. Pass as arguments or set in .env")
        sys.exit(1)

    # 2. Validate Input
    try:
        validate_order_params(
            args.symbol, args.side, args.order_type, 
            args.quantity, args.price, args.stop_price
        )
    except ValidationError as e:
        logger.error(f"Input Validation Failed: {e}")
        print(f"Error: {e}")
        sys.exit(1)

    # 3. Execute Order
    try:
        print(f"\n--- Processing Order Request ---")
        print(f"Symbol: {args.symbol}")
        print(f"Side:   {args.side}")
        print(f"Type:   {args.order_type}")
        print(f"Qty:    {args.quantity}")
        if args.price: print(f"Price:  {args.price}")
        if args.stop_price: print(f"Stop:   {args.stop_price}")
        print(f"---------------------------------\n")
        
        response = execute_trade(
            api_key, api_secret,
            args.symbol, args.side, args.order_type,
            args.quantity, args.price, args.stop_price
        )
        
        # 4. Output Success
        print(f"SUCCESS! Order Placed.")
        print(f"Order ID:    {response.get('orderId')}")
        print(f"Status:     {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Average Price: {response.get('avgPrice', 'N/A')}")
        print(f"Full Response: {response}")
        
    except Exception as e:
        logger.error(f"Order Failed: {str(e)}")
        print(f"FAILED: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()