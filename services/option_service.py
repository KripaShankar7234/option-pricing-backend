from models.black_scholes import call_price
from models.greeks import calculate_greeks

def get_option_data():
    price = call_price()
    greeks = calculate_greeks()

    return {
        "model_price": round(price, 2),
        "delta": greeks["delta"],
        "theta": greeks["theta"],
        "vega": greeks["vega"]
    }
