import numpy as np

def historical_volatility(prices):
    log_returns = np.log(prices / prices.shift(1))
    return log_returns.std() * (252 ** 0.5)
