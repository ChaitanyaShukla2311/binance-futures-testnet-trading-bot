class ValidationError(Exception):
    """Custom exception for validation errors."""
    pass

def validate_order_params(symbol, side, order_type, quantity, price=None, stop_price=None):
    """
    Validates CLI input parameters.
    """
    if not symbol or not symbol.endswith("USDT"):
        raise ValidationError("Invalid symbol. Must end with USDT (e.g., BTCUSDT).")
    
    if side not in ["BUY", "SELL"]:
        raise ValidationError("Side must be BUY or SELL.")
        
    if order_type not in ["MARKET", "LIMIT", "STOP"]:
        raise ValidationError("Order type must be MARKET, LIMIT, or STOP.")
        
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError()
    except:
        raise ValidationError("Quantity must be a positive number.")
        
    if order_type == "LIMIT":
        if not price:
            raise ValidationError("Price is required for LIMIT orders.")
        try:
            p = float(price)
            if p <= 0: raise ValueError()
        except:
            raise ValidationError("Invalid Price.")
            
    if order_type == "STOP" or stop_price:
        if not stop_price:
            raise ValidationError("Stop Price is required for STOP-LIMIT orders.")
        try:
            sp = float(stop_price)
            if sp <= 0: raise ValueError()
        except:
            raise ValidationError("Invalid Stop Price.")
    return {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "order_type": order_type.upper(),
        "quantity": float(quantity),
        "price": float(price) if price else None,
        "stop_price": float(stop_price) if stop_price else None
        }