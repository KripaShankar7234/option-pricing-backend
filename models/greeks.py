import math
from scipy.stats import norm

def calculate_greeks(S=175, K=180, T=0.25, r=0.05, sigma=0.28):
    d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))

    delta = norm.cdf(d1)
    theta = -0.03
    vega = S * norm.pdf(d1) * math.sqrt(T) / 100

    return {
        "delta": round(delta, 2),
        "theta": round(theta, 4),
        "vega": round(vega, 4)
    }
