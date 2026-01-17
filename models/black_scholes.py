import math
from scipy.stats import norm

def call_price(S=175, K=180, T=0.25, r=0.05, sigma=0.28):
    d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)

    price = S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
    return price
